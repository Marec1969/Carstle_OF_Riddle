#include <cassert>
#include <cstdio>
#include <fstream>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "bridge.h"
#include "motion.h"
int main(int argc,char** argv){
    using B=BridgePuzzle;
    Solids<B::XYZ> scene;
    std::ifstream world(argc>1?argv[1]:"assets/world.bin",std::ios::binary);
    if(world){
        int counts[29],cells=0,total=0;
        auto word=[&](){int x=0;world.read((char*)&x,4);return x;};
        for(int& count:counts){count=word();cells+=word();total+=count;}
        assert(word()==0x39524f43);
        world.seekg(cells*20,std::ios::cur);
        std::vector<char> vertices(word()),indices(total*4);
        world.read(vertices.data(),vertices.size());
        world.read(indices.data(),indices.size());
        assert(world);
        scene.load(vertices.data(),vertices.size(),indices.data(),counts);
        printf("Loaded %zu surfaces.\n",scene.faces.size());
        // Apple tree at (22,21), the path, a stone of the north bank, and free air.
        assert(scene.hit({20,-1,21},{24,-1,21},.03f));
        assert(scene.hit({0,1,19},{0,-1,19},.03f));
        assert(scene.hit({1.86f,.5f,16.56f},{1.86f,-.5f,16.56f},.03f));
        assert(!scene.hit({0,1,19},{0,1,14},.03f));
        // Reacquire the settled shaft on the bridge, at the grip and in between.
        for(int actor:{B::Finn,B::Oskar})for(int side:{0,1})
        for(float z:{16.45f,18.9f,22.58f})for(bool released:{false,true}){
            B t;t.phase=B::Open;t.scene=&scene;t.active=actor;t.released=released;
            t.elapsed=7;t.handle.x=.28f;t.progress=1;t.entry.brake=true;
            B::Input h[2]={};
            h[side]={true,1,z,.28f,.42f,0,-.87f,-.49f};
            Point p={.52f,z};
            t.update(p,h,.014f);
            assert(t.carrying() && t.side==side && t.entry.owner==actor && !t.occupied(t.tip,t.handle));
            h[side].grip=0;t.update(p,h,.014f);
            h[1-side]={true,1,z,.65f,1.26f,1,.26f,0};
            t.update(p,h,.014f);
            assert(t.carrying() && t.side==1-side);
            t.inventory(side);assert(t.stored);
            h[1-side].grip=0;t.update(p,h,.014f);
            h[side].grip=1;t.update(p,h,.014f);
            assert(t.carrying() && t.side==side);
            p={20,25.9f};t.guided=false;
            h[side]={true,0,25.7f,20,B::floorAt(p)+1.2f,.5f,.5f,-.7071f};
            t.update(p,h,.014f);h[side].grip=1;t.update(p,h,.014f);
            assert(t.entry.fruit==B::Entry::Branch);
            h[side].grip=0;for(int i=0;i<60;i++)t.update(p,h,.014f);
            h[side].grip=1;t.update(p,h,.014f);
            assert(t.entry.fruit==B::Entry::Picked && t.entry.owner==actor);
        }
        puts("24 orchard pickups with scene collisions: both men, both hands, full shaft, hand swap and fruit.");
        B b;
        b.phase=B::Carry;
        b.scene=&scene;
        b.guide({true,0,23,20,-.4f,0,0,-1});
        assert(b.carrying() && !b.blocked);
        Point player{19.8f,23.3f};
        for(int k=0;k<120;k++){
            Point p=player+Point{.02f,0};
            if(!b.travel(player,p))break;
            player=p;
        }
        assert(player.x>20.9f && player.x<21.8f);
        auto stuck=b.handle;
        for(int k=0;k<100;k++)assert(!b.travel(player,player+Point{.02f,0}));
        assert((b.handle-stuck).length()<.0001f);
        assert(b.travel(player,player-Point{.03f,0}));
        for(int role=0;role<3;++role)for(int side=0;side<2;++side){
            for(float along:{0.f,B::staffLength/2,B::staffLength-.1f}){
                B test;
                test.scene=&scene;
                test.active=role;
                Point grip=B::pickerTip+Point{0,along}.rotate(B::pickerAngle);
                Point pos=grip+Point{-.85f,.42f};
                assert(test.walkable(pos));
                B::Input hands[2]={};
                for(int n=-10;n<=10;++n){
                    float heading=1.13f+n*.015f;
                    Point offset=Point{side?.19f:-.19f,-.41f}.rotate(-heading);
                    hands[side]={true,1,pos.z+offset.z,pos.x+offset.x,B::floorAt(pos)+1.08f,
                                 sinf(heading),.02f,-cosf(heading)};
                    test.update(pos,hands,1.f/72);
                    if(!test.carrying() || test.blocked)
                        fprintf(stderr,"blocked role %d side %d along %.2f heading %.2f\n",role,side,along,heading);
                    assert(test.carrying() && !test.blocked);
                    assert(fabsf((test.tip-test.handle).length()-B::reach)<.001f);
                }
                test.cycle(pos);
                assert(test.stored && !test.guided);
            }
        }
        // The finger trigger may already be held when a low hand reaches the pole.
        for(int actor:{B::Finn,B::Oskar})for(int side:{0,1})
        for(int mode=0;mode<3;++mode)for(bool trigger:{false,true}){
            B t;t.active=actor;t.scene=&scene;t.elapsed=8;
            Point p=B::pickerTip+Point{-.85f,.42f};
            if(mode){
                t.phase=B::Open;t.released=true;t.progress=1;t.entry.brake=true;
                if(mode==1)p={.22f,19};
                else {t.entry.fruit=B::Entry::Passed;t.entry.owner=B::Emma;}
            }
            B::Input h[2]={};
            auto& hand=h[side];
            hand={true,trigger?0.f:.56f,p.z-.17f,p.x+.45f,B::floorAt(p)+.16f,.12f,-.96f,-.25f,trigger?.64f:0.f};
            t.held[side]=true;
            t.update(p,h,.014f);
            assert(t.carrying() && t.side==side);
            assert(!t.occupied(t.tip,t.handle));
            assert((t.tip-t.handle).length()<=B::reach+.001f);
            if(mode==2)assert(t.entry.fruit==B::Entry::Passed && t.entry.owner==B::Emma);
        }
        puts("24 held squeeze/trigger pickups at low height: tree, bridge and after transfer passed.");
        puts("Free pickup and sweep from both ends and middle passed.");
        puts("Tree, stones, ground, blocked locomotion and retreat passed.");
    }
    for(int phase=B::Search;phase<=B::Open;++phase){
        B b;
        b.phase=B::Phase(phase);
        b.progress=.47f;b.elapsed=.75f;
        Point camera{0,18.55f};
        B::Input hands[2]={};
        for(int role:{B::Finn,B::Emma,B::Oskar}){
            Point target=b.people[b.slotFor(role)].p;
            b.cycle(camera);
            assert(b.active==role && camera.x==target.x && camera.z==target.z);
            assert(b.slotFor(role)==-1 && b.role(0)!=b.role(1));
            for(int i=0;i<2;++i)assert(b.slotFor(b.role(i))==i);
            b.update(camera,hands,1.f/72);
            assert(b.phase==phase && b.progress==.47f);
            if(phase==B::Carry)assert(b.stored);
            if(phase==B::Lowering)assert(b.elapsed>.75f);
        }
    }
    puts("Three-way switching passed in all five phases.");
    for(int count=1;count<=3;++count){
        B b;
        Point bank{0,18.55f};
        B::Input hands[2]={};
        b.entry.brake=b.entry.blockedPull=true;b.phase=B::Hooked;b.progress=.38f;
        for(int i=0;i<600;++i)b.update(bank,hands,1.f/72);
        assert(b.ready());
        for(int turn=0;turn<count;++turn){
            b.cycle(bank);
            for(int i=0;i<400;++i)b.update(bank,hands,1.f/72);
            assert(b.ready() && b.phase==B::Hooked && b.progress==.38f);
            assert(b.walkable(bank));
        }
        hands[1]={true,1,bank.z};
        b.update(bank,hands,1.f/72);
        hands[1].z+=.31f;
        b.update(bank,hands,1.f/72);
        assert(b.phase==B::Lowering);
        for(int i=0;i<300;++i)b.update(bank,hands,1.f/72);
        assert(b.phase==B::Open);
    }
    puts("All three characters resumed partial pulls and opened the bridge.");
    // Approach with a lowered controller, stow once, recover directly in either
    // hand, change hands without the inventory, then lift toward the iron eye.
    int trials=0;
    for(int role=0;role<3;++role)for(float z:{17.28f,17.44f,17.60f,17.72f})
    for(int side=0;side<2;side++)for(float x:{-.54f,.54f})for(float y:{1.8f,2.2f}){
        B b;
        b.phase=B::Carry;
        b.scene=&scene;
        b.active=role;
        Point bank{0,z};
        B::Input h[2]={{true,0,z-.42f,-.2f,1.17f,0,-.6f,-.8f},
                       {true,0,z-.42f,.2f,1.17f,0,-.6f,-.8f}};
        auto advance=[&](){b.update(bank,h,1.f/72);};
        b.inventory(side);
        for(int k=0;k<600;k++)advance();
        h[1-side].grip=1;
        advance();
        assert(b.carrying() && b.side==1-side);
        h[1-side].grip=0;
        advance();
        h[side].grip=1;
        advance();
        assert(b.carrying() && b.side==side);
        auto& control=h[side];
        // Pass the lower eye with the grip released to select the upper one.
        if(y>2)control.grip=0;
        for(int k=0;k<=55 && b.phase==B::Carry;k++){
            if(k==55)control.grip=1;
            float u=k/55.f;
            B::XYZ d=B::XYZ{x-control.x,(y-control.y)*u-3*(1-u),13.02f-control.z}.unit();
            control.dx=d.x;control.dy=d.y;control.dz=d.z;
            advance();
        }
        if(b.phase!=B::Hooked || b.lugX!=x || b.lugHeight!=y)
            fprintf(stderr,"bank %.2f target %.2f %.2f actual %.2f %.2f phase %d tip %.2f %.2f %.2f blocked %d\n",z,x,y,b.lugX,b.lugHeight,int(b.phase),b.tip.x,b.tip.y,b.tip.z,b.blocked);
        assert(b.phase==B::Hooked && b.lugX==x && b.lugHeight==y);
        assert((b.anchor()-b.handle).length()<=B::reach+.001f);
        for(int k=0;k<360 && !b.ready();k++)advance();
        assert(b.ready());
        ++trials;
    }
    printf("%d inventory, handoff and low-to-high hooking trials passed.\n",trials);
    // A fast sweep must stop on the near side even if both endpoints are clear.
    for(int i=0;i<2;i++){
        B b;
        b.phase=B::Carry;
        b.people[i].p={0,18};
        b.people[1-i].p={6,18};
        B::Input h{true,0,21,0,1.12f,-.6f,0,-.8f};
        b.guide(h);
        assert(b.guided && !b.blocked);
        h.dx=.6f;
        b.guide(h);
        assert(b.blocked && b.tip.x<0 && !b.occupied(b.tip,b.handle));
        h.dx=-.8f;h.dz=-.6f;
        b.guide(h);
        assert(!b.blocked);
        // Hook, rear overhang, hood, legs and clean overhead clearance.
        assert(!b.occupied({0,1,18.42f},{0,1,21}));
        assert(b.occupied({0,1,18.24f},{0,1,21}));
        assert(b.occupied({0,1,12.5f},{0,1,16.9f}));
        assert(b.occupied({0,1.56f,16},{0,1.56f,21}));
        assert(b.occupied({0,.12f,16},{0,.12f,21}));
        assert(!b.occupied({0,2.1f,16},{0,2.1f,21}));
        b.guided=false;
        h={true,0,21,-1.f,1,0,0,-1};
        b.guide(h);
        h.x=1;
        b.guide(h);
        assert(b.blocked && b.handle.x<0 && !b.occupied(b.tip,b.handle));
        h.x=-.8f;
        b.guide(h);
        assert(!b.blocked && fabsf(b.handle.x-h.x)<.001f);
        h.x=1;
        b.guide(h);
        b.people[i].p={0,17.36f};
        b.people[i].waypoint=2;
        b.people[i].yaw=i?1.57f:-1.57f;
        for(int j=0;j<90;j++){
            b.advance(1.f/72,{0,20});
            assert(!b.occupied(b.tip,b.handle));
        }
    }
    for(int i=0;i<2;++i)for(float x:{-.54f,.54f})for(float y:{1.8f,2.2f}){
        B b;
        B::Input hands[2]={{true,0,18},{true,0,18}};
        auto& pickup=hands[i];
        auto& control=hands[1-i];
        auto step=[&](Point p){b.update(p,hands,1.f/72);};
        Point bank{0,17.74f},item=B::pickerTip;

        assert(b.walkable(item) && b.walkable(bank));
        assert(!b.walkable({0,14}));
        Point target;
        assert(!b.target(bank,0,target));
        assert(b.target({.46f,26},0,target) && target.z>=17);
        b.inventory(i);
        assert(!b.stored);
        pickup.grip=1;
        step(bank);
        assert(b.phase==B::Search && b.hint==B::None);
        pickup.grip=0;
        step(item);
        assert(b.hint==B::None);
        pickup.grip=1;
        step(item);
        assert(b.phase==B::Carry);
        b.inventory(i);
        assert(b.stored && b.inventoryHand==-1);
        pickup.grip=0;
        step(bank);
        b.inventory(i);
        assert(b.inventoryHand==i);
        hands[1-i].grip=1;
        step(bank);
        assert(!b.stored && b.side==1-i);
        hands[1-i].grip=0;
        step(bank);
        assert(b.phase==B::Carry);
        control.grip=0;
        step({0,17.4f});
        assert(b.hint==B::None && b.phase==B::Carry);
        b.scene=&scene;
        control={true,1,18.3f,0,1.3f,0,0,-1};
        step(bank);
        assert(b.phase==B::Carry);
        float dx=x-(i?-.2f:.2f),dy=y-1.3f;
        float dz=-sqrtf(B::reach*B::reach-dx*dx-dy*dy);
        control={true,0,13.02f-dz,i?-.2f:.2f,1.3f,dx/B::reach,dy/B::reach,dz/B::reach};
        step(bank);
        control.z+=.8f;
        control.grip=1;
        step(bank);
        assert(b.phase==B::Carry);
        control.z-=.8f;
        control.tracked=false;
        step(bank);
        assert(b.phase==B::Carry);
        control.tracked=true;
        control.x+=.34f;
        step(bank);
        assert(b.phase==B::Carry);
        control.x-=.34f; // align while already squeezing
        control.z-=.36f;
        step(bank);
        assert(b.phase==B::Hooked && fabsf(b.tip.z-13.02f)<.001f);
        step({0,21});
        control.z+=.36f;
        control.grip=0;
        step(bank);
        control.grip=1;
        step(bank);
        assert(b.phase==B::Hooked);
        step({0,21});
        assert(b.phase==B::Carry);
        control.grip=0;
        step(bank);
        control.grip=1;
        step(bank);
        assert(!b.target(bank,0,target));
        for(int t=0;t<720 && !b.ready();++t){
            auto last=b.companion(i);
            step(bank);
            auto delta=b.companion(i)-last;
            assert(hypotf(delta.x,delta.z)<.027f);
            motion::Pose pose;
            pose.solve(b,i,{0,1.6f,18.55f},t/72.f,0);
            for(auto& joint:pose.bone)
                for(float value:joint)assert(std::isfinite(value));
        }
        assert(b.ready());
        step(bank);
        assert(b.lugX==x && b.lugHeight==y);
        control.z+=.20f;
        step(bank);
        assert(b.entry.blockedPull && b.progress==0 && b.lowering()==0);
        b.pullStart-=.2f;
        b.entry.brake=true; // Trajectory and retry covered by the full input test.
        step(bank);
        assert(b.progress>.4 && b.progress<.43 && b.phase==B::Hooked);
        control.grip=0;
        step(bank);
        assert(b.progress>.4);
        control.z-=.2f;
        control.grip=1;
        step(bank);
        control.z+=.28f;
        step(bank);
        assert(b.phase==B::Lowering);
        for(int j=0;j<int(B::descent*72)-1;j++){
            if(j<175){
                assert(b.ready() && b.assisting());
                for(int actor=0;actor<2;actor++){
                    auto station=b.onShaft(b.people[actor].p.z);
                    assert(fabsf(station.x-b.people[actor].p.x)>.43f);
                    motion::Pose pose;
                    pose.solve(b,actor,{0,1.6f,18.55f},j/72.f,0);
                    for(int wrist:{4,10}){
                        auto joint=pose.bone[wrist];
                        auto rod=b.onShaft(joint[14]);
                        assert(hypotf(joint[12]-rod.x,joint[13]-rod.y)<.08f);
                    }
                }
                auto front=b.poleFront();
                float angle=(1-b.lowering())*1.57079633f;
                assert(fabsf(front.y-(y*sinf(angle)-.42f*cosf(angle)))<.0001f);
                if(j==174)assert(b.lowering()>.68f);
            }
            assert(!b.walkable({0,14}));
            step(bank);
        }
        step(bank);
        step(bank);
        assert(b.phase==B::Open);
        assert(b.target(bank,0,target) && target.z>10.9f && target.z<12.f);
        assert(fabsf(b.companion(i).x)>1.9f);
        for(int j=1100;j<2200;j++)assert(b.walkable({0,j*.01f}));
        assert(!b.walkable({1.6f,14}) && !b.walkable({0,10.4f}) && !b.walkable({0,0}));
        Point player=i?bank:Point{0,11.65f};
        auto start=b.people[1].p;
        b.cycle(player);b.cycle(player);
        assert(b.active==B::Emma && player.x==start.x && player.z==start.z);

        assert(!b.walkable({0,9.93f}));
        for(int t=0;t<1000 && b.lift<1;t++){
            step(player);
            if(!b.ready())assert(b.lift==0);
            for(int id=0;id<2;id++){
                motion::Pose pose;
                pose.solve(b,id,{0,1.47f,12},t/72.f,0);
                for(auto& joint:pose.bone)
                    for(float v:joint)assert(std::isfinite(v));
            }
        }
        assert(b.lift==1 && !b.walkable({0,9.93f}));
        b.duck=true;
        for(int t=0;t<60;t++)b.posture(1.f/72,{0,11});
        assert(b.walkable({0,9.93f}) && !b.walkable({.61f,9.93f}));
        b.duck=false;
        b.posture(.5f,{0,9.93f});
        assert(b.crouch==1);
        Point under{0,9.93f};
        for(int role:{B::Oskar,B::Finn,B::Emma}){
            b.cycle(under);
            b.posture(.2f,under);
            assert(b.active==role && b.crouch==1);
            if(role!=B::Emma){
                assert(!b.walkable({0,9.93f}) && b.cameraCrouch()==0);
                assert(b.walkable(under));
            }
        }
        assert(under.z==9.93f && b.cameraCrouch()==1);
        for(int j=1800;j>=110;j--)assert(b.walkable({0,j*.01f}));
        assert(!b.walkable({0,0}) && !b.walkable({1.15f,.2f}));
        for(int j=0;j<360;++j)assert(b.walkable({1.6f*cosf(.01745f*j),1.6f*sinf(.01745f*j)}));
        b.posture(1,{0,5});
        assert(b.courtyard && b.crouch==0 && !b.walkable({5.6f,0}) && !b.walkable({2,6}));
        // The real lift positions overlap the wider safety margin used by the winch.
        for(int j=0;j<180;++j)step({0,9.12f});
        assert(b.released && b.gateHeight()==0);
        for(auto& helper:b.people)assert(helper.p.z>11.76f);
        b.people[0].p={.805f,10.55f};
        assert(b.obstructed(false));
        puts("Picker, bridge, Emma, shared lift, automatic drop and retreat passed.");
    }
}
