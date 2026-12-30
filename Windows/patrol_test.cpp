#include <cassert>
#include <cstdio>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/rooms.h"
using namespace checkpoint;
int main(){
    setvbuf(stdout,nullptr,_IONBF,0);
    const char* file="patrol-test.tmp";
    int lever=0,event=0;
    for(float offset:{-.44f,0.f,.44f}){
        Game g{};
        g.released=true;
        g.tower[11]=1; // arrived from the forge
        Point p{5.99f,8.f+offset};
        float yaw=atan2f(p.x-5.57f,offset);
        assert(g.atLanding(p) && !g.walkable({5.45f,8.f}));
        assert(updateRooms(g,p,yaw,.02f,true,0,lever,event)==15);
        bool crossed=false;
        for(int frame=0;frame<33;++frame){
            updateRooms(g,p,yaw,.02f,false,0,lever,event);
            crossed|=!Game::leafClear(p.x,p.z,g.tower[0]);
            assert(g.atLanding(p));
        }
        assert(crossed && g.tower[0]==1 && g.walkable({5.45f,8.f}));
    }
    puts("T1 gate room: both leaves and center open fully through stationary player.");
    for(int scene:{Study,Access,Ballroom,Reading}){
        State s=preset(scene),loaded;
        auto& g=s.game;
        auto p=s.camera;float h=g.elevation();
        g.baking=3;g.bakeTime=2;
        g.cycle(s.camera);
        assert(!g.elevation() && Game::Entry::distance(s.camera,p)>1);
        assert(write(file,s)&&read(file,loaded));
        auto& b=loaded.game;
        updateRooms(b,loaded.camera,0,.03f,false,0,lever,event);
        assert(b.bakeTime>2);
        b.cycle(loaded.camera);b.cycle(loaded.camera);
        assert(b.elevation()==h && Game::Entry::distance(loaded.camera,p)<.01f);
    }
    State s=preset(Patrol),loaded;
    auto& b=s.game;
    b.tower[0]=1;b.stairAngle=1.5f;
    s.camera={8-.85f*cosf(1.5f),8+.85f*sinf(1.5f)};
    assert(b.stairPosition(s.camera));
    b.cycle(s.camera);assert(write(file,s)&&read(file,loaded));
    loaded.game.cycle(loaded.camera);loaded.game.cycle(loaded.camera);
    assert(loaded.game.stairPosition(loaded.camera));
    auto dog=preset(Hound);
    assert(!dog.game.walkable({8,.69f}) && dog.game.walkable({8,1.26f}));
    auto dropped=preset(Shore);
    dropped.game.entry.stone=1;
    assert(write(file,dropped)&&read(file,loaded)&&loaded.game.entry.stone==-1);
    Game::Input grip[2]={{true,1,17.8f,-3.65f,1.1f,0,0,-1},{}};
    loaded.game.update(loaded.camera,grip,.02f);
    assert(loaded.game.entry.stone==0);
    puts("Brutus guards threshold, lost stone recoverable after load.");
    puts("Levels, cellar, spiral angle, baking and save during Y passed.");
    s=preset(Patrol);
    b.door[0]=0;
    assert(!b.clearSight({3.15f,0,4.7f},{3.15f,7.44f},0));
    b.door[0]=1;
    assert(b.clearSight({3.15f,0,4.7f},{3.15f,7.44f},0));
    assert(!b.clearSight({4,0,4.7f},{4,7.44f},0));
    assert(!b.clearSight({3.15f,0,4.7f},{3.15f,4.7f},2.8f));
    b.watch.bread=true;
    assert(!b.inspectBread() && b.watch.bread);
    b.watch.stamp=true;
    assert(b.inspectBread() && !b.watch.bread);
    for(int i=0;i<120;i++)b.patrolTick(s.camera,.02f,lever);
    assert(b.watch.target==b.active);
    b.cycle(s.camera);
    assert(b.watch.target!=b.active && b.watch.target>=0);
    assert(write(file,s)&&read(file,loaded));
    s=loaded;
    for(int i=0;i<150;i++)b.patrolTick(s.camera,.02f,lever);
    assert(b.watch.expulsions==1 && s.camera.z>18 && b.hasKey && b.watch.approved);
    for(float z=18;z>3;z-=.05f)assert(b.walkable({0,z}));
    puts("Sight, walls, bread, discovery through Y and reload, re-entry passed.");
    s=preset(Patrol);
    for(int i=0;i<120;i++)b.patrolTick(s.camera,.02f,lever);
    s.camera={0,4};
    b.patrolTick(s.camera,.02f,lever);
    assert(b.watch.search>0 && b.watch.target<0);
    s=preset(Patrol);s.camera={0,18};b.watch.leg=0;
    Game::Input hands[2]={};
    int keys=0,steps=0,blocked=0;
    for(int i=0;i<14000;i++){
        auto seq=b.watch.sound.serial;
        b.patrolTick(s.camera,.02f,lever);
        b.update(s.camera,hands,.02f);
        updateRooms(b,s.camera,0,.02f,false,0,lever,event);
        auto q=b.watch.position();
        if(seq!=b.watch.sound.serial && b.watch.sound.sound==Game::Entry::Keys){
            keys++;
            assert(Game::Entry::distance({q.x,q.z},b.watch.sound.source)<.05f);
        }
        if(b.watch.leg==0 && steps>10)break;
        steps=std::max(steps,b.watch.leg);
        Game m=b;
        m.bedroom=q.y>1.4f;m.secondFloor=q.y>4.2f;
        m.reading=m.bedroom&&(q.z<0 || (q.x< -5.2f && q.z<5.4f));
        auto r=m.localStair({q.x,q.z});
        if(hypotf(r.x,r.z)>1.35f && !m.walkable({q.x,q.z})){
            if(!blocked || i%10==0)printf("outside %d: %.2f %.2f %.2f\n",b.watch.leg,q.x,q.y,q.z);
            ++blocked;
        }
    }
    printf("Last leg %d/%d, keys %d, blocked %d\n",steps,Game::stops,keys,blocked);
    assert(steps==Game::stops-1 && b.watch.leg==0 && keys>0 && !blocked);
    std::remove(file);
}
