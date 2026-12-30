#include <cstdio>
#include <cassert>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/rooms.h"
using namespace checkpoint;
int main(){
    setvbuf(stdout,nullptr,_IONBF,0);
    State s=preset(CopperBell);
    auto& p=s.camera;auto& g=s.game;auto& d=g.dive;
    int lever=0,event=0;Game::Input hands[2]={};
    bool shown[Game::Story::pageCount]{};
    auto frame=[&](bool use){
        g.patrolTick(p,.02f,lever);g.update(p,hands,.02f);
        int hit=updateRooms(g,p,s.heading,.02f,use,0,lever,event);
        if(g.visibleCaption()>=Game::Story::first)shown[g.visibleCaption()]=true;
        return hit;
    };
    auto wait=[&](int n){for(int i=0;i<n;++i)frame(false);};
    auto at=[&](float x,float z,float tx,float tz){
        p={x,z};s.heading=atan2f(x-tx,z-tz);
        if(!g.walkable(p))printf("Blocked %.2f %.2f\n",x,z);
        assert(g.walkable(p));
    };
    auto use=[&](int id){int got=frame(true);
        if(got!=id)printf("Want %d got %d at %.2f %.2f\n",id,got,p.x,p.z);
        assert(got==id);
    };
    auto save=[&](){State l;assert(write("dive.tmp",s)&&read("dive.tmp",l));s=l;std::remove("dive.tmp");};
    for(int i=CopperBell;i<=Resurface;++i){s=preset(i);printf("Slot %d\n",i);save();}
    s=preset(CopperBell);g.watch.wait=90;
    assert(g.walkable(p));use(111);use(111);
    at(7.51f,4.28f,6.83f,5.21f);use(112);
    g.bedroom=g.secondFloor=false;
    auto water=[&](){
        at(1.95f,.25f,1.22f,.21f);use(117);wait(90);use(117);wait(130);assert(d.full && !d.rope);
    };
    at(0,1.38f,0,0);use(118);assert(!d.trial);
    water();
    at(8.08f,1.27f,9.08f,1.25f);for(int i=0;i<4;i++)use(113);
    at(0,1.38f,0,0);use(118);assert(d.trial);wait(155);
    assert(g.walkable({8.05f,4.99f}));
    Point weight{layout::weightX,layout::weightZ};
    assert(!g.walkable(weight));
    at(6.10f,1.08f,weight.x,weight.z);use(114);
    assert(d.weight && g.walkable(weight));
    at(8.11f,-.89f,9.12f,-.84f);use(115);
    at(7.04f,-2.04f,7.616f,-2.8f);use(116);wait(325);
    at(0,1.38f,0,0);use(118);assert(d.rig==1);save();
    State base=s;
    for(int who=0;who<3;++who){
        s=base;g.active=who;
        use(118);use(118);wait(110);
        for(int i=Game::Story::Horse;i<=Game::Story::Signal;i++)assert(g.story.heard[i]);
        assert(d.depth>1 && d.diver==who);
        g.cycle(p);wait(8);assert(g.active==d.pump() && p.x>8 && !g.elevation());
        g.cycle(p);wait(8);assert(fabsf(p.z-d.pony().z+.36f)<.01f);
        save();g.cycle(p);wait(250);assert(g.elevation()<-4.59f);
        use(110);assert(d.search==1);use(110);assert(d.search==1);wait(65);
        use(110);use(110);assert(!g.dungeonKey);save();use(110);assert(g.dungeonKey && !g.hatchKey && !g.knowsCode);
        use(110);wait(90);assert(!d.rising);use(110);wait(9);use(110);assert(d.rising);save();
        wait(370);assert(!d.riding() && g.walkable(p));use(118);wait(330);assert(!d.horse && !d.rig);
        water();save();
        g.cellar=true;at(.88f,-8,0,-8);frame(true);assert(g.steel[1]>0 && !g.steel[0]);
    }
    s=preset(Ledge);g.watch.wait=0;g.watch.age=3;g.watch.leg=15;g.watch.t=.65f;
    wait(147);assert(d.interrupted && d.rising);wait(370);
    assert(!d.riding() && !g.dungeonKey && g.walkable(p));save();
    s=preset(Ledge);s.heading=1.57f;use(110);use(110);wait(370);
    assert(!d.riding() && !g.dungeonKey && d.rig==1);
    for(int page=Game::Story::ranges[Game::Story::Horse][0];page<Game::Story::bagBase;page++)assert(shown[page]);
    puts("All pages shown from Horse through Signal.");
    puts("Dive: all roles, equipment, Y, save, silt, key, double knock, interrupt, return, water and dungeon passed.");
}
