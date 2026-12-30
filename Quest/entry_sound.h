#pragma once
#include "bridge.h"
#include <atomic>
#include <vector>

// A small polyphonic pool for local mechanical transients. No I/O in render.
class EntrySound {
    using E=BridgePuzzle::Entry;
    std::vector<float> clips[E::Count];
    struct Hit {
        std::atomic<int> kind{0};
        std::atomic<float> x{0},z{0};
        std::atomic<unsigned> sequence{0};
        unsigned played=0;
        int pos=0,id=0;
        float px=0,pz=0,left=0,right=0;
    } hits[8];
    unsigned last=0,write=0;
    std::atomic<float> x{0},z{0},level{0},angle{0};
    float accent=0;
public:
    void load(){
        uint32_t seed=77;
        for(int id=1;id<E::Count;id++){
            auto& data=clips[id];data.resize(id==E::Exchange?149000:id==E::Knock?68500:id==E::Triple?45000:id==E::Tension?39000:24576);
            float low=0;
            for(int i=0;i<int(data.size());i++){
                float t=i/48000.f,u=t*6.2831853f;
                seed=seed*1664525u+1013904223u;
                float n=float(seed>>8)/8388608-1;
                low+=(n-low)*.13f;
                auto tap=[&](float at,float pitch,float decay,float metal){
                    float age=t-at;
                    if(age<0)return 0.f;
                    float a=age*6.2831853f*pitch;
                    return std::min(1.f,age*1700)*expf(-age*decay)*
                        (sinf(a)+.47f*sinf(a*1.72f)+metal*.44f*sinf(a*3.93f)+
                         (low*4+n*metal)*expf(-age*48));
                };
                float value=0;
                switch(id){
                case E::Exchange:
                    value=tap(0,142,27,0)+tap(.26f,142,27,0)+tap(.91f,187,27,0)+tap(1.13f,187,27,0)
                         +tap(1.7f,184,30,0)+tap(1.89f,184,30,0)
                         +(t>2.41f && t<3.04f?low*1.6f*sinf(4.99f*(t-2.41f)):0);
                    break;
                case E::Triple:value=tap(0,148,30,0)+tap(.26f,148,30,0)+tap(.52f,148,30,0);break;
                case E::Knock:value=tap(0,184,30,0)+tap(.19f,184,30,0)+(t>.71f&&t<1.34f?low*1.6f*sinf(4.99f*(t-.71f)):0);break;
                case E::CountPlate:value=tap(0,735,20,1)+tap(.14f,910,16,1)+tap(.34f,685,22,1);break;
                case E::Tile:value=tap(0,128,26,0)+tap(.085f,848,31,1);break;
                case E::Pour:value=low*1.3f*sinf(t*6.1f)+.4f*tap(.35f,326,31,0);break;
                case E::Gurgle:value=tap(0,220,18,0)+tap(.14f,132,22,0)+tap(.32f,283,24,0)+low*.4f;break;
                case E::Copper:value=tap(0,397,9,1)+.53f*tap(.006f,691,13,1);break;
                case E::Bellows:value=(.92f*low+.23f*sinf(u*73))*sinf(4.5f*t)*expf(-1.65f*t);break;
                case E::Claws:value=tap(0,334,57,1)+tap(.06f,409,54,1)+tap(.31f,290,45,1);break;
                case E::Tension:value=expf(-5*t)*(.32f*sinf(u*(165+152*t))+low*1.4f)+tap(.26f,624,13,1);break;
                case E::Clank:case E::Metal:value=tap(0,1164,14,1)+.72f*tap(.11f,294,16,1);break;
                case E::Stone:value=tap(0,240,41,.52f)+.6f*tap(.14f,370,38,.51f);break;
                case E::Wood:value=tap(0,119,26,0)+.59f*tap(.112f,167,34,0)+.3f*tap(.21f,185,40,0);break;
                case E::Chain:value=.53f*(tap(0,1302,52,1)+tap(.064f,841,32,1)+tap(.158f,1543,36,1));break;
                case E::Slam:value=1.38f*tap(0,66,13,.4f)+tap(.022f,154,14,1)+.55f*tap(.097f,722,19,1);break;
                case E::Rattle:value=expf(-9*t)*(n*.62f+sinf(u*952)*sinf(u*144))+tap(.19f,377,33,1);break;
                case E::Leaves:case E::Grain:value=(id==E::Grain?n:low*2)*sinf(u*4)*expf(-4*t);break;
                case E::Bolt:value=tap(0,512,35,1)+tap(.19f,231,32,1);break;
                case E::Straw:value=tap(0,104,34,0)+low*expf(-9*t)*1.3f+.55f*tap(.105f,97,46,0);break;
                case E::Keys:value=.54f*tap(0,2310,24,1)+.46f*tap(.031f,2820,22,1)+.41f*tap(.116f,1697,18,1);break;
                case E::Creak:value=expf(-7*t)*(.41f*sinf(u*(228-170*t+3*sinf(36*t)))+low);break;
                case E::Growl:value=(low+.44f*sinf(u*(83+5*sinf(19*t))))*(1+.34f*sinf(u*28))*sinf(t*6.1f);break;
                case E::Chair:value=low*expf(-7*t)+.46f*sinf(u*(168+123*t+6*sinf(31*t)))*sinf(std::min(3.14159f,t*7))*expf(-3*t)+tap(.26f,98,36,0);break;
                case E::Hoof:value=tap(0,143,32,.16f)+.76f*tap(.105f,225,42,.14f);break;
                case E::Bucket:value=tap(0,182,14,0)+tap(.058f,735,13,1)+.55f*tap(.325f,235,28,.32f);break;
                case E::Foot:value=low*expf(-18*t)*3+.4f*tap(.05f,92,42,.05f);break;
                case E::Key:value=tap(0,2113,29,1)+.65f*tap(.093f,1823,18,1)+.7f*tap(.241f,1213,19,1);break;
                case E::Winch:value=.63f*tap(0,132,27,.32f)+.6f*tap(.136f,186,31,.38f)+low*expf(-7*t);break;
                case E::Catch:value=tap(0,421,37,1)+1.2f*tap(.079f,211,18,.84f);break;
                case E::Drop:value=tap(0,97,28,.13f)+low*expf(-21*t);break;
                }
                data[i]=value*2420*std::min(1.f,(data.size()-i)/420.f);
            }
        }
    }
    void listen(const E& event,float X,float Z,float yaw,float floor){
        x=X;z=Z;angle=yaw;level=floor;
        if(last==event.serial)return;
        last=event.serial;
        if(!last)return;
        auto& h=hits[write++%8];
        h.kind=event.sound;h.x=event.source.x;h.z=event.source.z;++h.sequence;
    }
    void begin(){
        float a=angle.load(),c=cosf(a),s=sinf(a);
        for(auto& h:hits){
            unsigned seq=h.sequence.load();
            if(seq!=h.played){
                h.played=seq;h.pos=0;h.id=h.kind.load();h.px=h.x.load();h.pz=h.z.load();
                accent=1;
            }
            if(!h.id)continue;
            float dx=h.px-x.load(),dz=h.pz-z.load(),d=hypotf(hypotf(dx,dz),level.load());
            float gain=1/(1+.049f*d+.009f*d*d);
            float pan=.79f*(dx*c-dz*s)/std::max(.72f,d);
            h.left=gain*(1-pan);h.right=gain*(1+pan);
        }
    }
    bool priority()const{return accent>.05f;}
    void sample(float& left,float& right,float residents,float puzzles){
        if(accent>.001f)accent*=.99978f;
        for(auto& h:hits)if(h.id){
            auto& data=clips[h.id];
            float gain=(h.id>=E::Keys && h.id<=E::Growl) || h.id==E::Claws || h.id==E::Straw || h.id==E::Chair || h.id==E::Hoof || h.id==E::Foot?residents:puzzles;
            float v=data[h.pos++]*gain;
            left+=v*h.left;right+=v*h.right;
            if(h.pos>=int(data.size()))h.id=0;
        }
    }
};