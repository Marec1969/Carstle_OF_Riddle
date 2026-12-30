#include <cassert>
#include <cstdio>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "debug_checkpoint.h"
#include "rooms.h"
int main(){
    using namespace checkpoint;
    {
        StudyClock clock;
        clock.seconds=11*3600+59*60;
        clock.interact(true,true,1,false,.02f);
        clock.advance(.6f);
        clock.interact(true,false,0,false,.02f);
        clock.interact(true,true,1,false,.02f);
        assert(clock.twelve() && clock.clicks==1 && !clock.strikes);
        clock.interact(true,false,0,false,.02f);
        clock.interact(true,true,0,true,.02f);
        assert(!clock.winding && clock.clicks==2);
        clock.key=true;
        clock.interact(true,false,0,false,.02f);
        clock.interact(true,true,0,true,.02f);
        assert(clock.winding);
        for(int i=0;i<900;i++)clock.advance(.02f);
        assert(clock.strikes==12 && clock.ghostHour && clock.valid());
    }
    {
        BridgePuzzle b;
        int lever=0,event=0;
        auto& clock=b.clock;
        clock.seconds=23*3600+17*60+12.5;
        clock.open=true;clock.door=1;
        clock.interact(true,false,0,false,.02f,1);
        assert(clock.seconds==17*60+12.5);
        clock.interact(true,false,0,false,.02f);
        clock.interact(true,false,0,false,.02f,-1);
        assert(clock.seconds==23*3600+17*60+12.5);
        clock.interact(true,false,0,false,.02f);
        clock.interact(true,true,1,false,.02f);
        assert(clock.seconds==23*3600+18*60);
        clock.seconds=11*3600;
        clock.weight=1;
        clock.interact(true,false,0,false,.02f,1);
        assert(clock.twelve() && clock.strikes==1);
        for(int i=0;i<1200;++i)
            updateRooms(b,{0,20},0,.04f,false,0,lever,event,false,0,.05f);
        assert(std::abs(clock.seconds-43260)<.001 && clock.ghostHour);
    }
    Controls c;
    auto press=[&](bool down,float y=0,bool a=false,bool b=false){
        return c.poll(down,y,a,b,.02f);
    };
    press(true);
    assert(press(false)==Controls::Save);
    for(int i=0;i<40;i++)assert(press(true)==Controls::Idle);
    assert(c.menu && press(false)==Controls::Idle);
    press(false,-1);
    press(false,-1);
    assert(c.choice==Start && press(false,0,false,true)==Controls::Cancel);
    assert(!c.menu);
    auto a=[&](){return press(false,0,true);};
    auto row=[&](int n){for(int i=0;i<n;++i){press(false);press(false,-1);}};
    a();assert(c.menu && c.page==Controls::Home);
    row(1);assert(a()==Controls::Select && c.choice==Start);
    a();row(2);a();assert(c.page==Controls::Scenes && c.choice==Tree);
    press(false);c.poll(false,0,false,false,.02f,-1);
    assert(c.choice==CopperBell);row(5);assert(a()==Controls::Select && c.choice==FinnPicker);
    for(int i=0;i<3;i++){
        a();row(5+2*i);assert(a()==Controls::Save && c.slot==i);
        a();row(4+2*i);assert(a()==Controls::Select && c.choice==Load && c.slot==i);
    }
    a();row(3);a();assert(c.page==Controls::Audio);
    press(false);assert(press(false,1)==Controls::LevelUp);
    assert(a()==Controls::SaveAudio && c.page==Controls::Home);
    assert(press(false,0,false,true)==Controls::Cancel);
    assert(slotPath("example",0)=="example" && slotPath("example",2)=="example.3");
    for(int i=0;i<3;i++){
        auto point=preset(i==0?Start:i==1?FinnPicker:OskarPicker);
        auto file=slotPath("debug-slot.unit.tmp",i);
        assert(write(file,point));
    }
    for(int i=0;i<3;i++){
        State point;
        auto file=slotPath("debug-slot.unit.tmp",i);
        assert(read(file,point));
        if(!i)assert(point.game.phase==Game::Search && !point.started);
        else {
            auto& g=point.game;
            assert(g.active==(i==1?Game::Finn:Game::Oskar));
            Game::Input h[2]={};h[1]={true,0,19.5f,-.2f,.85f,1,0,0,.7f};
            g.update(point.camera,h,.016f);assert(g.carrying());
        }
        std::remove(file.c_str());
    }
    puts("A opens menu, restart, page jump, audio and three independent saves passed.");
    const char* path="checkpoint.unit.tmp";
    State loaded;
    {
        auto room=preset(Dressing);
        auto& g=room.game;
        assert(g.walkable(room.camera) && g.walkable({0,8}) && !g.walkable({0,8.7f}));
        for(auto f:layout::bedroom)assert(!g.walkable({f.x,f.z}));
        assert(write(path,room) && read(path,loaded) && loaded.game.bedroom && loaded.camera.x<0);
    }
    for(int slot=Start;slot<Count;slot++){
        auto point=preset(slot);
        if(point.game.dive.riding()){
            assert(point.game.dive.diver==point.game.active && point.game.dive.depth==4.6f);
            assert(!point.game.walkable(point.camera));
        }else assert(point.game.walkable(point.camera));
        assert(write(path,point) && read(path,loaded));
        auto& g=loaded.game;
        assert(g.phase==point.game.phase && g.active==point.game.active);
        assert(loaded.camera.x==point.camera.x && loaded.camera.z==point.camera.z);
        assert(g.scene==nullptr && !g.pulling && !g.held[1]);
        if(slot==Reading){
            assert(g.reading && g.bedroom && g.elevation()==2.8f);
            for(auto f:layout::reading)assert(!g.walkable({f.x,f.z}));
        }
        if(slot==Bank)assert(g.stored);
        if(slot==Right)assert(!g.stored && g.side==1);
        if(slot==Latched)assert(g.ready() && g.phase==Game::Hooked);
        if(slot==Bridge)assert(g.phase==Game::Open);
        if(slot==Gate)assert(g.active==Game::Emma && g.lift==0);
        if(slot==Bedroom){
            assert(g.bedroom && g.elevation()==2.8f && !g.walkable({2.8f,8.65f}));
            assert(!g.walkable({2.8f,6.51f}) && g.walkable({2.8f,7.1f}));
        }
        if(slot==Yard)assert(g.courtyard && g.released && g.lift==0);
    }
    for(int slot=Start;slot<Count;++slot){
        auto point=preset(slot);
        for(int i=0;i<3;i++){
            point.game.cycle(point.camera);
            assert(write(path,point) && read(path,loaded));
            assert(loaded.game.active==point.game.active && loaded.game.gate==point.game.gate);
            assert(point.camera.x==loaded.camera.x && point.camera.z==loaded.camera.z);
        }
    }
    for(int slot:{Start,Latched,Gate,Yard}){
        auto old=preset(slot);
        int phase=old.game.phase;
        std::ofstream legacy(path);
        legacy<<"BURG_CHECKPOINT_1 ";
        fields(old,phase,true,[&](auto& value){legacy<<value<<' ';});
        legacy<<"END";
        legacy.close();
        assert(read(path,loaded));
        assert(loaded.game.active==(slot>=Gate?Game::Emma:Game::Oskar));
    }
    for(int who:{Game::Oskar,Game::Finn}){
        auto approach=preset(Bridge);
        if(who==Game::Finn)approach.game.cycle(approach.camera);
        auto& gate=approach.game;
        Game::Input grip[2]={};
        Point spot{who==Game::Finn?-.805f:.805f,10.55f};
        for(int i=0;i<800;i++)gate.update(spot,grip,.01f);
        assert(gate.gate && gate.active==who && gate.lift==0);
        grip[0]={true,1,10.1f,spot.x,.66f};
        gate.update(spot,grip,.01f);
        assert(gate.lift>0);

        auto point=preset(Gate);
        auto& g=point.game;
        while(g.active!=who)g.cycle(point.camera);
        Game::Input hands[2]={};
        for(int i=0;i<80;i++)g.update(point.camera,hands,.01f);
        assert(g.lift==0);
        hands[0]={true,1,10.1f,point.camera.x,.66f};
        g.update(point.camera,hands,.01f);
        assert(g.lift>0);
        float paused=g.lift;
        hands[0].grip=0;
        g.update(point.camera,hands,.01f);
        assert(g.lift==paused);
        while(g.active!=Game::Emma)g.cycle(point.camera);
        for(int i=0;i<500;i++)g.update(point.camera,hands,.01f);
        assert(g.lift==1);
    }
    State saved=preset(Latched);
    saved.game.lugX=-.54f;saved.game.lugHeight=2.2f;
    saved.heading=1.634f;saved.game.progress=.71429f;
    saved.game.pulling=true;saved.game.held[1]=true;
    assert(write(path,saved) && read(path,loaded));
    assert(loaded.heading==saved.heading && loaded.game.progress==saved.game.progress);
    assert(!loaded.game.pulling && !loaded.game.held[1]);
    saved.game.phase=Game::Lowering;saved.game.elapsed=1.76f;
    assert(write(path,saved) && read(path,loaded));
    assert(loaded.game.lowering()==saved.game.lowering());
    saved.game.side=3;
    assert(!write(path,saved) && read(path,loaded));
    std::ofstream(path,std::ios::trunc)<<"BURG_CHECKPOINT_1 0 0";
    assert(!read(path,loaded) && loaded.game.phase==Game::Lowering);
    std::remove(path);
    puts("Eleven presets, button gestures, rollback and mid-pull restore passed.");
}