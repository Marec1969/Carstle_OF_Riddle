#pragma once
#include <cstdio>
#include <fstream>
#include <iomanip>
#include <sstream>
#include <string>
#include <limits>
#include "bridge.h"

// Debug-only, independent of APK version, compiler layout and runtime pointers.
namespace checkpoint {
using Game=BridgePuzzle;
struct State {
    Game game;
    Point camera{.46f,26};
    float heading=0,sceneTime=0,animation=0;
    bool started=false;
};

enum Choice {Load,Start,Tree,Bank,Right,Latched,Bridge,Gate,Yard,Bedroom,Dressing,Reading,Library,Hearth,Study,Regalia,Guest,Ballroom,Knights,Chapel,Treasury,Alchemy,Smithy,Access,Lab,OperatingRoom,Control,Hatch,Shore,Decoy,Patrol,Hound,Bread,KitchenLift,CountGuest,WhiteSheet,Dance,Tube,Seal,Water,CopperBell,AirTest,Diving,Ledge,Resurface,FinnPicker,OskarPicker,Count};
inline State preset(int slot){
    State state;
    auto& g=state.game;
    if(slot==FinnPicker || slot==OskarPicker){
        state=preset(Yard);
        g.cycle(state.camera);
        if(g.active!=(slot==FinnPicker?Game::Finn:Game::Oskar))g.cycle(state.camera);
        state.camera={-.59f,19.5f};state.heading=-1.57f;
        g.people[g.slotFor(Game::Emma)].p={0,8.85f};
        return state;
    }
    if(slot>=CopperBell && slot<=Resurface){
        state=preset(KitchenLift);
        auto& d=g.dive;
        g.watch.wait=35;
        state.heading=0;state.camera={0,1.38f};
        if(slot==CopperBell){
            g.bedroom=g.secondFloor=true;g.feast.writing=true;g.feast.pipe=3;
            state.camera={7.62f,4.14f};state.heading=3.141593f;
        }else{
            d.bell=2;d.hose=true;
            if(slot==AirTest){state.camera={8.08f,1.27f};state.heading=-1.57f;}
            else {
                d.trial=d.weight=d.hitched=d.harness=true;d.horse=8.4f;d.pumps=4;d.rig=1;
                if(slot>=Ledge){
                    d.rig=2;d.diver=g.active;d.depth=4.6f;
                    if(slot==Resurface){g.dungeonKey=true;d.search=4;}
                    g.diveTick(state.camera,0);
                }
            }
        }
        return state;
    }
    if(slot>=KitchenLift && slot<=Water){
        state=preset(Bread);
        auto& f=g.feast;
        g.watch={};g.watch.bread=false;
        for(float& a:g.tower)a=1;
        for(float& a:g.gallery)a=1;
        for(float& a:g.door)a=1;
        g.bedroom=slot!=KitchenLift;
        g.secondFloor=slot>=Dance;
        g.reading=slot==CountGuest || slot==Seal || slot==Water;
        if(slot==KitchenLift){state.camera={-6.64f,2.84f};state.heading=1.57f;}
        if(slot==CountGuest){state.camera={-.59f,-8};state.heading=-1.57f;f.table=true;}
        if(slot==WhiteSheet){state.camera={1.18f,8.05f};state.heading=-2.24f;f.cloth=2;f.swallow=true;g.watch.leg=29;}
        if(slot==Dance){state.camera={0,7.24f};state.heading=3.141593f;f.foot=f.swallow=true;g.watch.leg=15;}
        if(slot==Tube){state.camera={8,6.42f};state.heading=-.91f;}
        if(slot==Seal || slot==Water){
            state.camera={-9.31f,-.1f};state.heading=-1.57f;
            f.foot=f.swallow=f.rose=f.invitation=true;f.dance=5;f.cups=7;
            if(slot==Water){f.sealed=f.jug=true;f.placed=7;}
        }
        return state;
    }
    if(slot>=Patrol && slot<=Bread){
        state=preset(slot==Hound?Alchemy:Yard);
        g.entry.secured=g.entry.joined=g.hasKey=true;
        g.hoist=g.door[0]=g.door[1]=1;
        g.entry.fruit=Game::Entry::Done;
        g.opened=1<<layout::keyCan;
        for(int i=0;i<2;++i)g.people[i]=Game::Walker{{i?.73f:-.73f,1.96f},0};
        if(slot==Patrol){
            g.watch.leg=16;
            state.camera={4.75f,-3.84f};state.heading=1.79f;
            g.watch.wait=.65f;
        }else if(slot==Hound){
            state.camera={7.96f,2.52f};state.heading=0;
        }else{
            g.watch.bread=true;
            state.camera={3.86f,7.63f};state.heading=-2.46f;
        }
        return state;
    }
    if(slot==Shore){
        state=preset(Bank);
        state.camera={-3.84f,18.05f};
        g.entry.blockedPull=true;
        return state;
    }
    if(slot==Decoy){
        state=preset(Yard);
        state.camera={7.04f,-2.04f};
        state.heading=-.61f;
        g.entry.fruit=Game::Entry::Passed;
        g.entry.owner=Game::Emma;
        return state;
    }
    if(slot>=Access && slot<=Hatch){
        state=preset(Yard);
        g.door[4]=1;
        g.cellar=slot!=Hatch;
        g.hatchKey=g.knowsCode=g.dungeonKey=true;
        state.camera={2.8f,-6.65f};
        if(slot==Access){state.camera={1.04f,-7.16f};state.heading=-1.28f;}
        if(slot==Lab){state.camera={-.58f,-8.f};state.heading=1.57079633f;}
        if(slot==OperatingRoom){state.camera={7.24f,-3.91f};state.heading=-2.12f;}
        if(slot==Control){state.camera={8.f,.55f};state.heading=3.14159265f;}
        return state;
    }
    if(slot==Smithy){
        state=preset(Yard);
        state.camera={3.41f,2.8f};
        state.heading=-1.57079633f;
        return state;
    }
    if(slot==Alchemy){
        state=preset(Treasury);
        state.camera={8.f,4.87f};
        state.heading=-.12f;
        return state;
    }
    if(slot==Treasury){
        state=preset(Bedroom);
        state.game.secondFloor=true;
        state.camera={8.f,-.52f};
        state.heading=0;
        return state;
    }
    if(slot==Chapel){
        state=preset(Reading);
        state.game.secondFloor=true;
        state.camera={-5.01f,-8.f};
        state.heading=-1.57079633f;
        return state;
    }
    if(slot==Knights){
        state=preset(Reading);
        state.game.secondFloor=true;
        state.camera={-8.f,-5.04f};
        state.heading=3.14159265f;
        return state;
    }
    if(slot==Ballroom){
        state=preset(Bedroom);
        state.game.secondFloor=true;
        state.camera={4.91f,7.94f};
        state.heading=1.61f;
        return state;
    }
    if(slot==Guest){
        state=preset(Bedroom);
        state.camera={6.57f,2.77f};
        state.heading=-1.57f;
        return state;
    }
    if(slot==Regalia){
        state=preset(Bedroom);
        state.camera={7.69f,-.59f};
        state.heading=-1.074f;
        return state;
    }
    if(slot==Study){
        state=preset(Reading);
        g.clock.key=true;g.clock.seconds=11*3600+50*60;
        state.camera={.86f,-7.16f};
        state.heading=-.34f;
        return state;
    }
    if(slot==Hearth){
        state=preset(Reading);
        state.camera={-2.8f,-6.57f};
        state.heading=0;
        return state;
    }
    if(slot==Library){
        state=preset(Reading);
        state.camera={-7.22f,-.79f};
        state.heading=.68f;
        return state;
    }
    if(slot==Reading){
        state=preset(Bedroom);
        state.game.reading=true;
        state.camera={-6.64f,2.94f};
        state.heading=1.62f;
        return state;
    }
    if(slot==Dressing){
        state=preset(Bedroom);
        state.camera={-.71f,8.f};
        state.heading=1.57079633f;
        return state;
    }
    if(slot==Bedroom){
        state=preset(Yard);
        state.game.bedroom=true;
        state.camera={4.74f,6.69f};
        state.heading=2.30f;
        return state;
    }
    if(slot==Start)return state;
    state.started=true;
    state.sceneTime=10;
    if(slot==Tree){
        state.camera=Game::pickerTip+Point{-.85f,.42f};
        state.heading=-1.13f;
        return state;
    }
    state.camera={0,17.74f};
    g.phase=slot<=Right?Game::Carry:slot==Latched?Game::Hooked:Game::Open;
    g.entry.blockedPull=g.entry.brake=slot>=Latched;
    g.stored=slot==Bank;
    g.handle={.18f,1.15f,17.31f};
    g.tip=g.anchor();
    g.elapsed=6;
    if(g.phase==Game::Open)g.progress=1;
    if(slot==Gate || slot==Yard){
        g.active=Game::Emma;g.gate=true;
        state.camera={0,slot==Yard?4.7f:12.45f};
        g.courtyard=slot==Yard;
        g.released=g.courtyard;
    }
    for(int i=0;i<2;++i){
        auto& m=g.people[i];
        float side=i?1.f:-1.f;
        m.waypoint=2;
        m.p={side*1.12f,17.36f};
        m.yaw=-side*1.57f;
        if(slot==Latched){
            m.p.x=g.onShaft(17.36f).x+side*.51f;
            m.hold=1;
        }
        if(slot==Bridge)m.p={side*1.98f,18.35f};
        if(g.gate){
            m.p={side*.805f,10.55f};
            m.yaw=3.14159265f;
            m.hold=1;
            if(g.released){m.hold=0;m.p.z=11.8f;}
        }
    }
    return state;
}

// Store gameplay fields explicitly. Tracking, grip edges and graphics resources
// belong to the new session. A held tool is aligned with the live controller.
template<class Field> void fields(State& s,int& phase,bool legacy,Field field){
    auto& g=s.game;
    field(s.camera.x); field(s.camera.z); field(s.heading);
    field(s.sceneTime); field(s.animation); field(s.started);
    field(phase); field(g.elapsed); field(g.progress); field(g.side);
    field(g.stored); field(g.inventoryHand);
    field(g.lugX); field(g.lugHeight);
    field(g.handle.x); field(g.handle.y); field(g.handle.z);
    field(g.tip.x); field(g.tip.y); field(g.tip.z);
    if(legacy){
        bool emma=g.active==Game::Emma;
        field(emma);
        g.active=emma?Game::Emma:Game::Oskar;
        g.gate=emma;
    }else{
        field(g.active);field(g.gate);field(g.awaitBank);field(g.reversed);
    }
    field(g.duck); field(g.crouch); field(g.courtyard); field(g.lift);
    for(auto& m:g.people){
        field(m.p.x);field(m.p.z);field(m.yaw);field(m.stride);
        field(m.walk);field(m.hold);field(m.waypoint);field(m.look);
    }
}
template<class Field> void machines(Game& g,Field field){
    field(g.released);field(g.hasKey);field(g.opened);field(g.door[0]);field(g.door[1]);
    field(g.hoist);field(g.raised);
}
inline bool valid(const State& s){
    auto& g=s.game;
    auto fraction=[](float v){return v>=0 && v<=1;};
    for(float a:g.tower)if(!fraction(a))return false;
    if(g.stairAngle!=-1 && !g.stairPosition(s.camera))return false;
    if(!g.story.valid() || !g.dive.valid() || !s.game.feast.valid() || !g.patrolValid() || !g.entry.valid() || !g.clock.valid())return false;
    for(float a:g.gallery)if(!fraction(a))return false;
    if(!fraction(g.steel[0]) || !fraction(g.steel[1]))return false;
    if(g.cellar && (g.bedroom || g.onStairs() || !g.released || !g.inCellar(s.camera)))return false;
    if(g.secondFloor && !g.bedroom)return false;
    if(g.reading && !g.bedroom)return false;
    if(g.bedroom && (!g.released || !g.walkable(s.camera)))return false;
    if(g.baking<0 || g.baking>6 || !(g.bakeTime>=0 && g.bakeTime<=8))return false;
    if(!fraction(g.door[4]) || !fraction(g.door[3]) || !fraction(g.door[2]) || !fraction(g.drawer[0]) || !fraction(g.drawer[1]) || g.drawerMask<0 || g.drawerMask>3)return false;
    if(!fraction(g.raised) || !fraction(g.hoist) || !fraction(g.door[0]) || !fraction(g.door[1]) ||
       g.opened<0 || g.opened>7 || (g.released && g.phase!=Game::Open) || (g.door[1]>0 && !g.hasKey))return false;
    if(hypotf(s.camera.x,s.camera.z)>39.01f || s.sceneTime<0 || s.animation<0 ||
       g.elapsed<0 || g.side<0 || g.side>1 || g.inventoryHand< -1 || g.inventoryHand>1 ||
       !fraction(g.progress) || !fraction(g.crouch) || !fraction(g.lift) ||
       g.active<Game::Finn || g.active>Game::Oskar ||
       (g.awaitBank && g.phase!=Game::Hooked) || (g.gate && g.phase!=Game::Open) || (g.stored && g.phase!=Game::Carry && !g.picking()) ||
       (!g.stored && g.inventoryHand!=-1) || (g.courtyard && !g.gate) ||
       fabsf(g.lugX)!=.54f || (g.lugHeight!=1.8f && g.lugHeight!=2.2f))return false;
    for(auto& m:g.people)if(!fraction(m.hold) || !fraction(m.walk) ||
        m.waypoint<0 || m.waypoint>3 || hypotf(m.p.x,m.p.z)>42)return false;
    return true;
}
inline bool read(const std::string& path,State& out){
    std::ifstream in(path);
    std::string tag;
    if(!(in>>tag) || tag.compare(0,16,"BURG_CHECKPOINT_")!=0)return false;
    int version=0;
    if(tag=="BURG_CHECKPOINT_30")version=30;
    else if(tag=="BURG_CHECKPOINT_28")version=28;
    else if(tag=="BURG_CHECKPOINT_27")version=27;
    else if(tag=="BURG_CHECKPOINT_26")version=26;
    else if(tag=="BURG_CHECKPOINT_25")version=25;
    else if(tag=="BURG_CHECKPOINT_24")version=24;
    else if(tag=="BURG_CHECKPOINT_23")version=23;
    else if(tag=="BURG_CHECKPOINT_22")version=22;
    else if(tag=="BURG_CHECKPOINT_21")version=21;
    else if(tag=="BURG_CHECKPOINT_20")version=20;
    else if(tag=="BURG_CHECKPOINT_19")version=19;
    else if(tag=="BURG_CHECKPOINT_18")version=18;
    else if(tag=="BURG_CHECKPOINT_17")version=17;
    else if(tag=="BURG_CHECKPOINT_16")version=16;
    else if(tag=="BURG_CHECKPOINT_15")version=15;
    else if(tag=="BURG_CHECKPOINT_14")version=14;
    else if(tag=="BURG_CHECKPOINT_13")version=13;
    else if(tag=="BURG_CHECKPOINT_12")version=12;
    else if(tag=="BURG_CHECKPOINT_11")version=11;
    else if(tag=="BURG_CHECKPOINT_10")version=10;
    else if(tag.size()==17 && tag.back()>='1' && tag.back()<='9')version=tag.back()-'0';
    else return false;
    State next;
    int phase=-1;
    bool ok=true;
    fields(next,phase,tag=="BURG_CHECKPOINT_1",[&](auto& value){
        if(!(in>>value) || !std::isfinite(double(value)) || std::abs(double(value))>1.e7)ok=false;
    });
    if(version>=3)machines(next.game,[&](auto& value){
        if(!(in>>value) || !std::isfinite(double(value)))ok=false;
    });
    else if(next.game.courtyard){next.game.released=true;next.game.lift=0;}
    auto& bag=next.game.bag;
    if(version>=30 && (!(in>>bag.item>>bag.hand>>bag.appleAway) || !bag.valid()))return false;
    if(version>=28 && (!(in>>next.game.entry.limb) || next.game.entry.limb<0 || next.game.entry.limb>=24))return false;
    if(version>=27)next.game.story.fields([&](auto& value){
        if(!(in>>value)||!std::isfinite(double(value))||std::abs(double(value))>1.e6)ok=false;
    });
    if(version>=26 && !(in>>next.game.entry.extraTool))return false;
    if(version>=25)next.game.dive.fields([&](auto& value){
        if(!(in>>value)||!std::isfinite(double(value))||std::abs(double(value))>1.e6)ok=false;
    });
    if(version>=24)next.game.feast.fields([&](auto& value){
        if(!(in>>value)||!std::isfinite(double(value))||std::abs(double(value))>1.e6)ok=false;
    });
    if(version>=23)next.game.patrolFields([&](auto& value){
        if(!(in>>value) || !std::isfinite(double(value)) || std::abs(double(value))>1.e6)ok=false;
    });
    if(version>=22){
        next.game.entry.fields([&](auto& value){
            if(!(in>>value) || !std::isfinite(double(value)) || std::abs(double(value))>1.e6)ok=false;
        });
        if(next.game.entry.stone>=0)next.game.entry.stone=-1;
    }else{
        auto& e=next.game.entry;
        e.blockedPull=e.brake=phase>=Game::Lowering || next.game.progress>0;
        e.secured=next.game.hoist>=.99f;
        if(next.game.hasKey)e.fruit=Game::Entry::Done;
    }
    if(version>=4){
        auto& g=next.game;
        if(!(in>>g.door[2]>>g.drawerMask>>g.drawer[0]>>g.drawer[1]))return false;
    }
    if(version>=5 && !(in>>next.game.door[3]>>next.game.baking>>next.game.bakeTime))return false;
    if(version>=6 && !(in>>next.game.door[4]))return false;
    if(version>=7 && !(in>>next.game.bedroom))return false;
    if(version>=8 && !(in>>next.game.reading))return false;
    if(version>=9)for(int i=0;i<(version>=17?12:version>=16?11:version>=15?10:version>=14?9:version>=13?8:version>=12?7:version>=11?6:version>=10?5:4);++i)if(!(in>>next.game.tower[i]))return false;
    if(version>=13 && !(in>>next.game.secondFloor))return false;
    if(version>=18 && !(in>>next.game.stairAngle))return false;
    if(version>=19){
        auto& g=next.game;
        if(!(in>>g.cellar>>g.hatchKey>>g.knowsCode>>g.dungeonKey>>g.steel[0]>>g.steel[1]))return false;
    }
    if(version>=20 && !(in>>next.game.gallery[0]>>next.game.gallery[1]))return false;
    if(version>=21){
        auto& c=next.game.clock;
        if(!(in>>c.seconds>>c.beat>>c.door>>c.weight>>c.nextStrike>>c.open>>c.key>>c.winding>>c.ghostHour>>c.strikes))return false;
    }
    if(version>=12 && !(in>>next.game.linenAtWash))return false;
    if(version==11 && next.game.reading && next.camera.x>6)next.game.reading=false;
    if(!ok || phase<0 || phase>Game::Open || !(in>>tag) || tag!="END" || (in>>tag))return false;
    next.game.phase=Game::Phase(phase);
    next.game.inventoryHand=-1;
    if(!next.game.owns(bag.item))bag.item=Game::Bag::Empty;
    if(!valid(next))return false;
    out=next;
    return true;
}
inline bool write(const std::string& path,State s){
    if(!valid(s))return false;
    std::string tmp=path+".tmp";
    std::ofstream out(tmp,std::ios::trunc);
    if(!out)return false;
    int phase=int(s.game.phase);
    out<<"BURG_CHECKPOINT_30\n"<<std::setprecision(std::numeric_limits<float>::max_digits10);
    fields(s,phase,false,[&](auto& value){out<<value<<' ';});
    machines(s.game,[&](auto& value){out<<value<<' ';});
    auto& g=s.game;
    out<<g.bag.item<<' '<<g.bag.hand<<' '<<g.bag.appleAway<<' ';
    out<<g.entry.limb<<' ';
    g.story.fields([&](auto& value){out<<value<<' ';});
    out<<g.entry.extraTool<<' ';
    g.dive.fields([&](auto& value){out<<value<<' ';});
    g.feast.fields([&](auto& value){out<<value<<' ';});
    g.patrolFields([&](auto& value){out<<value<<' ';});
    g.entry.fields([&](auto& value){out<<value<<' ';});
    out<<g.door[2]<<' '<<g.drawerMask<<' '<<g.drawer[0]<<' '<<g.drawer[1]<<' ';
    out<<g.door[3]<<' '<<g.baking<<' '<<g.bakeTime<<' ';
    out<<g.door[4]<<' '<<g.bedroom<<' '<<g.reading<<' ';
    for(float a:g.tower)out<<a<<' ';
    out<<g.secondFloor<<' '<<g.stairAngle<<' ';
    out<<g.cellar<<' '<<g.hatchKey<<' '<<g.knowsCode<<' '<<g.dungeonKey<<' '<<g.steel[0]<<' '<<g.steel[1]<<' ';
    out<<g.gallery[0]<<' '<<g.gallery[1]<<' ';
    auto& c=g.clock;
    out<<std::setprecision(17)<<c.seconds<<' '<<c.beat<<' '<<c.door<<' '<<c.weight<<' '<<c.nextStrike<<' '
       <<c.open<<' '<<c.key<<' '<<c.winding<<' '<<c.ghostHour<<' '<<c.strikes<<' ';
    out<<g.linenAtWash<<' ';
    out<<"END\n";
    out.close();
    State check;
    if(!out || !read(tmp,check))return false;
#ifdef _WIN32
    // Host tests use a fresh path. Quest rename replaces the last good point atomically.
    if(std::ifstream(path))std::remove(path.c_str());
#endif
    return std::rename(tmp.c_str(),path.c_str())==0;
}
inline std::string slotPath(const std::string& base,int slot){
    return slot==0?base:base+"."+std::to_string(slot+1);
}
struct Controls {
    bool menu=false,down=false,neutral=false,waitRelease=false;
    float duration=0;
    int choice=0,slot=0,sound=-1;
    enum Page {Home,Scenes,Audio} page=Home;
    enum Event {Idle,Save,Select,Cancel,LevelUp,LevelDown,SaveAudio};
    void open(Page where=Home){
        page=where;menu=true;choice=0;sound=-1;down=false;duration=0;neutral=false;
    }
    Event poll(bool pressed,float vertical,bool accept,bool cancel,float dt,float horizontal=0){
        if(!pressed)waitRelease=false;
        if(!menu){
            if(accept){open();return Idle;}
            if(waitRelease)return Idle;
            if(pressed){
                duration+=dt;down=true;
                if(duration>=.65f)open();
            }else if(down){
                down=false;duration=0;slot=0;return Save;
            }
            return Idle;
        }
        if(cancel || (accept && page==Audio)){
            if(page!=Home){bool save=page==Audio;open();return save?SaveAudio:Idle;}
            menu=false;waitRelease=pressed;return Cancel;
        }
        if(accept){
            if(page==Home && choice==2){open(Scenes);choice=Tree;return Idle;}
            if(page==Home && choice==3){open(Audio);sound=0;return Idle;}
            menu=false;waitRelease=pressed;
            if(page==Home){
                if(!choice)return Cancel;
                if(choice>=4){slot=(choice-4)/2;bool save=choice%2;choice=Load;return save?Save:Select;}
            }
            slot=0;return Select;
        }
        if(hypotf(horizontal,vertical)<.32f)neutral=true;
        if(!neutral || std::max(fabsf(horizontal),fabsf(vertical))<.55f)return Idle;
        neutral=false;
        bool sideways=fabsf(horizontal)>fabsf(vertical);
        if(page==Audio){
            if(!sideways)return vertical>0?LevelUp:LevelDown;
            sound=(sound+(horizontal>0?1:5))%6;
        }else if(sideways){
            if(page==Scenes){
                int pages=(Count+9)/10;
                choice=((choice/10+(horizontal>0?1:pages-1))%pages)*10;
            }
        }else{
            int count=page==Home?10:int(Count);
            choice=(choice+(vertical<0?1:count-1))%count;
        }
        return Idle;
    }
};
}
