#include <fstream>
#include <vector>
#include <cstring>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "debug_checkpoint.h"
#include "motion.h"
#include "../Quest/rooms.h"
#include "../Quest/room_animation.h"
using B=BridgePuzzle;
static checkpoint::State state;
#include "../Quest/ambience.h"
static Ambience ambience;
extern "C" __declspec(dllexport) int startSound(unsigned seed){
    try{
        ambience.load([](const char* name){
            std::ifstream input(std::string("assets/")+name,std::ios::binary);
            return std::vector<char>(std::istreambuf_iterator<char>(input),{});
        },seed);
        return 1;
    }catch(...){return 0;}
}
extern "C" __declspec(dllexport) void mixSound(int16_t* out,int frames){
    ambience.render(out,frames);
}
extern "C" __declspec(dllexport) void soundFocus(int focused){
    if(focused)ambience.listen(state.camera.x,state.camera.z,state.heading,state.game,state.sceneTime<5.75f || state.game.visibleCaption()>=0);
    else ambience.mute();
}
extern "C" __declspec(dllexport) int soundLevel(int group,int change){
    auto& levels=ambience.levels;
    if(group<0 || group>=SoundLevels::Count)return -1;
    int result=levels.set(group,levels.index[group]+change);
    return change && !levels.write("sound-levels.txt")?-1:result;
}
extern "C" __declspec(dllexport) void loadLevels(){ambience.levels.read("sound-levels.txt");}
extern "C" __declspec(dllexport) float handCurl(int hand,float squeeze){return state.game.handCurl(hand,squeeze);}
extern "C" __declspec(dllexport) int visibleCaption(){return state.game.visibleCaption();}
extern "C" __declspec(dllexport) int entryCaption(){
    return state.game.entry.caption>0?state.game.entry.words:-1;
}
static RoomAnimation fittings;
extern "C" __declspec(dllexport) const char* sourceStamp(){return QUEST_SOURCE;}
using Upload=void(*)(size_t,size_t,const void*);
extern "C" __declspec(dllexport) void animateRooms(const float* view,Upload upload){
    auto b=state.game;
    // The test camera can inspect a recorded pose without advancing play.
    b.baking=int(view[505]);b.bakeTime=view[506];
    b.drawer[0]=view[502];b.drawer[1]=view[503];
    fittings.update(b,int(view[499]),view[13],{view[0],view[2]},view[1],upload);
}
static Solids<B::XYZ> solids;
static float pitch=0, pull=0, height=0;
static int last=0,lever=0;
static const char* file="windows-point.txt";
extern "C" __declspec(dllexport) int start(){
    std::ifstream in("assets/world.bin",std::ios::binary);
    auto word=[&](){int n=0;in.read((char*)&n,4);return n;};
    int counts[29],cells=0,total=0;
    for(int& n:counts){n=word();cells+=word();total+=n;}
    if(word()!=0x39524f43)return 0;
    in.seekg(cells*20,std::ios::cur);
    std::vector<char> v(word()),i(total*4);
    in.read(v.data(),v.size());in.read(i.data(),i.size());
    if(!in)return 0;
    fittings.load(v.data(),v.size());
    solids.load(v.data(),v.size(),i.data(),counts);
    return 1;
}
// Controls are intentionally independent of OpenXR. All dimensions in metres.
extern "C" __declspec(dllexport) int tick(float dt,float strafe,float forward,float turn,float look,
        int buttons,int preset,float* out){
    int event=0;
    int index=0;
    if(preset>=55 && preset<=58){
        index=1+(preset-55)/2;preset=9+(preset-55)%2;
    }
    if(preset==9)event=checkpoint::write(checkpoint::slotPath(file,index),state)?1:-1;
    if(preset==10 && !checkpoint::read(checkpoint::slotPath(file,index),state)){event=-1;preset=0;}
    if((preset>0 && preset<=8) || preset==10 || preset==11 || preset==12 || preset==13 || preset==14 || preset==15 || preset==16 || preset==17 || preset==18 || preset==19 || preset==20 || preset==21 || preset==22 || preset==23 || preset==24 || preset==25 || preset==26 || preset==27 || preset==28 || preset==29 || (preset>=30 && preset<=54)){
        if(preset>=31)state=checkpoint::preset(checkpoint::Access+preset-31);
        lever=0;
        if(preset==30)state=checkpoint::preset(checkpoint::Smithy);
        if(preset==29)state=checkpoint::preset(checkpoint::Alchemy);
        if(preset==28)state=checkpoint::preset(checkpoint::Treasury);
        if(preset==27)state=checkpoint::preset(checkpoint::Chapel);
        if(preset==26)state=checkpoint::preset(checkpoint::Knights);
        if(preset==25)state=checkpoint::preset(checkpoint::Ballroom);
        if(preset==24)state=checkpoint::preset(checkpoint::Guest);
        if(preset==23)state=checkpoint::preset(checkpoint::Regalia);
        if(preset==22)state=checkpoint::preset(checkpoint::Study);
        if(preset==21)state=checkpoint::preset(checkpoint::Hearth);
        if(preset==20)state=checkpoint::preset(checkpoint::Library);
        if(preset==19)state=checkpoint::preset(checkpoint::Reading);
        if(preset==18)state=checkpoint::preset(checkpoint::Dressing);
        if(preset==17)state=checkpoint::preset(checkpoint::Bedroom);
        if(preset==16){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={3.86f,-2.8f};
            state.heading=-1.57079633f;
        }
        if(preset==15){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={2.8f,-6.52f};
            state.heading=0;
            state.game.door[4]=1;
        }
        if(preset==14){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={-3.42f,-6.57f};
            state.heading=-.22f;
            state.game.door[3]=1;
        }
        if(preset==13){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={-6.97f,-2.8f};
            state.heading=1.57079633f;
            state.game.door[2]=1;
        }
        if(preset==12){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={-6.49f,3.15f};
            state.heading=1.77f;
            state.game.door[2]=1;
        }
        if(preset==11){
            state=checkpoint::preset(checkpoint::Yard);
            state.camera={-3.51f,6.415f};
            state.heading=3.14159265f;
            state.game.hasKey=true;
            state.game.opened=1<<layout::keyCan;
            state.game.door[0]=state.game.door[1]=1;
        }
        if(preset<9)state=checkpoint::preset(preset);
        pitch=preset==36?0:preset==35?-.78f:preset>=31?-.13f:preset==2?-.4f:preset==11?-.18f:preset==12?-.20f:preset==14?-.19f:preset==15?-.14f:preset==16?-.12f:preset==17?-.16f:preset==18?-.135f:preset==19?-.21f:preset==20?-.17f:preset==21?-.267f:preset==22?-.204f:preset==23?-.109f:preset==24?-.255f:preset==26?-.157f:preset==27?-.103f:preset==28?-.165f:preset==29?-.172f:0;
        pull=height=0;
        event=2;
    }
    auto& p=state.camera;
    auto& yaw=state.heading;
    auto& b=state.game;
    b.scene=&solids;
    int edge=buttons&~last;
    last=buttons;
    if(edge&4){lever=0;b.cycle(p,yaw+3.14159265f);pull=height=0;}
    if(edge&8 && b.active==B::Emma && b.phase==B::Open)b.duck=!b.duck;
    if(edge&16)b.browse(0);
    if(edge&32)b.browse(1);
    if(b.patrolTick(p,dt,lever))yaw=pitch=pull=height=0;
    b.posture(dt,p);
    yaw+=turn;
    pitch=std::clamp(pitch+look,-1.37f,1.569f);
    Point d=Point{strafe,-forward}.rotate(yaw);
    float speed=(1.65f-1.09f*b.cameraCrouch())*dt/std::max(1.f,hypotf(d.x,d.z));
    if(b.onStairs() || b.atLanding(p))p=b.moveStick(p,{d.x*speed,d.z*speed});
    else for(auto step:{Point{d.x*speed,0},Point{0,d.z*speed}})
        if(b.travel(p,p+step))p=p+step;
    float eye=B::floorAt(p)+b.elevation()+(b.active==B::Emma?1.47f-.82f*b.crouch:1.62f);
    height=std::clamp(height+dt*((buttons&128?1.f:0)-(buttons&256?1.f:0)),-.57f,.73f);
    pull=std::clamp(pull+dt*(buttons&64?.65f:-1.f),0.f,.54f);
    B::Input h[2];
    for(int i=0;i<2;++i){
        Point pos=p+Point{i?.19f:-.19f,-.41f+pull}.rotate(yaw);
        float y=eye-(b.cameraCrouch()>.5f?.24f:.29f)+height;
        h[i]={true,float((buttons>>i)&1),pos.z,pos.x,y,-sinf(yaw)*cosf(pitch),sinf(pitch),-cosf(yaw)*cosf(pitch)};
        out[24+i*3]=pos.x;out[25+i*3]=y;out[26+i*3]=pos.z;
    }
    b.update(p,h,dt);
    int drive=int(bool(buttons&2048))-int(bool(buttons&4096));
    int focus=updateRooms(b,p,yaw,dt,(edge&1024)!=0,drive,lever,event,false,int(bool(buttons&8192))-int(bool(buttons&16384)));
    float machine[]={b.door[0],b.door[1],float(b.opened),float(b.hasKey),b.hoist,b.raised,
                     float(focus),float(lever),float(b.released)};
    std::copy(machine,machine+9,out+492);
    out[505]=float(b.baking);out[506]=b.bakeTime;
    out[507]=b.door[4];out[504]=b.door[3];out[501]=b.door[2];out[502]=b.drawer[0];out[503]=b.drawer[1];
    state.animation+=dt;
    state.sceneTime+=dt;

    float values[]={p.x,eye,p.z,yaw,pitch,b.lowering(),b.gateHeight(),float(b.active),float(b.phase),
        float(b.side),float(b.stored),float(b.inventoryHand),float(b.guided),state.animation,
        float(b.ready()),b.progress,b.people[0].p.x,b.people[0].p.z,b.people[1].p.x,b.people[1].p.z,
        float(b.role(0)),float(b.role(1)),state.sceneTime,float(b.blocked)};
    std::copy(values,values+24,out);
    B::XYZ tip=b.poleFront(),end=b.poleBack();
    if(b.phase==B::Search){
        auto a=B::pickerTip;
        auto t=a+Point{0,B::staffLength}.rotate(B::pickerAngle);
        tip={a.x,B::floorAt(a)+.098f,a.z};
        end={t.x,B::floorAt(t)+.098f,t.z};
    }
    float tool[]={tip.x,tip.y,tip.z,end.x,end.y,end.z};
    std::copy(tool,tool+6,out+30);
    for(int i=0;i<2;++i){
        motion::Pose pose;
        pose.solve(b,i,{p.x,eye,p.z},state.animation,0);
        auto m=out+36+i*228;
        std::memcpy(m,pose.bone,sizeof(pose.bone));
        m[224]=pose.blink;m[225]=b.atGate(i)?-b.people[i].hold:b.people[i].hold;
        m[226]=b.people[i].walk;m[227]=b.atGate(i)?0:b.people[i].hold;
    }
    return event;
}
