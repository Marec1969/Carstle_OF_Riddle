#pragma once
#include <algorithm>
#include <atomic>
#include "study_clock.h"
#include "room_sound.h"
#include "entry_sound.h"
#include "layout.h"
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <stdexcept>

// Quest and the desktop adapter share the same stereo mix. All source clips
// are mono 24 kHz signed PCM. Only listener controls cross the audio thread.
class Ambience {
    RoomSound room;
    EntrySound effects,patrolSound;
    std::atomic<float> clear{1},yaw{0},word{0};
    float smoothed[SoundLevels::Count]={1,1,1,1,1,1},priority=1;
    float lowL=0,lowR=0,clarity=1,chirpPan=0;
    float tickLevel=0,bellLevel=0,tickSide=0;
    enum Clip {Wind,BirdA,BirdB,BirdC,Blow,Sniff,Neigh,Count};
    std::vector<int16_t> clips[Count];
    struct Voice {
        int clip=-1;
        float position=0,rate=.5f,pan=0;
    } bird,horse;
    std::atomic<float> outdoors{0},yard{0},direction{0};
    std::atomic<bool> active{false};
    float air=0,stable=0,pan=0;
    int windFrame=0,birdWait=2*48000,blowWait=6*48000,neighWait=0;
    // A wooden escapement and a single struck bell. Synthesize the short
    // impulse responses once at load time, never in the audio callback.
    std::vector<float> tick[2],bell,click;
    std::atomic<float> clockGain{0},bellGain{0},clockPan{0};
    std::atomic<unsigned> beatIndex{0},strikeIndex{0},clickIndex{0};
    unsigned lastBeat=0,lastStrike=0,lastClick=0;
    int tickPos=-1,clickPos=-1,bellPos[2]={-1,-1};
    static float play(const std::vector<float>& data,int& pos){
        if(pos<0 || pos>=int(data.size()))return 0;
        return data[pos++];
    }
    void makeClock(){
        for(auto& t:tick)t.resize(5400);
        click.resize(3400);bell.resize(118000);
        for(int i=0;i<int(bell.size());++i){
            float t=i/48000.f,u=t*6.28318530718f;
            for(int j=0;j<2 && i<int(tick[j].size());++j){
                float a=u*(1+.18f*j);
                tick[j][i]=2700*expf(-78*t)*(sinf(915*a)+.63f*sinf(2130*a)+.51f*sinf(3670*a))
                    +1300*expf(-115*fabsf(t-.012f))*sinf(634*a);
            }
            if(i<int(click.size()))click[i]=4700*expf(-126*t)*(sinf(1640*u)+sinf(2973*u));
            bell[i]=std::min(1.f,t*450)*(4600*expf(-1.85f*t)*sinf(349*u)+
                2700*expf(-2.45f*t)*sinf(701*u)+2100*expf(-3.9f*t)*sinf(931*u)+
                1700*expf(-8*t)*sinf(1471*u)+1000*expf(-21*t)*sinf(2209*u));
        }
    }
    uint32_t seed=1;
    float random(){
        seed=1664525u*seed+1013904223u;
        return float(seed>>8)/16777216.f;
    }
    int delay(int seconds,int spread){return int(48000*(seconds+spread*random()));}
    float sample(Voice& voice){
        if(voice.clip<0)return 0;
        auto& data=clips[voice.clip];
        int i=int(voice.position);
        if(i+1>=int(data.size())){voice.clip=-1;return 0;}
        float f=voice.position-i;
        voice.position+=voice.rate;
        return data[i]+(data[i+1]-data[i])*f;
    }
public:
    SoundLevels levels;
    template<class Read> void load(Read read,uint32_t initialSeed){
        const char* names[]={"wind.pcm","bird1.pcm","bird2.pcm","bird3.pcm","snort.pcm","sniff.pcm","neigh.pcm"};
        for(int i=0;i<Count;++i){
            auto bytes=read(names[i]);
            if(bytes.size()<4 || bytes.size()%2)throw std::runtime_error(names[i]);
            clips[i].resize(bytes.size()/2);
            std::memcpy(clips[i].data(),bytes.data(),bytes.size());
        }
        makeClock();
        room.prepare(initialSeed);effects.load();patrolSound.load();
        seed=initialSeed;
        neighWait=delay(180,180);
    }
    std::atomic<float> submerged{0};
    float immersion=0,deepL=0,deepR=0;
    void mute(){active=false;}
    template<class Game>
    void listen(float x,float z,float heading,const Game& game,bool sentence){
        const auto& clock=game.clock;
        float elevation=game.elevation();
        submerged=game.active==game.dive.diver?std::clamp((-elevation-2.27f)*2,0.f,1.f):0.f;
        word=sentence?1.f:0.f;
        yaw=heading;
        room.locate(game,x,z,heading,elevation,sentence);
        effects.listen(game.entry,x,z,heading,elevation);
        patrolSound.listen(game.watch.sound,x,z,heading,elevation-game.watch.soundHeight);
        auto ramp=[](float d){return std::clamp(d,0.f,1.f);};
        float edge=std::max(fabsf(x),fabsf(z));
        float court=ramp((6.4f-edge)/1.1f);
        // R7 and R8 have a full-width open front on the east side.
        float bays=ramp((x-5.2f)*2)*ramp((5.5f-fabsf(z))*3)*ramp((10-x)*2);
        float arch=ramp((1.6f-fabsf(x))*3)*ramp(z-5)*ramp((10.7f-z)/3);
        float ground=ramp(1-fabsf(elevation));
        float dx=7.15f-x,dz=-4.15f-z,d=hypotf(dx,dz);
        float proximity=std::max({court,bays,.54f*arch})*ground;
        outdoors=std::max({ramp((edge-9.92f)/1.5f),.61f*court,.32f*bays,.26f*arch})*ground;
        yard=proximity*std::min(1.f,5.f/(2.4f+d));
        float openness=1;
        if(ground>.9f && edge>5.85f && edge<10.15f && !bays && !arch){
            int i=z>5.85f?(x>0?0:1):z< -5.85f?(x<0?3:4):2;
            float door=game.door[i];
            if(x< -5.85f && z<0)door*=.24f;
            openness=.06f+.94f*door;
            outdoors=.33f*openness;
            yard=.18f*openness*std::min(1.f,5.f/(2.4f+d));
        }
        clear=openness;
        direction=.78f*(dx*cosf(heading)-dz*sinf(heading))/std::max(d,1.f);
        dx=layout::clockX-x;dz=layout::clockZ-z;
        d=hypotf(hypotf(dx,dz),elevation-2.8f);
        clockGain=ramp((5-d)*.37f)*ramp(1-fabsf(elevation-2.8f))/(1+.22f*d*d);
        bellGain=ramp((21-d)*.1f)/(1+.095f*d);
        clockPan=.51f*(dx*cosf(heading)-dz*sinf(heading))/std::max(d,1.f);
        if(fabsf(elevation-2.8f)>.5f)bellGain=bellGain.load()*.23f;
        if(z< -5.5f && x<0)clockGain=clockGain.load()*.52f;
        beatIndex=unsigned(clock.beat);
        strikeIndex=clock.strikes;
        clickIndex=clock.clicks;
        active=true;
    }
    // Real-time callback, no locks, allocation or file access.
    // Optional future dialogue and score inputs use the same interleaved stereo format.
    void render(int16_t* out,int frames,const int16_t* speech=nullptr,const int16_t* music=nullptr){
        if(!active.load()){std::memset(out,0,frames*4);return;}
        float a=outdoors.load(),h=yard.load(),p=direction.load();
        const auto& wind=clips[Wind];
        unsigned beat=beatIndex.load(),strike=strikeIndex.load(),dry=clickIndex.load();
        if(beat!=lastBeat)tickPos=0;
        if(dry>lastClick)clickPos=0;
        if(strike>lastStrike)bellPos[strike%2]=0;
        if(strike<lastStrike)bellPos[0]=bellPos[1]=-1;
        lastBeat=beat;lastClick=dry;lastStrike=strike;
        float gain=clockGain.load(),gong=bellGain.load(),balance=clockPan.load();
        room.begin(frames);effects.begin();patrolSound.begin();
        using L=SoundLevels;
        float goal[L::Count];
        for(int k=0;k<L::Count;k++)goal[k]=levels.target[k].load();
        float focus=(speech || word.load()>.5f)?.42f:0.f;
        float filter=clear.load(),heading=yaw.load(),birdTarget=sinf(bird.pan-heading)*.75f;
        for(int i=0;i<frames;++i){
            for(int k=0;k<L::Count;k++)smoothed[k]+=(goal[k]-smoothed[k])*.002f;
            auto volume=[&](int k){return goal[k]==0 && smoothed[k]<.0001f?0.f:smoothed[k];};
            float duck=focus?focus:volume(L::Puzzles)==0?1.f:(effects.priority() || (bellPos[0]>=0 && bellPos[0]<int(bell.size())) ||
                (bellPos[1]>=0 && bellPos[1]<int(bell.size())) || (clickPos>=0 && clickPos<int(click.size()))? .61f:1.f);
            priority+=(duck-priority)*(duck<priority?.00063f:.000075f);
            float env=volume(L::Environment)*priority,people=volume(L::Residents);
            float puzzle=volume(L::Puzzles),master=volume(L::Master);
            clarity+=(filter-clarity)*.00032f;
            tickLevel+=(gain-tickLevel)*.001f;
            bellLevel+=(gong-bellLevel)*.001f;
            tickSide+=(balance-tickSide)*.001f;
            air+=(a-air)*.00012f;
            stable+=(h-stable)*.00016f;
            pan+=(p-pan)*.0009f;
            if(a>.08f && --birdWait<=0){
                bird={BirdA+int(random()*3),0,.46f+.08f*random(),random()*1.34f-.67f};
                birdTarget=sinf(bird.pan-heading)*.75f;
                birdWait=delay(7,14);
            }
            if(h>.06f){
                --blowWait;--neighWait;
                if(neighWait<=0 && horse.clip<0){
                    horse={Neigh,0,.47f+.04f*random(),0};
                    neighWait=delay(180,180);
                    blowWait=std::max(blowWait,9*48000);
                }else if(blowWait<=0 && horse.clip<0){
                    horse={random()<.63f?Blow:Sniff,0,.44f+.09f*random(),0};
                    blowWait=delay(20,25);
                }
            }
            int j=windFrame/2,k=(j+1)%int(wind.size());
            float breeze=(windFrame&1?.5f*(wind[j]+wind[k]):float(wind[j]))*air;
            if(++windFrame==2*int(wind.size()))windFrame=0;
            float chirp=sample(bird)*air,call=sample(horse)*stable;
            float clock=((play(tick[beat],tickPos)+play(click,clickPos))*tickLevel+
                (play(bell,bellPos[0])+play(bell,bellPos[1]))*bellLevel)*puzzle;
            chirpPan+=(birdTarget-chirpPan)*.001f;
            float cut=.045f+.955f*clarity;
            lowL+=cut*(env*(breeze+chirp*(1-chirpPan))+people*call*(1-pan)-lowL);
            lowR+=cut*(env*(breeze+chirp*(1+chirpPan))+people*call*(1+pan)-lowR);
            float left=lowL+clock*(1-tickSide),right=lowR+clock*(1+tickSide);
            room.sample(left,right,env,people,puzzle);
            patrolSound.sample(left,right,people,puzzle);
            immersion+=(submerged.load(std::memory_order_relaxed)-immersion)*.0009f;
            deepL+=.034f*(left-deepL);deepR+=.034f*(right-deepR);
            left+=immersion*(deepL*.14f-left);right+=immersion*(deepR*.14f-right);
            effects.sample(left,right,people,puzzle);
            if(speech){
                left+=volume(L::Speech)*speech[2*i];
                right+=volume(L::Speech)*speech[2*i+1];
            }
            if(music){
                left+=volume(L::Music)*priority*music[2*i];
                right+=volume(L::Music)*priority*music[2*i+1];
            }
            *out++=int16_t(std::clamp(master*left,-32767.f,32767.f));
            *out++=int16_t(std::clamp(master*right,-32767.f,32767.f));
        }
    }
};
