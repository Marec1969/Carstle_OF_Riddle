#pragma once
#include <algorithm>
#include <cmath>
#include "solids.h"
#include "layout.h"
#include "study_clock.h"

struct Point {
    float x=0,z=0;
    Point operator+(Point b)const{return {x+b.x,z+b.z};}
    Point operator-(Point b)const{return {x-b.x,z-b.z};}
    Point rotate(float angle)const{return {cosf(angle)*x+sinf(angle)*z,cosf(angle)*z-sinf(angle)*x};}
};

struct PatrolStop {float x,z,y; int door=-1;};
struct BridgePuzzle {
    enum Phase {Search, Carry, Hooked, Lowering, Open};
    enum Hint {None=-1, Stowed, Take, Switch, Crawl, PlayingFinn, PlayingEmma, PlayingOskar};
    struct Input {bool tracked; float grip,z,x,y,dx,dy,dz,trigger=0,rx=0,ry=0,rz=0;};
    struct XYZ {
        float x,y,z;
        XYZ operator+(XYZ b)const{return {x+b.x,y+b.y,z+b.z};}
        XYZ operator-(XYZ b)const{return {x-b.x,y-b.y,z-b.z};}
        XYZ operator*(float f)const{return {x*f,y*f,z*f};}
        float dot(XYZ b)const{return x*b.x+y*b.y+z*b.z;}
        float length()const{return sqrtf(dot(*this));}
        XYZ unit()const{return *this*(1/std::max(.00001f,length()));}
    };
    #include "entry.h"
    #include "story.h"
    static constexpr float staffLength=layout::pickerLength, descent=4.f, detach=2.49f;
    const Solids<XYZ>* scene=nullptr;
    bool guided=false,blocked=false;
    bool carrying()const{return ((phase==Carry && !stored) || picking()) && guided;}
    static float ease(float t){
        t=std::clamp(t,0.f,1.f);
        return t*t*(3-2*t);
    }
    bool assisting()const{return phase==Hooked || (phase==Lowering && elapsed<detach);}
    float follow()const{
        return phase==Lowering?ease(elapsed/detach):(phase==Open?1.f:0.f);
    }
    float stationZ()const{return 17.36f+.22f*progress+.21f*follow();}
    float settle()const{return phase==Open?1.f:(phase==Lowering?ease((elapsed-detach)/1.08f):0.f);}
    XYZ tip{}, handle{0,.95f,17.26f};
    float lugX=.54f,lugHeight=1.8f,baseProgress=0;
    static constexpr float reach=staffLength-layout::pickerTail, stroke=.48f;
    // Rotate the same attachment point as the ironwork on the deck.
    float releaseFraction()const{return asinf(stroke/lugHeight)/1.57079633f;}
    XYZ anchor()const{
        float fraction=phase==Lowering || phase==Open?
            releaseFraction()+(1-releaseFraction())*ease(std::min(elapsed,detach)/descent):
            progress*releaseFraction();
        float a=(1-fraction)*1.57079633f;
        return {lugX,lugHeight*sinf(a)-.42f*cosf(a),12.6f+lugHeight*cosf(a)+.42f*sinf(a)};
    }
    XYZ rear()const{
        float f=follow();
        return {handle.x,handle.y+(1.05f-handle.y)*f,handle.z+stroke*progress+.45f*f};
    }
    XYZ poleFront()const{
        if(phase==Carry || (picking() && guided))return tip;
        if(phase==Open && toolOwner()>=0 && toolOwner()!=active){
            auto pos=people[slotFor(toolOwner())].p;
            return {pos.x+.3f,floorAt(pos)+.73f+reach,pos.z};
        }
        if(phase==Open && entry.fruit==Entry::Branch)return branchHook();
        if(phase==Open && entry.fruit>=Entry::Picked && entry.limb<10)return {20.7f,floorAt({20.7f,25.85f})+.1f,25.85f};
        XYZ a=anchor();
        // Ease the hook back toward shore, in line with the two helpers.
        return a+(XYZ{handle.x,.091f,16.67f}-a)*settle();
    }
    XYZ poleBack()const{
        if(phase==Carry || (picking() && guided))return handle;
        if(phase==Open && toolOwner()>=0 && toolOwner()!=active){
            auto pos=people[slotFor(toolOwner())].p;
            return {pos.x+.3f,floorAt(pos)+.73f,pos.z};
        }
        if(phase==Open && entry.fruit==Entry::Branch)return handle;
        if(phase==Open && entry.fruit>=Entry::Picked && entry.limb<10){
            auto end=pickerTip+Point{0,staffLength}.rotate(pickerAngle);
            return {end.x,floorAt(end)+.1f,end.z};
        }
        XYZ h=rear();
        return h+(XYZ{handle.x,.012f,16.67f+staffLength}-h)*settle();
    }
    XYZ onShaft(float z)const{
        XYZ p=poleFront();
        XYZ end=poleBack();
        float t=(z-p.z)/std::max(.1f,end.z-p.z);
        return {p.x+(end.x-p.x)*t,p.y+(end.y-p.y)*t,z};
    }
    bool catches(){
        for(float x:{-.54f,.54f})for(float y:{1.8f,2.2f}){
            float d=hypotf(tip.x-x,tip.y-y);
            if(d<.215f && fabsf(tip.z-13.02f)<.255f && (XYZ{x,y,13.02f}-handle).length()<=reach+.001f && !occupied({x,y,13.02f},handle)){
                lugX=x;lugHeight=y;
                return true;
            }
        }
        return false;
    }
    Phase phase=Search;
    Hint hint=None;
    int side=1;
    float elapsed=0;
    float pullStart=0;
    float progress=0;
    // X/B select the hand presenting the picker.
    bool stored=false;
    int inventoryHand=-1;
    enum Role {Finn, Emma, Oskar};
    int active=Oskar;
    bool gate=false,duck=false,courtyard=false,awaitBank=false,reversed=false;
    float lift=0,crouch=0,roleNotice=0;
    // The two walkers hold the inactive characters. Oskar fills the vacant slot.
    int role(int slot)const{return slot==active?Oskar:slot;}
    int slotFor(int who)const{return who==active?-1:who==Oskar?active:who;}
    float scaleOf(int slot)const{return role(slot)==Emma?.9535f:role(slot)==Oskar?1.055f:1.f;}
    bool cellar=false,hatchKey=false,knowsCode=false,dungeonKey=false;
    float steel[2]={};
    bool inCellar(Point p)const{
        float x=p.x,z=p.z;
        if(hypotf(x-8,z+8)<=2.f)return true;
        if(fabsf(x-8)<=.255f && ((z>=-6.1f && z<=-5.15f)||fabsf(z)<=.41f))return true;
        if(fabsf(z+8)<=.255f){
            if(steel[0]>=.98f && x>=5.16f && x<=6.1f)return true;
            if(steel[1]>=.98f && fabsf(x)<=.41f)return true;
        }
        if(x>=.4f && x<=5.2f && fabsf(z+8)<=1.8f)return true;
        if(x<=-.4f && x>=-5.2f && fabsf(z+8)<=1.8f)
            return !(z> -7.1f && x<-.7f && x> -5.0f) && !(z< -9.03f && x< -1.34f && x> -4.81f);
        if(fabsf(x-8)>1.8f || fabsf(z)<.4f || fabsf(z)>5.2f)return false;
        if(z<0)return !(fabsf(x-8.72f)<.66f && z> -5.02f && z< -1.69f) && !(x>9.61f && fabsf(z+2.95f)<.72f);
        if(fabsf(x-8)<.58f && z>1.73f && z<3.12f)return false;
        if(fabsf(x-8)<1.32f && z>3.f && z<4.13f)return false;
        return fabsf(x-8)<(z<2.5f?.99f:1.55f) && z<4.93f;
    }
    StudyClock clock;
    float gallery[2]={};
    bool onGallery(Point p)const{
        if(!bedroom || onStairs())return false;
        constexpr float x=layout::galleryX,z=layout::galleryZ,r=layout::galleryHalf-.18f;
        bool along=fabsf(p.x-x)<=r && p.z>=5.16f && p.z<=z+r;
        bool across=fabsf(p.z-z)<=r && p.x>=x-r && p.x<=-5.16f;
        if(!secondFloor){
            if(gallery[0]<.99f && p.z<5.68f)along=false;
            if(gallery[1]<.99f && p.x> -5.68f)across=false;
        }
        return along || across;
    }
    void galleryWing(Point p){
        if(!onGallery(p))return;
        if(p.z<6.25f)reading=true;
        if(p.x> -6.14f)reading=false;
    }
    bool bedroom=false,reading=false,secondFloor=false;
    // Unwrapped angle around the tower. Zero faces the opening towards
    // the local -X door, one complete revolution climbs one storey.
    static constexpr float turn=6.28318530718f, mouth=turn/16;
    float stairAngle=-1;
    bool onStairs()const{return stairAngle>=-mouth;}
    static Point localStair(Point p){
        float sign=p.x<0?-1.f:1.f;
        return {sign*p.x-8,sign*p.z-8};
    }
    static float stairHeight(float angle){
        // Smooth over the risers, keeping the connecting wedge flat.
        int level=int(angle/turn);
        float fraction=std::clamp((angle-level*turn-mouth)/(turn-2*mouth),0.f,1.f);
        return (level+fraction)*2.8f;
    }
    float elevation()const{return dive.diver==active?-dive.depth:cellar?-3.2f:onStairs()?stairHeight(stairAngle):secondFloor?5.6f:bedroom?2.8f:0.f;}
    bool stairPosition(Point p)const{
        Point r=localStair(p);
        float radius=hypotf(r.x,r.z);
        if(!released || !(stairAngle>=-mouth && stairAngle<=2*turn+mouth))return false;
        int level=int(stairAngle/turn+.5f);
        return bedroom==(level>0) && secondFloor==(level==2) && reading==(bedroom && p.x<0) &&
               radius>=.45f && radius<1.35f && fabsf(remainderf(atan2f(r.z,-r.x)-stairAngle,turn))<.001f;
    }

    bool released=false,hasKey=false;
    int opened=0;
    int baking=0;
    float bakeTime=0;
    float tower[12]={};
    bool linenAtWash=false;
    float door[5]={},drawer[2]={};
    int drawerMask=0;
    float raised=0,hoist=0;

    bool atGate(int slot)const{return gate && !released && role(slot)!=Emma;}
    bool machineZone(Point p)const{return released && p.x< -2 && p.z>innerLimit-.04f && p.z<outerLimit+.2f && p.x> -5.4f;}
    bool obstructed(bool bridge)const{
        for(int i=0;i<2;++i){
            const auto& m=people[i];
            // The two lifters stand at z=10.55, outside the crawl passage.
            // Only their initial release may ignore the winch safety margin.
            if(!bridge && atGate(i) && m.hold>.99f && m.p.z>=10.52f)continue;
            if(fabsf(m.p.x)<1.65f && (bridge?(m.p.z>12.18f && m.p.z<17.15f):
                                              (m.p.z>9.31f && m.p.z<10.57f)))return true;
        }
        return false;
    }
    // Local wing depth is centred on 8 m. Keep the existing body clearance.
    static constexpr float innerLimit=8.f-layout::roomHalfDepth+.20f;
    static constexpr float outerLimit=8.f+layout::roomHalfDepth-.20f;
    bool openWestWing(Point p)const{
        if(p.x<5.46f || p.x>outerLimit || fabsf(p.z)>5.20f || fabsf(p.z)<.4f)return false;
        if(!dive.weight && hypotf(p.x-layout::weightX,p.z-layout::weightZ)<layout::weightR+.16f)return false;
        for(int i=layout::stableStart;i<int(sizeof(layout::furniture)/sizeof(layout::furniture[0]));++i){
            auto f=layout::furniture[i];
            if(i==layout::stableStart){
                if(Entry::leafBlocks(p,entry.pen))return false;
                if(entry.pen>.99f && p.x>7.58f && p.x<8.65f && p.z> -3.99f &&
                   (entry.pony>2.7f || dive.horse>3.32f))continue;
            }
            if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
        }
        return true;
    }
    bool northWing(Point p)const{
        if((door[3]<1 && door[4]<1 && tower[2]<1) || p.z> -5.46f || p.z< -outerLimit || fabsf(p.x)>5.20f)return false;
        if(p.z> -innerLimit)return door[p.x>0?4:3]>=1 && fabsf(fabsf(p.x)-3.15f)<.46f;
        if(fabsf(p.x)<.4f && fabsf(p.z+8)>.26f)return false;
        for(int i=layout::bakeryStart;i<layout::stableStart;++i){
            auto f=layout::furniture[i];
            if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
        }
        return true;
    }
    bool bakery(Point p)const{return p.x<-.2f && northWing(p);}
    bool kitchen(Point p)const{
        if((door[2]<1 && tower[1]<1) || p.x> -5.46f || p.x< -outerLimit || fabsf(p.z)>5.20f)return false;
        if(p.x> -innerLimit)return door[2]>=1 && fabsf(p.z-3.15f)<.46f;
        if(p.z>3.59f && p.x> -(innerLimit+.16f))return false;
        if(fabsf(p.z)<.4f && fabsf(p.x+8)>.26f)return false;
        for(int i=7;i<layout::bakeryStart;i++){
            auto f=layout::furniture[i];
            if(i==11 && feast.lift>=3)f={-9.60f,1.02f,.21f,.57f};
            if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
        }
        auto table=layout::furniture[8];
        for(int i=0;i<2;++i)
            if(drawer[i]>.01f && fabsf(p.z-table.z-(i?-.48f:.48f))<.61f &&
               p.x>table.x && p.x<table.x+table.w+.13f+.39f*drawer[i])return false;
        return true;
    }
    bool inT2(Point p)const{
        if(!released || door[1]<1 || bedroom)return false;
        // The reveal overlaps both the R2 walkable area and the circular floor.
        return hypotf(p.x+8,p.z-8)<=layout::t2Radius-.20f ||
            (p.x>=-7.f && p.x<=-5.17f && fabsf(p.z-layout::t2Entry)<=layout::t2Width*.5f-.18f);
    }
    bool insideRoom(Point p)const{
        float x=fabsf(p.x);
        if((door[p.x<0]<1 && (p.x<0 || tower[0]<1)) || x<2.10f || x>5.20f || p.z>outerLimit)return false;
        if(p.z<innerLimit)return door[p.x<0]>=1 && fabsf(x-3.15f)<.46f;
        if(x>3.59f && p.z<(innerLimit+.16f))return false;
        for(int i=0;i<7;i++){
            auto f=layout::furniture[i];
            if(fabsf(p.x-f.x)<f.w+.17f && fabsf(p.z-f.z)<f.d+.17f)return false;
        }
        return true;
    }
    float lane(int slot)const{return atGate(slot)?(role(slot)==Finn?-1.f:1.f):((slot!=int(reversed))?1.f:-1.f);}
    void cycle(Point& player,float facing=3.14159265f){
        bag.close();bag.item=Bag::Empty;inventoryHand=-1;
        if(entry.stone>=0)entry.stone=-1;
        int next=(active+1)%3;
        places[active]={bedroom,reading,secondFloor,cellar,stairAngle};
        auto dest=places[next];
        bedroom=dest.upper; reading=dest.west; secondFloor=dest.top;
        cellar=dest.below; stairAngle=dest.angle;
        Walker previous[2]={people[0],people[1]};
        Point start=previous[slotFor(next)].p;
        for(int i=0;i<2;++i){
            int who=i==next?Oskar:i;
            if(who==active){
                people[i]=Walker{player,facing};
                if(released && !entry.secured && active!=Emma && player.z>=10.52f)people[i].waypoint=2;
                if(!released && (together() || phase==Open))people[i].waypoint=2;
                // Leave the newly controlled helper's stance free along the shaft.
                if(assisting() && fabsf(start.z-stationZ())<.49f)people[i].waypoint=3;
            }else people[i]=previous[slotFor(who)];
        }
        // Oskar changes array slots on Finn -> Emma but keeps his grip side.
        if(active==Finn && (phase==Carry || together()))reversed=!reversed;
        active=next;
        player=start;
        if(phase==Open && active==Emma)gate=true;
        if(phase==Carry && !stored)inventory(side);
        if(phase==Open && stored){
            if(entry.fruit==Entry::Tool)entry.owner=active;
            else if(entry.extraTool>=0)entry.extraTool=active;
            else stored=false;
            inventoryHand=-1;
        }
        guided=blocked=pulling=false;
        awaitBank=phase==Hooked && !inPullArea(player);
        roleNotice=1.15f;
    }
    static bool inPullArea(Point p){
        return fabsf(p.x)<=1.65f && p.z<=20.3f && p.z>=17.05f;
    }
    float cameraCrouch()const{return active==Emma?crouch:0.f;}
    void posture(float dt,Point player){
        if(active!=Emma || phase!=Open)return;
        if(player.z<5.8f)courtyard=true;
        bool under=!released && player.z<10.52f && player.z>9.35f;
        float target=(duck || under)?1.f:0.f;
        crouch+=std::clamp(target-crouch,-dt*1.65f,dt*1.65f);
    }
    float gateHeight()const{return released?.98f*lift+2.42f*hoist:.98f*lift*lift*(3-2*lift);}
    void inventory(int hand){
        if(phase!=Carry && !picking())return;
        elapsed=0;
        if(!stored){guided=false;stored=true;inventoryHand=-1;}
        else inventoryHand=inventoryHand==hand?-1:hand;
    }
    bool target(Point from,float yaw,Point& result)const{
        if(dive.riding())return false;
        if(together() || from.z<10.52f || cameraCrouch()>0)return false;
        constexpr Point stops[]={{.46f,26},{6,23},{13,22},pickerTip,{0,17.74f},{0,11.65f}};
        float best=.925f;
        bool found=false;
        for(auto p:stops){
            if(!walkable(p))continue;
            if((p.z<17 || from.z<17) && (phase!=Open || fabsf(from.x)>1.17f || fabsf(p.x)>1.17f))continue;
            auto d=p-from;
            float distance=hypotf(d.x,d.z);
            if(distance<1 || distance>25)continue;
            float alignment=-(d.x*sinf(yaw)+d.z*cosf(yaw))/distance-.001f*distance;
            if(alignment>best){best=alignment;result=p;found=true;}
        }
        return found;
    }
    bool gripDown[2]={},triggerDown[2]={};
    bool held[2]={},pulling=false;
    static constexpr Point pickerTip{20.7f,25.85f};
    static constexpr float pickerAngle=2.34f;

    float lowering()const{
        if(phase==Open)return 1-raised;
        if(phase==Lowering){
            float t=std::min(elapsed/descent,1.f);
            return releaseFraction()+(1-releaseFraction())*t*t*(3-2*t);
        }
        return releaseFraction()*progress;
    }
    bool together()const{return phase==Hooked || phase==Lowering;}
    struct Walker {
        Point p;
        float yaw=0,stride=0,walk=0,hold=0;
        int waypoint=0;
        float look=0;
    };
    Walker people[2]={{{friends[0].x,friends[0].z},.26f},{{friends[1].x,friends[1].z},-.26f}};
    #include "bag.h"
    #include "feast.h"
    #include "dive.h"
    #include "patrol.h"
    float helperZ(int i)const{
        return stationZ()+(people[i].waypoint==3 && assisting()?.56f:0.f);
    }
    bool ready()const{return people[0].hold>.99f && people[1].hold>.99f;}
    void advance(float dt,Point player){
        if(dive.riding() || (dive.rig && !dungeonKey))return;
        for(int i=0;i<2;i++){
            Walker& m=people[i];
            if(places[role(i)].away()){
                // A waiting friend can step aside on a level floor, never on a spiral or at a task.
                auto loc=places[role(i)];
                auto a=watch.position();
                if(entry.secured && watch.target!=role(i) && !loc.below && loc.angle==-1 &&
                   fabsf(loc.height()-a.y)<.45f && Entry::distance(m.p,{a.x,a.z})<3.7f &&
                   clearSight(a,m.p,loc.height())){
                    auto map=*this;
                    map.cellar=false;map.stairAngle=-1;map.bedroom=true;
                    map.reading=loc.west;map.secondFloor=loc.top;
                    Point d=m.p-Point{a.x,a.z};
                    float k=dt*1.13f/std::max(.01f,hypotf(d.x,d.z));
                    for(float turn:{0.f,1.31f,-1.31f}){
                        auto v=d.rotate(turn);
                        auto q=m.p+Point{k*v.x,k*v.z};
                        if(map.walkable(q) && !map.onGallery(q) && !map.atLanding(q)){
                            m.p=q;m.yaw=atan2f(v.x,v.z);m.stride+=dt*6.2f;m.walk=1;break;
                        }
                    }
                }else m.walk=0;
                continue;
            }
            float s=lane(i);
            bool leave=phase>=Lowering && !assisting();
            Point goal=m.p;
            if(phase==Search && role(i)==Finn && story.lead>=.75f && m.p.z>17.36f && m.p.z<24.5f && fabsf(m.p.x)<2){
                goal={-1.12f,17.36f};
                if(m.p.z<17.39f)m.waypoint=2;
            }
            if(phase!=Search){
                if(released){
                    if(entry.secured && m.waypoint==2 && role(i)!=Emma && m.p.z>1.92f && m.p.z<17.15f && fabsf(m.p.x)<1.18f)
                        goal={role(i)==Finn?-.70f:.70f,1.9f};
                    else if(role(i)!=Emma && m.p.z>=10.52f && m.p.z<11.79f && m.waypoint==2)
                        goal={role(i)==Finn?-.805f:.805f,11.8f};
                }else if(atGate(i)){
                    // Two lanes meet the crossbar on either side of the opening.
                    goal={s*.805f,10.55f};
                    if(m.p.z>17.15f && fabsf(m.p.x)>.86f)goal.z=17.16f;
                }
                else if(leave && !gate)goal={s*1.98f,18.35f};
                else if(gate){ /* Emma waits at her last position. */ }
                else if(!m.waypoint)goal={s*1.47f,20.5f};
                else if(m.waypoint==1)goal={s*1.47f,17.36f};
                else {
                    float z=helperZ(i);
                    // Wait outside the aiming lane, then approach from opposite sides.
                    goal={assisting()?onShaft(z).x+s*.51f:s*1.12f,z};
                }
            }
            // After the failed pull Emma circles behind the grip and watches the brake.
            bool inspect=story.inspect && !entry.brake && role(i)==Emma && (phase==Carry || phase==Hooked);
            if(inspect){
                if(m.p.x>-.98f && m.p.z<19.2f)goal={m.p.x,19.28f};
                else if(m.p.x>-2.46f)goal={-2.54f,19.28f};
                else goal={-2.64f,17.48f};
            }
            if(entry.secured && watch.target!=role(i) && (m.waypoint!=2 || entry.joined) && !m.hold && m.p.z<5.24f &&
               Entry::distance(m.p,goal)<.01f){
                auto a=watch.position();
                float dist=Entry::distance(m.p,{a.x,a.z});
                if(a.y<.5f && dist>.1f && dist<3.6f && clearSight(a,m.p,0)){
                    Point away=m.p-Point{a.x,a.z};
                    for(float turn:{0.f,1.3f,-1.3f}){
                        Point d=away.rotate(turn);
                        Point q=m.p+Point{d.x*.24f/dist,d.z*.24f/dist};
                        auto map=*this;map.people[i].p={30,30};map.bedroom=map.cellar=map.reading=map.secondFloor=false;map.stairAngle=-1;
                        if(map.walkable(q) && Entry::distance(q,player)>.63f){goal=q;break;}
                    }
                }
            }
            Point d=goal-m.p;
            float dist=hypotf(d.x,d.z);
            bool moving=dist>.009f;
            float face=m.yaw;
            if(moving && m.hold<.5f)face=atan2f(d.x,d.z);
            else if(inspect || (released && role(i)==Finn && !entry.secured && m.p.z<12.1f))face=3.141593f;
            else if(atGate(i))face=3.14159265f;
            else if(phase!=Search && !gate)face=leave?-s*2.15f:-s*1.57f;
            float turn=atan2f(sinf(face-m.yaw),cosf(face-m.yaw));
            m.yaw+=std::clamp(turn,-dt*4.8f,dt*4.8f);
            float view=atan2f(player.x-m.p.x,player.z-m.p.z)-m.yaw;
            float bearing=atan2f(sinf(view),cosf(view));
            // Release the gaze before crossing the discontinuity directly behind the companion.
            float attention=std::clamp((2.32f-fabsf(bearing))/.76f,0.f,1.f);
            float look=attention*std::clamp(bearing,-.8f,.8f);
            m.look+=std::clamp(look-m.look,-dt*2.35f,dt*2.35f);
            float step=0;
            if(moving && (fabsf(turn)<.75f || m.hold>.01f)){
                step=std::min(dist,dt*(m.hold>0?1.6f:1.88f));
                Point next=m.p+Point{step*d.x/dist,step*d.z/dist};
                // Steer around the player if he is standing in the approach lane.
                if(hypotf(next.x-player.x,next.z-player.z)<.5f && m.waypoint<2)
                    next=m.p+Point{s*step,0};
                if((hypotf(next.x-player.x,next.z-player.z)<.49f && (gate || phase==Carry || m.waypoint==3)) ||
                   (carrying() && hits(next,i,tip,handle))){
                    next=m.p;
                    step=0;
                }
                m.p=next;
                m.stride+=step*5.49f;
            }
            if(!moving && (phase==Carry || phase==Hooked) && m.waypoint<2)++m.waypoint;
            float reach=(assisting() && m.waypoint>=2 && (dist<.02f || m.hold>.5f) && fabsf(turn)<.1f)?1.f:0.f;
            if(assisting() && m.hold>.5f && progress>0)reach=1;
            if(atGate(i) && dist<.02f && m.p.z<10.6f && fabsf(turn)<.1f)reach=1;
            if(inspect || (atGate(i) && role(i)==Oskar && active==Emma && lift==0 && entry.solo<.53f))reach=0;
            m.hold+=std::clamp(reach-m.hold,-dt*5,dt*3);
            m.walk+=std::clamp((step>0 && m.hold<.5f?1.f:0.f)-m.walk,-dt*6,dt*7);
        }
    }
    Point companion(int index)const{
        return people[index].p;
    }
    static constexpr float towerAngle=2.635447f; // 151 degrees, folded against the curved wall
    static bool leafClear(float along,float across,float fraction){
        if(fraction<=0)return true;
        float a=towerAngle*fraction;
        float dx=along-5.678f,dz=fabsf(across-8)-.44f;
        float u=std::clamp(dx*sinf(a)-dz*cosf(a),0.f,.44f);
        return hypotf(dx-u*sinf(a),dz+u*cosf(a))>.205f;
    }
    bool atLanding(Point p)const{
        if(!released)return false;
        bool t3=p.x<0 && p.z<0;
        if(bedroom && t3 && !reading)return false;
        float x=t3?-p.x:p.x,z=t3?-p.z:p.z;
        if(x<5.18f || z<5.18f || x>10.23f || z>10.23f)return false;
        float west=secondFloor?(t3?tower[9]:tower[7]):tower[t3?(bedroom?5:2):(bedroom?3:0)];
        float south=secondFloor?(t3?tower[8]:tower[10]):t3?tower[bedroom?4:1]:(bedroom?tower[6]:tower[11]);
        // Only the T1 ground-floor gate-room leaves pass through the player.
        bool gateRoom=!t3 && !bedroom && !secondFloor;
        if((!gateRoom && !leafClear(x,z,west)) || !leafClear(z,x,south))return false;
        if(west>=1 && x<5.94f && fabsf(z-8)<.278f)return true;
        if(south>=1 && z<5.94f && fabsf(x-8)<.278f)return true;
        // A door opened on either level gives access to the common stair.
        bool accessible=t3 ? tower[1]>=1 || tower[2]>=1 || tower[4]>=1 || tower[5]>=1 || tower[8]>=1 || tower[9]>=1
                           : tower[0]>=1 || tower[3]>=1 || tower[6]>=1 || tower[7]>=1 || tower[10]>=1 || tower[11]>=1;
        float radius=hypotf(x-8,z-8);
        return accessible && radius>=1.35f && radius<=2.21f;
    }
    bool walkable(Point p)const{
        if(dive.riding())return false;
        if(dive.horse>0 && !bedroom && !cellar && Entry::distance(p,dive.pony())<.78f)return false;
        if(cellar)return inCellar(p);
        if(onStairs())return stairPosition(p);
        if(atLanding(p) || onGallery(p))return true;
        if(secondFloor && reading && fabsf(p.x)<=5.20f && p.z>=-(outerLimit-.17f) && p.z<=-(innerLimit+.17f)){
            for(auto f:layout::chapel)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(secondFloor && reading){
            if(fabsf(p.z)>5.20f || p.x< -(outerLimit-.17f) || p.x> -(innerLimit+.17f))return false;
            for(auto f:layout::knights)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(secondFloor && p.x>=(innerLimit+.09f) && p.x<=(outerLimit-.09f) && fabsf(p.z)<=5.20f){
            if(fabsf(p.z)<.4f && fabsf(p.x-8)>.26f)return false;
            if(entry.secured && feast.dog<.95f && fabsf(p.x-8)<.65f && p.z>.22f && p.z<1.09f)return false;
            for(auto f:layout::treasury)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(secondFloor){
            if(fabsf(p.x)>5.20f || p.z<(innerLimit+.19f) || p.z>(outerLimit-.19f))return false;
            for(auto f:layout::ballroom)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(bedroom && p.x>=innerLimit && p.x<=outerLimit && fabsf(p.z)<=5.20f){
            if(fabsf(p.z)<.4f && fabsf(p.x-8)>.26f)return false;
            for(auto f:layout::regalia)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(reading){
            if(fabsf(p.x)<=5.20f && p.z>=-outerLimit && p.z<=-innerLimit){
                if(fabsf(p.x)<.4f && fabsf(p.z+8)>.26f)return false;
                // Keep the glazed door's sweep clear even when opened at close range.
                if(hypotf(p.x-(layout::clockX-.277f),p.z-(layout::clockZ+.286f))<.735f)return false;
                for(auto f:layout::hearth)
                    if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
                return true;
            }
            if(p.x< -outerLimit || p.x> -innerLimit || fabsf(p.z)>5.20f)return false;
            if(fabsf(p.z)<.4f && fabsf(p.x+8)>.26f)return false;
            for(auto f:layout::reading)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        if(bedroom){
            if(fabsf(p.x)>5.2f || p.z<innerLimit || p.z>outerLimit)return false;
            if(fabsf(p.x)<.4f && fabsf(p.z-8.f)>.26f)return false;
            for(auto f:layout::bedroom)
                if(fabsf(p.x-f.x)<f.w+.16f && fabsf(p.z-f.z)<f.d+.16f)return false;
            return true;
        }
        for(int i=0;i<2;i++){
            if(places[role(i)].away())continue;
            Point gap=companion(i)-p;
            if(hypotf(gap.x,gap.z)<.49f)return false;
        }
        const Point trees[]={{27,16.45},{22,21},{-24.36,22},{-28,15.8},{-25,-11},{-20,-22},{14,-25},{23.45,-15.36}};
        if(hypotf(p.x,p.z)>39)return false;
        for(auto tree:trees)if(hypotf(tree.x-p.x,tree.z-p.z)<.75f)return false;
        if(phase==Open){
            if(raised>0 && fabsf(p.x)<1.65f && p.z>12.18f && p.z<17.15f)return false;
            if(active==Emma || released){
                if(inT2(p) || openWestWing(p))return true;
                if(released && (kitchen(p) || northWing(p)))return true;
                if(released && p.z>=5.48f && fabsf(p.x)>1.5f && insideRoom(p))return true;
                if(fabsf(p.x)<5.48f && p.z> -5.48f && p.z<5.49f){
                    if((p.z< -4.95f && fabsf(p.x+.12f)<.71f) ||
                       (p.x< -4.95f && fabsf(p.z+2.66f)<.71f))return false;
                    // Stone coping, posts and the outward crank grip.
                    return hypotf(p.x,p.z)>1.015f &&
                           hypotf(p.x-1.11f,p.z-.2f)>.34f &&
                           hypotf(p.x+.82f,p.z)>.30f;
                }
                if(fabsf(p.x)<1.17f && p.z>=5.48f){
                    if(p.z<=9.35f || p.z>=10.52f)return true;
                    if(released)return entry.secured && hoist>=.82f && fabsf(p.x)<.84f;
                    return lift>=1 && crouch>=.999f && fabsf(p.x)<.49f;
                }
            }else if(fabsf(p.x)<1.17f && p.z>=10.52f)return true;
        }
        return hypotf(std::max(fabsf(p.x)-11.05f,0.f),std::max(fabsf(p.z)-11.05f,0.f))>6.05f;
    }
    // Closest distance between a finite shaft and a vertical capsule.
    // After splitting at both end planes the distance is quadratic on each interval.
    static bool touches(XYZ a,XYZ b,Point p,float lo,float hi,float r){
        XYZ d=b-a;
        float x=a.x-p.x,z=a.z-p.z;
        float t=std::clamp(-(x*d.x+z*d.z)/std::max(.000001f,d.x*d.x+d.z*d.z),0.f,1.f);
        float y=a.y+t*d.y;
        XYZ v{x,a.y-std::clamp(y,lo,hi),z};
        t=std::clamp(-v.dot(d)/std::max(.000001f,d.dot(d)),0.f,1.f);
        XYZ gap=v+d*t;
        return gap.dot(gap)<r*r;
    }
    bool hits(Point p,int i,XYZ front,XYZ grip)const{
        float base=-.018f-.235f*std::max(0.f,hypotf(p.x,p.z)-22);
        float scale=scaleOf(i);
        bool small=role(i)==Emma;
        XYZ axis=(grip-front).unit();
        XYZ end=front+axis*staffLength;
        if(!touches(front,end,p,base,base+1.6f,.63f))return false;
        // Test in body space: shoulders and arms are wider than the torso
        // but much shallower when viewed from the side.
        auto local=[&](XYZ a){
            Point q=(Point{a.x,a.z}-p).rotate(-people[i].yaw);
            return XYZ{q.x,a.y-base,q.z}*(1/scale);
        };
        XYZ start=local(front),tail=local(end);
        auto part=[&](float x,float z,float lo,float hi,float radius){
            return touches(start,tail,{x,z},lo,hi,radius+.032f/scale)
                || touches(start,local(front-axis*.078f),{x,z},lo,hi,radius+.075f/scale);
        };
        if(part(0,.045f,1.43f,1.55f,small?.139f:.116f) ||
           part(0,.016f,.79f,1.24f,.155f) ||
           part(-.13f,.02f,1.24f,1.28f,.105f) || part(.13f,.02f,1.24f,1.28f,.105f))
            return true;
        for(float side:{-1.f,1.f}){
            if(part(side*.21f,.02f,1.02f,1.26f,.071f) ||
               part(side*(small?.285f:.25f),.055f,.68f,1.02f,.069f))return true;
            if(!small && part(side*.10f,.025f,.075f,.77f,.101f))return true;
        }
        return small && (part(0,.055f,.25f,.37f,.301f) || part(0,.04f,.46f,.65f,.237f));
    }
    bool occupied(XYZ front,XYZ grip)const{
        for(int i=0;i<2;++i)if(hits(people[i].p,i,front,grip))return true;
        XYZ axis=(grip-front).unit(),end=front+axis*staffLength;
        // Raised deck underside. Keep the eyelets outside the solid backing.
        if(phase!=Open && touches(front,end,{0,12.6f},0,4,1.95f)){
            float t=fabsf(end.z-front.z)<.00001f?0.f:std::clamp((13.f-front.z)/(end.z-front.z),0.f,1.f);
            XYZ p=front+(end-front)*t;
            if(std::min(front.z,end.z)<12.97f && std::max(front.z,end.z)>12.5f &&
                fabsf(p.x)<1.53f && p.y>-.04f && p.y<4.04f)return true;
        }
        if(!scene)return false;
        // The crook follows the same upright plane as the rendered hook.
        XYZ up=(XYZ{0,1,0}-axis*axis.y).unit();
        XYZ crown=front+up*.072f, point=front-axis*.074f;
        return scene->hit(front+axis*.17f,end,.031f)
            || scene->hit(front+axis*.19f,crown,.021f)
            || scene->hit(crown,point,.023f)
            || scene->hit(point,front-up*.093f,.021f);
    }
    static float floorAt(Point p){return -.235f*std::max(0.f,hypotf(p.x,p.z)-22);}
    // Stick translation is a rigid sweep. Never leave the virtual grip behind.
    // Only the gap in the handrail connects the landing and the spiral.
    // Calculate the proposed height before committing a step or moving a held item.
    bool stairStep(Point from,Point to,float& angle)const{
        if(cellar)return inCellar(to);
        Point r=localStair(to);
        float radius=hypotf(r.x,r.z);
        bool inside=radius<1.35f;
        if(!inside && !onStairs())return walkable(to);
        if(!onStairs() && !atLanding(from))return false;
        if(radius<.45f || (from.x<0)!=(to.x<0))return false;
        float a=atan2f(r.z,-r.x);
        float previous=onStairs()?stairAngle:(secondFloor?2:bedroom?1:0)*turn;
        angle=previous+remainderf(a-previous,turn);
        if(angle< -mouth || angle>2*turn+mouth)return false;
        if(radius>1.01f || !onStairs()){
            if(fabsf(a)>mouth || fabsf(r.z)>.34f)return false;
        }
        if(!inside){
            if(!atLanding(to))return false;
            angle=-1;
        }
        return true;
    }
    bool travel(Point from,Point to){
        float angle=-1;
        if(!stairStep(from,to,angle))return false;
        if(carrying()){
            float rise=angle>=-mouth?stairHeight(angle)-elevation():0.f;
            XYZ d{to.x-from.x,floorAt(to)-floorAt(from)+rise,to.z-from.z};
            int count=std::max(1,int(ceilf(d.length()/.014f)));
            for(int j=1;j<=count;++j){
                XYZ delta=d*(float(j)/count);
                if(occupied(tip+delta,handle+delta))return false;
            }
            tip=tip+d;
            handle=handle+d;
        }
        galleryWing(to);
        stairAngle=angle;
        if(onStairs()){
            int floor=int(stairAngle/turn+.5f);
            bedroom=floor>0;
            secondFloor=floor==2;
            reading=bedroom && to.x<0;
        }
        return true;
    }
    // Slide around the stair core instead of losing both stick axes on a diagonal.
    Point moveStick(Point p,Point delta){
        if(travel(p,p+delta))return p+delta;
        if(onStairs() || atLanding(p)){
            float sign=p.x<0?-1.f:1.f;
            Point r=p-Point{sign*8,sign*8};
            float length=hypotf(r.x,r.z);
            if(length<2.26f){
                Point tangent{-r.z/length,r.x/length};
                float dot=tangent.x*delta.x+tangent.z*delta.z;
                if(fabsf(dot)>.0001f){
                    Point slide{tangent.x*dot,tangent.z*dot};
                    Point next=r+slide;
                    float ratio=length/hypotf(next.x,next.z);
                    Point dest=p+Point{next.x*ratio-r.x,next.z*ratio-r.z};
                    if(travel(p,dest))return dest;
                }
            }
        }
        for(Point step:{Point{delta.x,0},Point{0,delta.z}})
            if((step.x || step.z) && travel(p,p+step))return p+step;
        return p;
    }
    void guide(const Input& h,bool orchard=false){
        XYZ wanted={h.x,h.y,h.z};
        // Let the shaft slide through the grip against the raised deck.
        // Only depth is constrained. Lateral and vertical aim stay with the hand.
        float length=reach;
        if(!orchard && fabsf(h.x)<2.7f && h.z>16.f && h.z<20.f && h.dz<-.72f){
            float along=(13.02f-h.z)/h.dz;
            if(fabsf(h.x+along*h.dx)<1.85f)
                length=std::clamp(along,3.2f,reach);
        }
        XYZ direction=XYZ{h.dx,h.dy,h.dz}.unit();
        if(direction.length()<.9f)direction={0,0,-1};
        XYZ goal=wanted+direction*length;
        blocked=false;
        if(!guided){
            // Pickup, inventory recall or teleport has no continuous incoming path.
            if(occupied(goal,wanted)){
                blocked=true;
                // Prefer a small lift over the terrain or a clear lateral carry.
                for(XYZ trial:{XYZ{direction.x,.05f,direction.z},XYZ{direction.x,.22f,direction.z},XYZ{direction.x,.65f,direction.z},
                               XYZ{-1,.24f,0},XYZ{1,.24f,0},XYZ{0,.25f,-1},XYZ{0,.25f,1},XYZ{0,1,0}}){
                    goal=wanted+trial.unit()*length;
                    if(!occupied(goal,wanted))break;
                }
                if(occupied(goal,wanted)){if(orchard || picking())return;stored=true;inventoryHand=-1;return;}
            }
            guided=true;
            tip=goal;
            handle=wanted;
            return;
        }
        XYZ start=handle,old=tip-start,axis=old.unit();
        float angle=acosf(std::clamp(axis.dot(direction),-1.f,1.f));
        XYZ tangent=direction-axis*axis.dot(direction);
        if(tangent.length()<.0001f)
            tangent=fabsf(axis.y)<.9f?XYZ{0,1,0}-axis*axis.y:XYZ{1,0,0}-axis*axis.x;
        tangent=tangent.unit();
        // Sample both ends along the rotation arc, including fast snap turns.
        float travel=(wanted-start).length()+fabsf(length-old.length())+angle*staffLength;
        int n=std::clamp(int(ceilf(travel/.035f)),1,640);
        for(int j=1;j<=n;j++){
            float u=float(j)/n;
            XYZ g=start+(wanted-start)*u;
            XYZ dir=axis*cosf(angle*u)+tangent*sinf(angle*u);
            XYZ p=j==n?goal:g+dir*(old.length()+(length-old.length())*u);
            // The arc between two legal poses may bow through the raised
            // bridge. Keep the crook on its surface throughout the sweep.
            if(!orchard && dir.z<-.72f && g.z>16 && p.z<13.02f){
                float contact=(13.02f-g.z)/dir.z;
                XYZ face=g+dir*contact;
                if(contact>=3.2f && fabsf(face.x)<1.85f)p=face;
            }
            if(occupied(p,g)){
                blocked=true;
                // Refine to millimetres rather than stopping a whole sweep step early.
                for(int k=0;k<5;k++){
                    XYZ mid=(tip+p)*.5f,hand=(handle+g)*.5f;
                    if(occupied(mid,hand)){p=mid;g=hand;}
                    else {tip=mid;handle=hand;}
                }
                break;
            }
            handle=g;
            tip=p;
        }
    }
    void take(int hand,const Input& h){
        side=hand;
        stored=guided=false;
        inventoryHand=-1;
        elapsed=0;
        hint=None;
        guide(h);
    }
    void update(Point player,const Input (&hands)[2],float dt){
        if(phase==Open && (active==Emma || (fabsf(player.x)<1.17f && player.z<12.f)))gate=true;
        if(!owns(bag.item))bag.item=Bag::Empty;
        if(!bag.open() && roleNotice<=0)story.tick(dt);
        bag.keyPress=bag.justSelected=false;
        if(bag.blockUse && !held[0] && !held[1])bag.blockUse=false;
        if(phase==Search)story.lead=std::min(5.f,story.lead+dt);
        advance(dt,player);
        elapsed+=dt;
        hint=None;
        int pressed=-1;
        for(int i=0;i<2;i++){
            auto& h=hands[i];
            bool pole=bag.open() || (toolInput() && (picking() || entry.fruit==Entry::Branch ||
                nearPole(player,1.66f) || nearPole({h.x,h.z},1.06f)));
            bool fallen=(phase==Search || phase==Carry || phase==Open) &&
                (entry.fruit==Entry::Tree || picking()) && fallenApple(player,h)>=0;
            pole=pole || fallen;
            bool each=fallen || (pole && (picking() || entry.fruit==Entry::Branch));
            bool freshButton=(h.grip>.48f && !gripDown[i]) || (h.trigger>.48f && !triggerDown[i]);
            if(!bag.open() && bag.item==Bag::IronKey && h.tracked && freshButton)bag.keyPress=true;
            gripDown[i]=h.tracked && h.grip>(gripDown[i]?.28f:.48f);
            triggerDown[i]=h.tracked && h.trigger>(triggerDown[i]?.28f:.48f);
            float pressure=pole?std::max(h.grip,h.trigger):h.grip;
            if(!h.tracked || pressure<.28f)held[i]=false;
            else if(pressure>(pole?.48f:.66f) && (!held[i] || (each && freshButton))){
                pressed=i;
                held[i]=true;
            }
        }
        bool browsing=bag.open();
        if(browsing && pressed>=0){
            bool pole=bag.cursor==Bag::Pole;
            selectItem(pressed);
            if(!pole)pressed=-1;
            else browsing=false;
        }
        bag.pose=hands[bag.open()?bag.present:bag.hand];
        if(browsing || bag.item!=Bag::Empty || (bag.blockUse && pressed<0)){
            pressed=-1;
            if(phase==Search || (phase==Carry && stored)){
                entryStep(player,hands,-1,dt);
                return;
            }
        }
        int previousFruit=entry.fruit;
        entryStep(player,hands,pressed,dt);
        if(previousFruit==Entry::Tree && entry.fruit==Entry::Picked)return;
        if(entry.stone!=-1)pressed=-1;
        bool nearBridge=fabsf(player.x)<2.6f && player.z<21 && player.z>16.6f;
        bool atBank=nearBridge && fabsf(player.x)<1.45f && player.z>=17.1f && player.z<=19.65f;
        switch(phase){
        case Search:{
            if(entry.fruit==Entry::Picked && pressed<0)break;
            int grab=grabPole(player,hands,pressed);
            if(grab>=0){
                guided=false;
                guide(hands[grab],true);
                if(guided){
                    phase=Carry;side=grab;stored=false;inventoryHand=-1;elapsed=0;
                    entry.say(145,2);
                }else if(pressed>=0)entry.say(108,2);
            }
            break;
        }
        case Carry:
            if(stored){
                if(inventoryHand>=0)hint=Take;
                else if(elapsed<2.2f || nearBridge)hint=Stowed;
                if(pressed>=0)take(pressed,hands[pressed]);
                break;
            }
            if(pressed>=0 && Entry::distance(player,{22,21})<7.7f)entry.say(145,2);
            if(pressed==1-side){
                take(pressed,hands[pressed]);
                break;
            }
            if(hands[side].tracked){
                guide(hands[side]);
                if(blocked && guided){
                    // Slide the grip around a stopped tip for small real hand movements.
                    XYZ delta=XYZ{hands[side].x,hands[side].y,hands[side].z}-handle;
                    int count=std::max(1,int(ceilf(delta.length()/.012f)));
                    XYZ step=delta*(1.f/count);
                    for(int i=0;i<count;i++){
                        XYZ next=handle+step;
                        float length=(next-tip).length();
                        if(length>reach || length<3.15f || occupied(tip,next))break;
                        handle=next;
                    }
                    if((XYZ{hands[side].x,hands[side].y,hands[side].z}-handle).length()>.25f){
                        inventory(side);
                        hint=Stowed;
                        break;
                    }
                }
                // A contact may stop motion but does not disqualify an aligned hook.
                if(atBank && guided && held[side] && catches()){
                    phase=Hooked;
                    elapsed=0;
                    pulling=false;
                }
            }
            break;
        case Hooked:
            if(inPullArea(player))awaitBank=false;
            if(awaitBank)break;
            if(!inPullArea(player)){
                if(entry.blockedPull && !entry.brake){
                    phase=Carry;progress=0;pulling=guided=false;stored=true;inventoryHand=-1;
                    break;
                }
                phase=Carry;
                for(auto& m:people)m.waypoint=std::min(m.waypoint,2);
                pulling=false;
                tip=anchor();
                handle=rear();
                progress=0;
                if(hands[side].tracked)guide(hands[side]);
                break;
            }
            if(entry.blockedPull && !entry.brake && (!held[side] || entry.jerk<=.12f))story.inspect=true;
            if((!ready() && !(story.inspect && !entry.brake)) || !held[side]){
                pulling=false;
                break;
            }
            if(!pulling){
                pullStart=hands[side].z;
                baseProgress=progress;
                pulling=true;
            }
            if(!entry.brake){
                if(hands[side].z-pullStart>.08f && entry.jerk<=0){
                    entry.blockedPull=true;entry.jerk=.83f;entry.play(Entry::Tension,{layout::brakeX,layout::brakeZ});
                    story.cue(Story::PullAgain);pullStart=hands[side].z;
                }
                break;
            }
            progress=std::clamp(baseProgress+(hands[side].z-pullStart)/stroke,baseProgress,1.f);
            if(progress>=.999f){
                progress=1;
                entry.play(Entry::Winch,{0,12.6f});
                phase=Lowering;
                elapsed=0;
            }
            break;
        case Lowering:
            if(elapsed>=descent){
                entry.play(Entry::Slam,{0,16.6f});
                phase=Open;
                reversed=false;
                gate=active==Emma;
                elapsed=0;

            }
            break;
        case Open:
            if(!released && active==Emma && lift>=1 && player.z<=9.32f && fabsf(player.x)<1.2f && !obstructed(false))
                {released=true;entry.play(Entry::Chain,{0,10});}
            if(released){
                if(entry.fruit==Entry::Picked && entry.owner==Emma && active==Emma){
                    entry.fruit=Entry::Passed;entry.say(9);
                }
                if(lift>0 && lift<=dt*1.9f){
                    entry.play(Entry::Slam,{0,10});story.gateDown=true;
                }
                lift=std::max(0.f,lift-dt*1.9f);
                if(entry.secured && !entry.joined && player.z<5.49f && fabsf(player.x)<5.48f &&
                   people[0].p.z<5.49f && people[1].p.z<5.49f){
                    entry.joined=true;story.cue(Story::Dented);
                }
                for(int i=0;i<2;++i){
                    float next=std::clamp(drawer[i]+((drawerMask>>i)&1?2.f:-2.f)*dt,0.f,1.f);
                    auto table=layout::furniture[8];
                    auto clear=[&](Point p){
                        return fabsf(p.z-table.z-(i?-.48f:.48f))>=.61f ||
                               p.x<=table.x || p.x>=table.x+table.w+.13f+.39f*next;
                    };
                    if(next<=drawer[i] || (clear(player)&&clear(people[0].p)&&clear(people[1].p)))drawer[i]=next;
                }
                for(auto& a:door)if(a>0)a=std::min(1.f,a+dt*1.6f);
                break;
            }
            if(!gate && player.z<13)hint=Switch;
            if(gate){
                // Only Finn and Oskar can lift. A controlled lifter must stay at his grip.
                bool both=ready();
                int single=0;
                for(int i=0;i<2;i++)if(atGate(i) && people[i].hold>.99f)single+=role(i)==Finn?-1:1;
                if(active!=Emma){
                    float x=active==Finn?-.805f:.805f;
                    bool gripping=false;
                    for(auto& h:hands)
                        if(h.tracked && h.grip>.66f && fabsf(h.x-x)<.4f &&
                           fabsf(h.y-(.659f+gateHeight()))<.28f && fabsf(h.z-10.095f)<.28f)
                            gripping=true;
                    if(gripping)single+=active==Finn?-1:1;
                    both=gripping && people[slotFor(active==Finn?Oskar:Finn)].hold>.99f &&
                         hypotf(player.x-x,player.z-10.55f)<.35f;
                }
                if(active==Emma && people[slotFor(Finn)].hold>.99f && lift==0 && entry.solo<.53f){
                    entry.solo+=dt;both=false;single=-1;
                }
                if(!both && single && lift==0 && !entry.skew){entry.play(Entry::Rattle,{0,10});}
                entry.skew+=std::clamp((both || lift>0?0.f:float(single))-entry.skew,-dt*4,dt*4);
                if(both && lift<1){
                    lift=std::min(1.f,lift+dt/2.35f);
                    if(entry.chain<=0){entry.chain=.26f;entry.play(Entry::Chain,{0,10});}
                }
                if(active==Emma && lift>=1 && !courtyard && !duck && player.z>10.52f && player.z<13)hint=Crawl;
            }
            break;
        }
        if(roleNotice>0){
            hint=Hint(PlayingFinn+active);
            roleNotice-=dt;
        }
    }
};
