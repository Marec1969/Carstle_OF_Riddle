#pragma once
#include "bridge.h"
#include "resident_walk.h"
#include <vector>
#include <string>
#include <cstring>
#include <cstdint>
#include <stdexcept>

// Animation changes vertex data only. COR9, materials, shaders and draw calls
// stay identical to the native scene. Upload once before both eyes.
class RoomAnimation {
    struct Vertex {float x,y,z,u,v; uint16_t normal[3],tone;};
    static_assert(sizeof(Vertex)==28);
    struct Range {const char* name; unsigned first,count; float center[3];};
    struct Part {
        Range range;
        std::string name;
        std::vector<Vertex> source, current;
        float last=-9999;
    };
    std::vector<Part> parts;
    static float decode(uint16_t h){
        int exp=(h>>10)&31;
        return std::ldexp(float((h&1023)+(exp?1024:0)),(exp?exp:1)-25)*(h&32768?-1.f:1.f);
    }
    static uint16_t encode(float f){
        float a=fabsf(f);
        int e;
        float m=std::frexp(a,&e);
        unsigned bits=a<.00006103515625f?unsigned(a*16777216+.5f):
            unsigned((e+13)*1024+int(m*2048+.5f));
        return uint16_t(bits|(f<0?32768:0));
    }
    // The R7 horses face -X. Pitch and yaw are applied about the shoulder,
    // with an additional chewing hinge below the cheek and a trailing tail.
    static void poseHorse(Part& p,float time,const BridgePuzzle& b){
        const auto& name=p.name;
        bool second=name.back()=='1',tail=name=="horseTail0" || name=="horseTail1";
        bool neck=name.find("horseNeck")==0,jaw=name.find("horseJaw")==0;
        const auto& origin=p.range.center;
        float t=second?time*.894f+3.47f:time;
        auto smooth=[](float v){
            v=std::clamp(v,0.f,1.f);
            return v*v*(3-2*v);
        };
        float meal=smooth(.74f+.91f*sinf(t*.87f+.42f*sinf(t*.3f)));
        float bite=6.9f*t+.46f*sinf(2.1f*t);
        float open=meal*(.5f-.5f*cosf(bite));
        float nod=.093f*sinf(1.16f*t+.54f*sinf(t*.74f))+.038f*sinf(2.25f*t)+.009f*open;
        float pitch=nod+(second?-.092f:.012f);
        float yaw=.123f*sinf(.83f*t)+.056f*sinf(1.42f*t+.7f);
        if(!second && !b.entry.pony && !b.dive.horse && b.released && !b.hasKey){
            float nose=.5f+.5f*sinf(time*1.72f);
            yaw-=b.story.sniff?.39f:.24f;
            pitch+=b.entry.fruit==BridgePuzzle::Entry::Shown?.22f:b.story.sniff?-.08f+.065f*nose:.14f*nose;
        }
        float cp=cosf(pitch),sp=sinf(pitch),cy=cosf(yaw),sy=sinf(yaw);
        float cj=cosf(.078f*open),sj=sinf(.078f*open);
        float side=.014f*meal*sinf(bite);
        struct Bend {float c,s;};
        Bend bends[25];
        if(tail){
            for(int i=0;i<=24;++i){
                float f=i/24.f;
                float u=t-.28f*f;
                float beat=fmodf(u+6.6f,6.6f);
                float flick=beat<1.46f?sinf(beat*2.152f)*sinf(beat*6.45f):0.f;
                float swing=(.05f*sinf(2.35f*u)+.265f*flick)*smooth(f*1.6f);
                bends[i]={cosf(swing),sinf(swing)};
            }
        }
        for(unsigned i=0;i<p.range.count;++i){
            auto& v=p.current[i];v=p.source[i];
            float x=v.x-origin[0],y=v.y-origin[1],z=v.z-origin[2];
            float nx=decode(v.normal[0]),ny=decode(v.normal[1]),nz=decode(v.normal[2]);
            auto rotate=[](float& a,float& b,float c,float s){
                float temp=c*a-s*b;
                b=s*a+c*b;a=temp;
            };
            if(tail){
                auto bend=bends[std::clamp(int(-20*y+.5f),0,24)];
                rotate(y,z,bend.c,bend.s);
                rotate(ny,nz,bend.c,bend.s);
            }else{
                if(jaw){
                    float hinge=.28f-(second?.109f:0.f);
                    x+=.62f;y-=hinge;
                    rotate(x,y,cj,sj);
                    x-=.62f;y+=hinge;z+=side;
                    rotate(nx,ny,cj,sj);
                }
                float weight=neck?smooth((y-x+.065f)*1.48f):1.f;
                auto turn=[&](float& a,float& b,float& c){
                    float X=a,Y=b,Z=c;
                    rotate(X,Y,cp,sp);
                    rotate(X,Z,cy,sy);
                    a+=(X-a)*weight;b+=(Y-b)*weight;c+=(Z-c)*weight;
                };
                turn(x,y,z);turn(nx,ny,nz);
            }
            v.x=x+origin[0];v.y=y+origin[1];v.z=z+origin[2];
            v.normal[0]=encode(nx);v.normal[1]=encode(ny);v.normal[2]=encode(nz);
        }
    }
    // Indices follow Spielwelt/residents.py, with Lina in slot 6.
    struct Attention {
        float yaw=0, pitch=0, last=-1, breath=0, sway=0;
    } attention[7]{};
    ResidentWalk walks[7]{};
    static float ease(float x){
        x=std::clamp(x,0.f,1.f);
        return x*x*(3-2*x);
    }
    bool poseResident(Part& p,float time,Point camera,float eyeY,const BridgePuzzle& b){
        constexpr float facing[]={3.141593f,3.621593f,3.141593f,-2.31f,-1.570796f,3.141593f,1.570796f};
        constexpr float limits[]={.52f,.78f,.68f,.47f,.88f,.84f,.58f};
        int id=p.name.back()-'0';
        const auto& c=p.range.center;
        float dx=camera.x-c[0],dz=camera.z-c[2],dy=eyeY-c[1];
        float distance=hypotf(dx,dz);
        bool walking=id==1 || id==3;
        if(id==6){
            if(p.last==time || distance>9 || fabsf(dy)>2.35f)return false;
            p.last=time;
            float lift=.004f*sinf(time*1.52f);
            for(unsigned j=0;j<p.range.count;++j){
                auto& v=p.current[j];v=p.source[j];
                v.y+=lift*ease(1-fabsf(v.z+3.26f)/.24f)*ease(1-fabsf(v.x-8.72f)/.21f);
            }
            return true;
        }
        if(p.last==time || (id!=1 && id!=2 && ((id!=0 && distance>(walking?13:9)) || fabsf(dy)>2.35f)))return false;
        auto lady=b.watch.position();
        float direction=b.watch.bearing();
        if(id==1 && b.feast.away>0){
            auto pos=b.feast.detour(b.feast.away);
            auto d=b.feast.detour(std::max(0.f,b.feast.away-.04f))-pos;
            lady={pos.x,2.8f,pos.z};
            direction=hypotf(d.x,d.z)>.001f?atan2f(d.x,d.z):1.57f;
        }
        if(id==1)dy+=5.6f-lady.y;
        if(p.name.find("liveDog")==0){
            bool head=p.name=="liveDogHead3";
            float nod=.045f*sinf(time*1.67f)+(b.watch.dog>4?.18f:0);
            float yaw=std::clamp(atan2f(camera.x-8.24f,camera.z-.76f),-1.f,1.f)*.64f;
            for(unsigned j=0;j<p.range.count;++j){
                auto& v=p.current[j];v=p.source[j];
                if(head){
                    place(v,8.24f,.76f,8.24f,.76f,cosf(yaw),sinf(yaw));
                    v.y+=nod*ease((v.y-5.9f)/.22f)*.38f;
                }else v.y+=.007f*sinf(time*2.7f)*ease((v.y-5.69f)/.21f);
            }
            for(auto& v:p.current){
                float progress=b.feast.dog;
                v.z+=progress*1.69f;
                v.x-=.21f*progress;
                v.y+=.082f*fabsf(sinf(15*progress))*sinf(3.141593f*progress);
            }
            p.last=time;return true;
        }
        p.last=time;
        auto& pose=attention[id];
        auto& gait=walks[id];
        float offset=id==1?.014f:id==3?.06f:.02f;
        float baseX=sinf(facing[id]),baseZ=cosf(facing[id]);
        float frontX=baseX,frontZ=baseZ;
        float t=time*(1+.029f*id)+id*2.347f;
        if(pose.last!=time){
            float dt=time-pose.last;
            if(pose.last<0 || dt<0 || dt>.45f){
                pose=Attention{};
                dt=.016f;
            }
            pose.last=time;
            if(walking){
                if(id==1 && b.entry.secured){
                    float pace=b.watch.age*6.02f;
                    bool step=!b.watch.wait && !b.watch.search && b.watch.target<0;
                    gait.root={{lady.x-1.3f,lady.z-8.85f},direction-facing[1]};
                    if(b.watch.target>=0){
                        auto q=b.actorPosition(b.watch.target,camera);
                        gait.root.yaw=atan2f(q.x-lady.x,q.z-lady.z)-facing[1];
                    }
                    float phase=step?sinf(pace):0;
                    gait.swing=phase>0;gait.rise=.066f*fabsf(phase);
                    gait.bob=.016f*fabsf(phase);gait.swingArm=.042f*phase;
                    for(int k=0;k<2;k++){
                        gait.foot[k]=gait.root;
                        float stride=(k?1:-1)*.178f*(step?cosf(pace):0);
                        gait.foot[k].pos=gait.root.pos+Point{0,stride}.rotate(gait.root.yaw+facing[1]);
                    }
                }else if(id==3 && b.feast.dog>0){
                    gait=ResidentWalk{};
                    gait.root={{-.54f*b.feast.dog,-.72f*b.feast.dog},-1.42f*b.feast.dog};
                    gait.foot[0]=gait.foot[1]=gait.root;
                }else gait.advance(id,dt,{dx+offset*baseX,dz+offset*baseZ},facing[id]);
                frontX=sinf(facing[id]+gait.root.yaw);frontZ=cosf(facing[id]+gait.root.yaw);
                dx-=gait.root.pos.x+offset*(frontX-baseX);
                dz-=gait.root.pos.z+offset*(frontZ-baseZ);
                distance=hypotf(dx,dz);
            }
            float bearing=atan2f(dx*frontZ-dz*frontX,dx*frontX+dz*frontZ);
            // Relax at the edge of vision, behind the actor and on other floors.
            float focus=ease((4.8f-distance)/1.9f)*ease((2.12f-fabsf(bearing))/.76f)
                       *ease((1.72f-fabsf(dy))/.68f)*ease(distance/.28f);
            float reach=limits[id];
            float rest=(id==2 || id==3 || id==5)?-.126f:-.026f;
            float yaw=focus*std::clamp(bearing,-reach,reach)+.034f*sinf(.96f*t)+.014f*sinf(2.1f*t);
            float pitch=rest*(1-focus)+focus*std::clamp(atan2f(dy,distance),-.29f,.255f)+.019f*sinf(1.34f*t);
            if(id==3 && !b.feast.writing){
                float cycle=fmodf(time,5.6f);
                float sneeze=ease((cycle-4.92f)*6)*ease((5.56f-cycle)*3);
                float inhale=ease((cycle-4.2f)*2)*ease((5.02f-cycle)*6);
                pitch+=.19f*inhale-.39f*sneeze-.043f*sinf(cycle*7.854f);
                if(b.story.dictation)yaw-=.26f;
            }
            if(id==0 && b.entry.keeper<=0){
                bool here=camera.x>1.7f && camera.x<5.55f && camera.z>5.5f && camera.z<10 && fabsf(dy)<1.17f;
                bool doorway=b.door[0]>.55f && camera.z>3.6f && camera.z<=5.5f && fabsf(camera.x-3.15f)<.82f && fabsf(dy)<1.17f;
                float glance=.5f+.5f*sinf(.96f*t+.3f*sinf(t*1.6f));
                float interested=(here||doorway)?ease((3.3f-fabsf(bearing))/.67f):0;
                if(b.story.doorBeat>1.8f)interested=0;
                float eyeContact=interested*(.81f+.19f*glance);
                yaw=eyeContact*std::clamp(bearing,-1.36f,1.36f)+
                    (1-eyeContact)*(.32f+.41f*sinf(t*.73f))+.064f*sinf(t*1.71f);
                pitch=eyeContact*std::clamp(atan2f(dy-.04f,distance),-.32f,.37f)
                      -(1-eyeContact)*(.11f+.16f*glance)+.038f*sinf(2.04f*t);
            }
            if(id==0 && b.story.stableBeat>0 && b.story.stableBeat<4.25f){
                yaw=-.16f;pitch=.025f;
            }
            float blend=1-expf(-dt*(id==4?2.45f:4.7f));
            pose.yaw+=std::clamp((yaw-pose.yaw)*blend,-dt*1.52f,dt*1.52f);
            pose.pitch+=(pitch-pose.pitch)*blend;
            pose.breath=sinf(t*1.52f+.22f*sinf(.56f*t));
            pose.sway=sinf(.79f*t+.29f*sinf(1.21f*t));
        }
        frontX=baseX;frontZ=baseZ;
        bool sheet=p.name=="liveSheet4",veil=p.name=="liveVeil1";
        bool braids=p.name=="liveBraids6";
        bool turn=sheet || veil || braids || p.name.find("liveHead")==0;
        float co=cosf(pose.yaw),si=sinf(pose.yaw),cp=cosf(pose.pitch),sp=sinf(pose.pitch);
        float fx=frontX*co+frontZ*si,fz=frontZ*co-frontX*si;
        auto rotate=[&](float& x,float& y,float& z,float w){
            float side=x*frontZ-z*frontX,depth=x*frontX+z*frontZ;
            float d=depth*cp-y*sp;
            x+=w*(side*fz+d*fx-x);
            z+=w*(d*fz-side*fx-z);
            y+=w*(y*cp+depth*sp-y);
        };
        float lift=sheet?.043f*sinf(1.21f*t):.0055f*pose.breath;
        float sway=(sheet?.036f:.007f)*pose.sway;
        float seated=id==0?1-ease(b.entry.keeper):0;
        bool appleArm=p.name=="liveAppleArm0";
        float bite=ease((sinf(.84f*t)+.06f)/.92f);
        lift+=seated*(.009f*pose.breath+.008f*sinf(t*.92f));
        sway+=seated*.019f*pose.sway;
        float flutter=.023f*sinf(1.93f*t);
        bool legs=p.name.find("liveLegs")==0;
        float floorY=5.6f;
        float yaw=gait.root.yaw,cs=cosf(yaw),sn=sinf(yaw);
        float footCos[2],footSin[2];
        for(int k=0;k<2;k++){
            footCos[k]=cosf(gait.foot[k].yaw);
            footSin[k]=sinf(gait.foot[k].yaw);
        }
        float lead[2]{};
        if(walking)for(int k=0;k<2;k++){
            Point stride=gait.foot[k].pos-gait.root.pos;
            lead[k]=stride.x*(baseX*cs+baseZ*sn)+stride.z*(baseZ*cs-baseX*sn);
        }
        for(unsigned j=0;j<p.range.count;j++){
            auto& v=p.current[j];
            const auto& src=p.source[j];
            float x=src.x-c[0],y=src.y-c[1],z=src.z-c[2];
            float weight=turn && !braids?1.f:ease((y+.59f)/.43f);
            if(id==0 && legs && b.story.doorBeat>2.42f && src.x<4.55f)
                z-=.146f*ease((.48f-src.y)/.32f)*sinf((3.4f-b.story.doorBeat)*3.2057f);
            if(id==0 && !legs){
                float shoulder=turn?1.f:ease((src.y-.52f)/.5f);
                if(appleArm){
                    float bend=ease((8.37f-src.z)/.184f);
                    float lower=(1-bite)*.151f+.023f;
                    y-=lower*bend*seated;
                    z-=.026f*bend*seated;
                    x-=.045f*(1-bite)*bend*seated;
                }
                float lean=b.story.stableBeat<4.25f?sinf(3.141593f*b.story.stableBeat/4.25f):0;
                z-=.115f*lean*shoulder;
                if((p.name=="liveFreeArm0" || p.name=="liveFreeHand0") && b.story.doorBeat>1.7f && src.x<4.38f){
                    float extend=ease((src.z-8.42f)/-.19f)*ease((.95f-src.y)/.18f);
                    x-=.19f*extend*sinf((3.4f-b.story.doorBeat)*1.848f);
                    y+=.061f*extend;
                }
                z-=seated*shoulder*(.025f+.028f*pose.breath);
                if(!turn){
                    float twist=pose.yaw*.28f*seated*shoulder;
                    float a=x,d=z-.179f;
                    x=cosf(twist)*a+sinf(twist)*d;
                    z=.179f+cosf(twist)*d-sinf(twist)*a;
                }
            }
            if(id==5 && !turn)weight*=ease((.35f-fabsf(x))/.13f);
            if(turn){
                float w=braids?ease((y+.16f)/.14f)*ease((.133f-x)/.13f):sheet?ease((y+.86f)/.71f):veil?ease((y+1.24f)/1.39f):1.f;
                float nx=decode(src.normal[0]),ny=decode(src.normal[1]),nz=decode(src.normal[2]);
                rotate(x,y,z,w);
                rotate(nx,ny,nz,w);
                v.normal[0]=encode(nx);v.normal[1]=encode(ny);v.normal[2]=encode(nz);
                if(sheet || veil)x+=flutter*(1-w);
            }
            float forward=weight*pose.breath*(turn?.002f:.004f);
            x+=frontZ*sway*weight+frontX*forward;
            y+=lift*weight;
            z+=-frontX*sway*weight+frontZ*forward;
            if(walking){
                float h=src.y-floorY;
                float side=x*baseZ-z*baseX;
                float follow=legs?0.f:ease((h-.12f)/.72f);
                float drift=gait.shift*(legs?ease((h-.18f)/.67f):1.f);
                float arm=0;
                if(!legs && id==1 && h<.78f){
                    float hem=1-ease((h-.16f)/.62f);
                    float across=ease((side+.115f)/.23f);
                    float step=lead[0]+(lead[1]-lead[0])*across;
                    float forwardHem=ease((x*baseX+z*baseZ+offset+.04f)/.27f);
                    float liftSide=gait.swing?across:1-across;
                    if(veil)arm-=hem*gait.swingArm;
                    else{
                        arm=hem*(step*.33f+forwardHem*(.49f*std::max(0.f,step)+.038f*liftSide*gait.rise/.057f));
                        y+=hem*(.65f*liftSide*gait.rise+forwardHem*.12f*fabsf(step));
                    }
                }
                float ax=x+baseX*offset,az=z+baseZ*offset;
                float xx=ax+baseZ*drift+baseX*arm,zz=az-baseX*drift+baseZ*arm;
                x=cs*xx+sn*zz+gait.root.pos.x;
                z=cs*zz-sn*xx+gait.root.pos.z;
                float nc=cs,ns=sn;
                if(legs){
                    int k=side>0;
                    float ankle=id==3?.19f:.14f;
                    follow=ease((h-ankle)/(id==3?.59f:.71f));
                    float footLift=k==gait.swing?gait.rise:0;
                    float knee=footLift*1.6f*sinf(3.14159265f*follow);
                    float fx=footCos[k]*ax+footSin[k]*az+gait.foot[k].pos.x;
                    float fz=footCos[k]*az-footSin[k]*ax+gait.foot[k].pos.z;
                    x=fx+(x-fx)*follow+knee*(baseX*cs+baseZ*sn);
                    z=fz+(z-fz)*follow+knee*(baseZ*cs-baseX*sn);
                    y+=footLift*(1-follow);
                    nc=footCos[k]+(cs-footCos[k])*follow;
                    ns=footSin[k]+(sn-footSin[k])*follow;
                }
                y+=gait.bob*follow;
                x-=baseX*offset;z-=baseZ*offset;
                const auto& normal=turn?v.normal:src.normal;
                float nx=decode(normal[0]),nz=decode(normal[2]);
                v.normal[0]=encode(nx*nc+nz*ns);
                v.normal[2]=encode(nz*nc-nx*ns);
            }
            v.x=c[0]+x;v.y=c[1]+y;v.z=c[2]+z;
            if(id==1 && b.entry.secured)v.y+=lady.y-5.6f;
            if(id==2 && b.entry.secured){
                float t=b.feast.lord>0?9+b.feast.lord:0;
                float rise=std::max(ease(t-9),ease(b.story.stand*2)*ease((3.6f-b.story.stand)*2));
                float walk=b.feast.lord/17;
                float step=sinf(t*6)*ease(walk*9)*ease((1-walk)*9);
                if(legs){
                    float foot=ease((3.36f-v.y)/.26f);
                    v.z+=rise*.398f*foot;
                    v.y+=rise*.35f*ease((v.y-2.9f)/.45f)+foot*.073f*std::max(0.f,copysignf(1,x)*step);
                    v.z+=foot*.14f*step*copysignf(1,x);
                }else v.y+=rise*.35f;
                auto lord=b.feast.lordPos();
                float rot=ease(b.feast.lord-1)*1.57f+ease(b.feast.lord-11)*1.57f;
                place(v,2.85f,-7.865f,lord.x,lord.z,cosf(rot),sinf(rot));
                v.y+=lord.y-2.8f;
            }
        }
        return true;
    }
    #include "entry_pose.h"
public:
    void load(const char* data,size_t bytes){
        static const Range ranges[]={
#include "room_ranges.inc"
        };
        parts.clear();
        for(auto& a:attention)a=Attention{};
        for(auto& g:walks)g=ResidentWalk{};
        for(auto r:ranges){
            if((size_t(r.first)+r.count)*sizeof(Vertex)>bytes)throw std::runtime_error("Room mesh mismatch");
            parts.emplace_back();
            auto& p=parts.back();
            p.range=r;p.name=r.name;
            p.source.resize(r.count);
            std::memcpy(p.source.data(),data+r.first*sizeof(Vertex),r.count*sizeof(Vertex));
            p.current=p.source;
        }
    }
    template<class Upload>
    void update(const BridgePuzzle& b,int lever,float time,Point camera,float eyeY,Upload upload){
        constexpr float pi=3.141592654f;
        bool peel=(b.baking==3 && b.bakeTime<1.4f)||b.baking==5;
        for(auto& p:parts){
            const auto& n=p.name;
            if(n.find("quest")==0 || n.find("tin")==0 || n.find("lid")==0){
                if(entryPose(p,b,time))upload(p.range.first*sizeof(Vertex),p.range.count*sizeof(Vertex),p.current.data());
                continue;
            }
            if(n.find("live")==0){
                if(poseResident(p,time,camera,eyeY,b)){
                    if(n.back()=='0')guardPose(p,b.entry);
                    upload(p.range.first*sizeof(Vertex),p.range.count*sizeof(Vertex),p.current.data());
                }
                continue;
            }
            if(n.find("horse")==0){
                if(b.bedroom || fabsf(camera.x-8)>14 || fabsf(camera.z+4)>12 || p.last==time)continue;
                p.last=time;
                if(n.find("horseBody")==0){
                    if(n.back()!='0')continue;
                    p.current=p.source;
                }else poseHorse(p,time,b);
                ponyPose(p,b);
                upload(p.range.first*sizeof(Vertex),p.range.count*sizeof(Vertex),p.current.data());
                continue;
            }
            bool door=n.find("door")==0,fire=n.find("flame")==0;
            int id=n.back()-'0';
            bool hidden=(n.find("flameForge")==0 && b.dive.pumps) || (n.find("batch")==0 && b.baking!=id)||(n=="key"&&b.hasKey)
                ||(n=="peel"&&!peel)||(n=="hung0"&&peel)||(n=="linen"&&b.feast.cloth);
            float angle=0,dx=0,dy=0,dz=0;
            if(n.find("clock")==0){
                if(!b.bedroom || b.secondFloor || !b.reading || fabsf(camera.x-layout::clockX)>6)continue;
                const auto& clock=b.clock;
                if(n=="clockDoor"){door=true;angle=-1.71f*clock.door;}
                if(n=="clockPendulum")angle=.177f*cosf(pi*clock.beat);
                if(n=="clockMinute")angle=-2*pi*float(fmod(clock.seconds,3600.)/3600.);
                if(n=="clockHour")angle=-2*pi*float(fmod(clock.seconds,43200.)/43200.);
                if(n=="clockWeight")dy=.78f*clock.weight;
            }else if(n.find("gallery")==0){
                if(id==0)dx=-.95f*b.gallery[0];
                else dz=-.95f*b.gallery[1];
            }else if(n.find("steel")==0)dz=1.04f*b.steel[id];
            else if(n.find("tower")==0){
                door=true;
                id=0;
                for(size_t k=6;k<n.size();++k)id=id*10+n[k]-'0';
                angle=b.tower[id]*(n[5]=='L'?-1.f:1.f)*((id==1||id==4||id==6||id==8||id==10||id==11)?1.f:-1.f)*BridgePuzzle::towerAngle;
            }else if(n=="linen" && b.linenAtWash){
                dx=layout::wash[0]-layout::closet[0];
                dz=layout::wash[1]-layout::closet[1]-.183f;
                dy=.25f-.931f;
            }else if(door){
                float open=b.door[id-1];
                if(id==1 && b.released && !b.hasKey){
                    if(!open)open=.074f;
                    if(b.story.doorBeat>2.42f)open-=.095f*sinf((3.4f-b.story.doorBeat)*3.2057f);
                }
                angle=open*((id==2||id==5)?-pi:pi);
            }
            else if(n.find("drawer")==0)dx=.39f*b.drawer[id];
            else if(fire){
                bool nearFire=n.find("flameForge")==0 ? !b.bedroom && fabsf(camera.x-p.range.center[0])<8 && fabsf(camera.z-p.range.center[2])<7
                                    : n.find("flameAlchemy")==0 ? b.secondFloor && fabsf(camera.x-p.range.center[0])<4 && fabsf(camera.z-p.range.center[2])<4
                                    : n.find("flameFeast")==0 ? b.secondFloor && b.reading && fabsf(camera.z-4.89f)<4
                                    : n.find("flameHall")==0 ? b.secondFloor && !b.reading && fabsf(camera.x-(id<5?2.8f:-2.8f))<4 : id>=5 ? b.reading && fabsf(camera.x+2.8f)<4 && fabsf(camera.z+9.1f)<4
                                    : fabsf(camera.x+9.33f)<6 && fabsf(camera.z-2.8f)<6;
                angle=nearFire?time*(id>=5?4.7f:9.f)+id*3.34f:0;
            }else if(n=="peel" || n=="batch3" || n=="batch5"){
                if(peel){
                    dz=(b.baking==3?1-b.bakeTime/1.4f:(8-b.bakeTime)/2)*.83f;
                    if(n!="peel")dy=.033f;
                }
            }else if(n[0]=='g'||n[0]=='b'){
                bool gate=n[0]=='g';
                float spin=gate?b.hoist*pi*5:b.lowering()*pi*9+
                    (b.entry.brake?.34f*b.entry.brakeTravel():.06f*sinf(b.entry.jerk*19));
                if(n.substr(1)=="drum")angle=spin;
                if(n.substr(1)=="crank")angle=pi/12-2*spin;
                if(n=="glever" && !b.entry.secured && (lever==6 || b.hoist>0))angle=-.62f;
            }
            float token=hidden?-1000:angle+dx+dy+dz;
            if(p.last==token)continue;
            p.last=token;
            auto r=p.range;
            float c=cosf(angle),s=sinf(angle);
            auto rotate=[&](float& x,float& y,float& z){
                float a=x;
                if(door){x=c*a+s*z;z=-s*a+c*z;}
                else if(n=="bdrum" || n=="bcrank"){float h=y;y=c*h+s*z;z=c*z-s*h;}
                else if(fire){x+=.063f*s*y;z+=.109f*cosf(angle*1.23f)*y;y*=1+.17f*sinf(angle*.91f);}
                else{x=c*a-s*y;y=s*a+c*y;}
            };
            for(unsigned i=0;i<r.count;i++){
                auto& v=p.current[i];v=p.source[i];
                if(hidden){v.x=r.center[0];v.y=r.center[1];v.z=r.center[2];continue;}
                v.x-=r.center[0];v.y-=r.center[1];v.z-=r.center[2];
                rotate(v.x,v.y,v.z);
                v.x+=r.center[0]+dx;v.y+=r.center[1]+dy;v.z+=r.center[2]+dz;
                float x=decode(v.normal[0]),y=decode(v.normal[1]),z=decode(v.normal[2]);
                rotate(x,y,z);
                v.normal[0]=encode(x);v.normal[1]=encode(y);v.normal[2]=encode(z);
            }
            upload(r.first*sizeof(Vertex),r.count*sizeof(Vertex),p.current.data());
        }
    }
};
