#pragma once
#include "sound_levels.h"
#include <cmath>
#include <vector>
#include <cstdint>

// Game thread publishes targets. The audio thread owns all filters, delays and cursors.
class RoomSound {
    enum Source {Fire,Water,Leaves,Well,Flue,Quill,Drip,Fans,Reactor,Marsh,Doves,Boil,SourceCount};
    enum Surface {Earth,Granite,Boards,Marble,Straw,Metal,SurfaceCount};
    struct SourceState {
        std::atomic<float> level{0},pan{0},cut{1};
        float gain=0,balance=0,filter=0,alpha=1;
        float volume=0,side=0,clarity=1;
        int cursor=0;
        std::vector<int16_t> pcm;
    } sources[SourceCount];
    int audible[SourceCount]{},count=0;
    std::vector<float> foot[SurfaceCount];
    std::atomic<unsigned> stepCount{0};
    std::atomic<int> floor{0};
    std::atomic<float> echo{0};
    unsigned lastStep=0;
    int footIndex=-1,material=0;
    float footGain=0,trail[5191]{},reflection=0;
    int delayIndex=0;
    float oldX=0,oldZ=0,oldHeight=0,travel=0;
    int previousRole=-1;
    uint32_t rng=37;
    float noise(){
        rng=rng*1664525u+1013904223u;
        return float(rng>>8)/8388608-1;
    }
    static float sat(float a){return std::clamp(a,0.f,1.f);}
public:
    // Non-musical sound effects, built only at load. 24 kHz with interpolated playback.
    void prepare(uint32_t seed){
        rng=seed;
        constexpr float tau=6.283185307f;
        for(int id=0;id<SourceCount;id++){
            auto& data=sources[id].pcm;
            int seconds=id==Marsh?19:id==Doves?23:id==Reactor?11:7+id%5;
            data.resize(24000*seconds);
            float slow=0,mid=0,pop=0,age=10,strength=0,pitch=0;
            float next=id==Well?.8f:id==Doves?5.8f:id==Marsh?3.7f:.05f;
            for(int j=0;j<int(data.size());j++){
                float t=j/24000.f,n=noise();
                mid+=.18f*(n-mid);slow+=.018f*(n-slow);
                if(t>=next){
                    age=0;strength=.7f+.3f*noise();pitch=1+.1f*noise();
                    next=t+(id==Well||id==Drip?3.1f+noise():id==Quill?.44f+.25f*noise():
                        id==Doves||id==Marsh?12+noise():.18f+.15f*noise());
                    pop=strength;
                }
                float val=0;
                switch(id){
                case Fire:val=2150*slow+410*mid+pop*pop*3300*n;break;
                case Water:val=1350*slow+mid*(290+110*sinf(t*4));break;
                case Leaves:val=(n-mid)*185*(.55f+.4f*sinf(t*2.9f)+.15f*sinf(t*8.4f));break;
                case Flue:val=slow*1200+mid*90;break;
                case Fans:val=slow*1350+mid*220+95*sinf(tau*121*t)+48*sinf(tau*362*t);break;
                case Reactor:{
                    // Motor vibration and housing resonance. Same signal through the tower walls.
                    float pulse=sat((.38f+.62f*sinf(t*tau/seconds))*2);
                    val=pulse*(710*sinf(tau*74*t)+390*sinf(tau*223*t+.27f*sinf(t*7))+500*slow);
                    break;
                }
                case Drip:case Well:case Boil:
                    if(age<.6f){
                        float f=(id==Boil?290:id==Drip?1180:680)*pitch;
                        val=2900*strength*expf(-age*39)*sinf(tau*f*age*(1+age*2));
                        if(id==Well)val+=920*strength*expf(-age*7)*sinf(tau*184*age);
                    }
                    break;
                case Quill:
                    if(age<.19f)val=590*strength*(n-mid)*sinf(age*16.5f)*(.45f+.35f*sinf(64*age));
                    break;
                case Marsh:case Doves:
                    if(age<1.36f){
                        float a=fmodf(age,.68f);
                        if(a<.42f){
                            float phase=tau*pitch*(id==Doves?385*a-44*a*a:148*a+43*a*a);
                            val=(sinf(phase)+.36f*sinf(phase*2))*sinf(a*7.48f)*strength*
                                (id==Doves?730:560*(1+.78f*sinf(176*a)));
                        }
                    }
                    break;
                default:break;
                }
                data[j]=int16_t(val*sat(std::min(t,seconds-t)*15));
                pop*=.994f;age+=1/24000.f;
            }
        }
        const float tone[]={96,177,106,246,82,310};
        for(int m=0;m<SurfaceCount;m++){
            foot[m].resize(16000);
            float low=0;
            for(int j=0;j<int(foot[m].size());j++){
                float t=j/48000.f,n=noise();
                low+=.15f*(n-low);
                float body=expf(-t*(m==Boards?29:44));
                float edge=m==Straw||m==Earth?.16f:m==Marble?.82f:.49f;
                float tap=std::max(0.f,t-.072f);
                foot[m][j]=sat(t*500)*(body*(1670*sinf(tau*t*tone[m])+2550*low)+
                    edge*n*2650*(expf(-t*120)+.48f*sat(tap*550)*expf(-tap*52))+
                    (m==Straw?490*n*expf(-t*12):0));
            }
        }
    }
    template<class Game> void locate(const Game& b,float x,float z,float heading,float y,bool quiet){
        bool ug=b.cellar,ground=!ug&&!b.bedroom&&!b.onStairs();
        bool first=b.bedroom&&!b.secondFloor&&!b.onStairs();
        bool high=b.secondFloor&&!b.onStairs();
        bool tower=b.onStairs()||b.onGallery({x,z})||hypotf(x+8,z-8)<2.1f;
        bool outside=ground && (fabsf(x)>10.2f||fabsf(z)>10.2f);
        bool yard=ground && fabsf(x)<5.9f && fabsf(z)<5.9f;
        bool lab=ug && (x<0 || (x>5.6f && z> -5.5f));
        bool hall=high && z>5.5f;
        bool chapel=high && z< -5.5f;
        bool gallery=b.onGallery({x,z});
        bool bridge=ground && fabsf(x)<1.6f && z>12.2f && z<17.15f;
        floor=gallery||bridge?Boards:tower?Granite:lab?Metal:ug?Granite:outside?Earth:hall?Marble:
            first && !(x>5.5f && z<0)?Boards:high && (x< -5.5f||(x>5.5f&&z>0))?Boards:
            ground && z>5.9f && x>1.65f?Boards:ground && x>5.9f && z<0?Straw:Granite;
        echo=lab||outside?0:tower?.43f:hall||chapel?.39f:ug?.29f:yard?.085f:first?.09f:.16f;
        float ds=hypotf(hypotf(x-oldX,z-oldZ),y-oldHeight);
        if(previousRole!=b.active || ds>.32f)travel=0;
        else if(ds>.001f){
            travel+=ds;
            float stride=b.onStairs()?.37f:.68f;
            if(travel>=stride){travel-=stride;++stepCount;}
        }
        previousRole=b.active;oldX=x;oldZ=z;oldHeight=y;

        float c=cosf(heading),s=sinf(heading);
        auto emitter=[&](Source id,float a,float d,float radius,float gain,float openness=1.f){
            auto& e=sources[id];
            float dx=a-x,dz=d-z,r=hypotf(dx,dz);
            e.level=gain*sat(1-r/radius)*(.14f+.86f*openness);
            e.cut=.052f+.948f*openness;
            e.pan=.79f*(dx*c-dz*s)/std::max(.75f,r);
        };
        // Closest hearth per wing. The kitchen, bakery and forge are at ground level.
        if(first)emitter(Fire,-2.8f,-9.19f,9,1.3f,x<0?1:.45f);
        else if(high){
            if(x< -5.5f)emitter(Fire,-8,4.89f,8,1);
            else if(x>5.5f)emitter(Fire,9.15f,2.8f,6,1);
            else emitter(Fire,x<0?-2.8f:2.8f,9.29f,7,1);
        }else if(x< -4)emitter(Fire,-9.33f,2.8f,7,ground?1.7f:0,x< -5.8f?1:b.door[2]);
        else if(z< -4)emitter(Fire,-2.85f,-9.15f,7,ground?1.2f:0,z< -5.8f?1:b.door[3]);
        else emitter(Fire,9.12f,2.8f,8,ground?1.8f:0);
        emitter(Boil,high?9.15f:-9.33f,2.8f,4.6f,ground||high?.72f:0,high||x< -5.8f?1:b.door[2]);
        emitter(Water,std::clamp(x,-12.f,12.f),14.7f,8,outside?1.15f:0);
        emitter(Leaves,18.8f,25.9f,8,outside?1.4f:0);
        emitter(Marsh,-4,15,16,outside?1:0);
        emitter(Doves,3,-5,13,yard?1:0);
        emitter(Well,0,0,5,yard?1.45f:0);
        emitter(Quill,2.69f,-9.02f,4.5f,first && !b.feast.lord?.46f:0);
        emitter(Drip,9.15f,2.8f,6,high?.78f:0,1);
        emitter(Fans,x<0?-2.7f:8.f,x<0?-9.4f:std::clamp(z,-3.f,3.f),6,lab?1.1f:0);
        bool inT4=ug&&hypotf(x-8,z+8)<2.2f;
        // An open shaft carries drafts, other rooms get a barely audible air bed.
        emitter(Flue,x,z,1,lab||outside||yard?0:tower?1:ug?.73f:first?.18f:high?.32f:.48f);
        emitter(Reactor,8,-8,ug?14:44,quiet?0:inT4?1.55f:ug?.9f:yard?.51f:outside?1.12f:0,
                inT4?1:ug?(lab?.25f:b.steel[0]):.52f);
    }
    void begin(int frames){
        count=0;
        for(int i=0;i<SourceCount;i++){
            auto& e=sources[i];
            e.volume=e.level.load();e.side=e.pan.load();e.clarity=e.cut.load();
            if(e.volume!=0 || e.gain>=.00001f)audible[count++]=i;
            else e.cursor=(e.cursor+frames)%int(e.pcm.size()*2);
        }
        reflection=echo.load();
        unsigned event=stepCount.load();
        if(event!=lastStep){
            lastStep=event;footIndex=0;material=floor.load();footGain=.93f+.13f*noise();
        }
    }
    void sample(float& l,float& r,float environment,float residents,float puzzles){
        for(int k=0;k<count;k++){
            int i=audible[k];
            auto& e=sources[i];
            int j=e.cursor/2;
            if(++e.cursor>=int(e.pcm.size()*2))e.cursor=0;
            if(e.volume==0 && e.gain<.00001f)continue;
            e.gain+=(e.volume-e.gain)*.00022f;
            e.balance+=(e.side-e.balance)*.0012f;
            e.alpha+=(e.clarity-e.alpha)*.00032f;
            float dry=.5f*(e.pcm[j]+e.pcm[e.cursor/2]);
            e.filter+=e.alpha*(dry-e.filter);
            float value=e.filter*e.gain*(i==Quill||i==Doves||i==Marsh?residents:i==Reactor?puzzles:environment);
            l+=value*(1-e.balance);r+=value*(1+e.balance);
        }
        float hit=0;
        if(footIndex>=0 && footIndex<int(foot[material].size()))hit=foot[material][footIndex++]*footGain;
        float back=trail[delayIndex]*reflection;
        trail[delayIndex]=hit+back*.8f;
        delayIndex=(delayIndex+1)%5191;
        float shift=lastStep%2?.13f:-.13f;
        l+=environment*(hit*(1-shift)+back);
        r+=environment*(hit*(1+shift)+back);
    }
};