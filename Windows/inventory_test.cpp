#include <cassert>
#include <cstdio>
#include <sstream>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/rooms.h"
using namespace checkpoint;
using Bag=Game::Bag;
int main(){
    setvbuf(stdout,nullptr,_IONBF,0);
    for(int left=0;left<2;left++){
        State s=preset(Yard);
        auto& g=s.game;
        g.hasKey=true;g.door[1]=0;
        s.camera={-3.15f,5.1f};s.heading=3.14159265f;
        s.game.entry.fruit=Game::Entry::Done;
        // Recreate the previous writer's record without adding inventory data.
        assert(write("bag.tmp",s));
        std::ifstream in("bag.tmp");std::string tag,value;
        in>>tag;
        int n=0,phase;fields(s,phase,false,[&](auto&){++n;});
        machines(g,[&](auto&){++n;});
        std::ofstream old("bag28.tmp");old<<"BURG_CHECKPOINT_28\n";
        for(int i=0;in>>value;i++)if(i<n || i>=n+3)old<<value<<' ';
        old.close();in.close();s={};assert(read("bag28.tmp",s) && g.hasKey);
        int lever=0,event=0;Game::Input h[2]={};
        auto frame=[&](bool use){
            g.update(s.camera,h,.02f);
            return updateRooms(g,s.camera,s.heading,.02f,use,0,lever,event);
        };
        g.browse(left);
        assert(g.bag.cursor==Bag::IronKey);
        h[1-left]={true,1,5.3f,-3.15f,1.3f,0,0,1};
        assert(frame(true)==2 && g.door[1]==0 && g.bag.item==Bag::IronKey && g.bag.hand==1-left);
        h[1-left].grip=0;frame(false);frame(false);
        assert(write("bag.tmp",s));s={};assert(read("bag.tmp",s) && g.bag.item==Bag::IronKey);
        h[1-left].grip=1;assert(frame(true)==2 && g.door[1]>0 && !g.bag.item);
        g.cycle(s.camera);g.browse(left);assert(g.bag.cursor==Bag::IronKey);
        std::remove("bag.tmp");std::remove("bag28.tmp");
    }
    puts("28 save, key in both hands, door, role switch and 30 save passed.");
    for(int side=0;side<2;side++)for(int mode=0;mode<5;mode++){
        State s=preset(Yard);auto& g=s.game;
        g.hasKey=mode!=4;g.door[1]=0;
        s.camera={-2.59f,4.35f};
        int lever=0,event=0;
        Game::Input hands[2]={};auto& h=hands[side];
        h={true,1,4.76f,-2.69f,1.02f,0,0,1};
        auto frame=[&](float yaw,bool use=false){
            g.update(s.camera,hands,.014f);
            return updateRooms(g,s.camera,yaw,.014f,use,0,lever,event);
        };
        if(mode==4){
            frame(3.141593f,true);
            assert(!g.door[1] && event==3 && g.visibleCaption()==Bag::Locked);
            continue;
        }
        g.browse(1-side);frame(3.141593f,true);
        assert(g.bag.item==Bag::IronKey && !g.door[1]);
        assert(g.visibleCaption()==Bag::DoorHelp);
        assert(g.handCurl(side,0)>.75f && g.handCurl(1-side,0)==0);
        // Keep the key's bow in the pinch when the wrist rolls through 360 degrees.
        for(int i=0;i<32;i++){
            h.rx=cosf(i*.19635f);h.ry=sinf(i*.19635f);
            frame(3.141593f);
            auto f=g.itemFrame();
            auto bow=f.origin+f.up*.126f;
            float radius=(bow-Game::XYZ{h.x,h.y,h.z}).length();
            assert(radius>.05f && radius<.065f && !g.door[1]);
        }
        h.rx=-1;h.ry=0;
        if(mode==0){
            // The head is turned away. Maintaining grip and reaching the keyhole is enough.
            s.camera.z=5.05f;h.z=5.39f;frame(0);
        }else if(mode==1){
            // Trigger must work even when the grip has never been released.
            h.trigger=1;frame(0);
        }else if(mode==2){
            h.grip=0;frame(3.141593f);h.grip=1;frame(3.141593f,true);
        }else{
            s.camera.z=2.7f;h.z=3.1f;h.trigger=1;frame(3.141593f);
            assert(!g.door[1]);continue;
        }
        assert(g.door[1]>0 && g.bag.item==Bag::Empty);
        for(int i=0;i<50;i++)frame(3.141593f);
        assert(g.door[1]==1 && g.walkable({-3.15f,5.83f}));
    }
    puts("Bow contact, wrist roll, off-centre reach, squeeze, trigger, range, locked door and passage passed.");
    bool tested[Bag::Count]={};
    for(int mode=0;mode<3;mode++)for(int hand=0;hand<2;hand++){
        State s=preset(Yard);auto& g=s.game;auto& f=g.feast;auto& d=g.dive;
        g.hasKey=g.hatchKey=g.dungeonKey=g.watch.bread=true;
        g.entry.fruit=mode==0?Game::Entry::Tool:Game::Entry::Picked;
        g.entry.owner=g.active;
        f.knife=f.board=f.roll=f.mug=f.cord=f.letter=f.stamp=f.coal=true;
        f.swallow=f.foot=f.invitation=f.jug=true;
        f.cloth=1;f.stitch=4;f.lift=mode?12:4;f.cups=7;f.water=mode?7:6;f.cylinder=mode;
        d.bell=2;d.hose=d.weight=d.harness=true;
        for(int id=0;id<Bag::Count;id++){
            if(!g.owns(id))continue;
            Game b=g;Game::Input hands[2]={};
            for(int j=0;j<Bag::Count && b.bag.cursor!=id;j++)b.browse(hand);
            assert(b.bag.cursor==id && b.visibleCaption()==Game::Story::bagBase+id);
            hands[1-hand]={true,1,19,.3f,1.2f,0,.2f,-1};
            b.update({0,19},hands,.02f);
            assert(!b.bag.open());
            if(id==Bag::Pole)assert(b.carrying());else assert(b.bag.item==id);
            tested[id]=true;
        }
        f.table=true;f.placed=7;f.rose=true;f.meal=5;d.rig=1;
        for(int id:{Bag::Board,Bag::Mug,Bag::Roll,Bag::Silver,Bag::Gold,Bag::BirdCup,Bag::Foot,Bag::Swallow,Bag::Letter,Bag::Charcoal,Bag::Hose,Bag::Bell,Bag::Weight})assert(!g.owns(id));
    }
    for(bool ok:tested)assert(ok);
    puts("All item slots selectable on both sides. Installed and spent items removed.");
}
