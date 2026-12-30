#include <cassert>
#include <cstdio>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/rooms.h"
using namespace checkpoint;
int main(){
    using E=Game::Entry;
    setvbuf(stdout,nullptr,_IONBF,0);
    for(int actor:{FinnPicker,OskarPicker})for(int hand:{0,1}){
        for(int i=0;i<24;i++){
            State s=preset(actor);
            auto& g=s.game;auto& p=s.camera;auto& e=g.entry;
            auto apple=Game::apples[i];
            auto dir=Game::XYZ{apple.x-22,0,apple.z-21}.unit();
            p={apple.x+dir.x*1.35f,apple.z+dir.z*1.35f};
            Game::Input hands[2]={};
            auto& h=hands[hand];
            Game::XYZ palm={p.x-dir.x*.37f,Game::floorAt(p)+1.2f,p.z-dir.z*.37f};
            auto axis=(apple-palm).unit();
            h={true,1,palm.z,palm.x,palm.y,axis.x,axis.y,axis.z};
            if(i<10){e.fruit=E::Tool;e.owner=g.active;g.side=hand;g.guided=false;g.stored=false;}
            else if(hand){h.grip=0;h.trigger=1;}
            auto tick=[&](){g.update(p,hands,.02f);};
            tick();
            if(e.limb!=i)printf("Target %d actual %d fruit %d\n",i,e.limb,e.fruit);
            assert(e.limb==i);
            if(i<10){
                assert(e.fruit==E::Branch);
                for(int j=0;j<60;j++)tick();
            }
            assert(e.fruit==E::Picked && e.owner==g.active && e.hand==hand);
            State saved;
            assert(write("apple.tmp",s) && read("apple.tmp",saved));
            assert(saved.game.entry.limb==i && saved.game.entry.fruit==E::Picked);
            std::remove("apple.tmp");
        }
    }
    {
        State s=preset(Start);
        auto& p=s.camera;auto& g=s.game;
        p={19.8f,23.5f};
        Game::Input h[2]={};
        h[1]={true,1,23.09f,20.f,Game::floorAt(p)+1.2f,0,.8f,-.6f};
        g.update(p,h,.02f);
        assert(g.entry.fruit==E::Tree);
        h[1].dy=-.8f;h[1].trigger=1;
        g.update(p,h,.02f);
        assert(g.entry.fruit==E::Picked && g.entry.limb==15);
        assert(g.phase==Game::Search);
        h[1].trigger=h[1].grip=0;g.update(p,h,.02f);
        p={20,25.9f};
        h[1]={true,1,25.7f,20.3f,Game::floorAt(p)+1.2f,.5f,.5f,-.7071f};
        g.update(p,h,.02f);
        assert(g.carrying() && g.entry.fruit==E::Picked);
    }
    puts("10 branches and 14 fallen apples, both hands, Finn and Oskar, checkpoint passed.");
}
