#include <cstdio>
#include <cassert>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/rooms.h"
using namespace checkpoint;
int main(){
    setvbuf(stdout,nullptr,_IONBF,0);
    State s=preset(KitchenLift);
    Game& g=s.game;auto& f=g.feast;auto& p=s.camera;
    int event=0,lever=0;
    Game::Input hands[2]={};
    bool shown[Game::Story::pageCount]{};
    auto frame=[&](bool use){g.update(p,hands,.02f);int hit=updateRooms(g,p,s.heading,.02f,use,0,lever,event);
        if(g.visibleCaption()>=Game::Story::first)shown[g.visibleCaption()]=true;
        return hit;};
    auto wait=[&](int n){for(int i=0;i<n;++i)frame(false);};
    using Text=Game::Story;
    auto protocol=[&](){
        assert(!f.writing && g.story.dictation);
        for(int i=0;i<8000 && !f.writing;i++)frame(false);
        assert(f.writing && g.visibleCaption()==Text::ranges[Text::Protocol][0]);
    };
    auto at=[&](int floor,float x,float z,float tx,float tz){
        g.bedroom=floor!=0;g.reading=floor<0;g.secondFloor=abs(floor)==2;
        p={x,z};s.heading=atan2f(x-tx,z-tz);
        if(!g.walkable(p))printf("Blocked %.3f %.3f floor %d\n",x,z,floor);
        assert(g.walkable(p));
    };
    auto use=[&](int want){
        int got=frame(true);
        if(got!=want)printf("Want %d got %d from %.2f %.2f\n",want,got,p.x,p.z);
        assert(got==want);
    };
    auto save=[&](){
        State l;
        const char* path="feast-unit.tmp";
        assert(write(path,s)&&read(path,l));s=l;std::remove(path);
    };
    auto kitchen=[&](){at(0,-8.07f,.88f,-9.07f,.49f);};
    at(0,-6.64f,2.84f,-7.51f,2.84f);use(9);wait(60);use(61);at(0,-6.64f,2.84f,-7.51f,2.84f);use(9);wait(60);
    assert(f.lift==1 && f.knife);
    kitchen();use(60);use(60);assert(f.lift==2);wait(160);
    use(60);wait(80);use(60);wait(85);assert(f.lift==4);
    at(2,4.35f,7,4.72f,6.21f);use(81);kitchen();use(60);wait(108);save();
    assert(f.lift==5);
    at(-1,-8.5f,1.75f,-9.44f,1.75f);use(66);
    at(0,-4.24f,-6.89f,-5.04f,-6.89f);use(62);
    at(-2,-6.59f,3.54f,-8,3.39f);use(77);
    assert(f.table);
    at(-1,.69f,-8,.69f,-9.42f);frame(true);assert(g.story.heard[Text::Clock]);
    at(-1,-.61f,-8,0,-8);use(67);wait(860);
    assert(f.freeDesk());
    at(-1,1.91f,-7.98f,2.12f,-8.59f);use(68);assert(f.letter);
    kitchen();use(60);use(60);assert(f.stamp);
    at(0,8.52f,4.18f,9.21f,4.24f);use(65);
    auto table=[&](){at(0,-1.64f,-7.85f,-1.64f,-7.09f);};
    table();use(12);use(12);use(63);
    at(0,-2.85f,-8.18f,-2.85f,-9);use(13);wait(405);use(13);wait(110);
    table();use(12);wait(160);for(int i=0;i<5;i++)use(64);
    assert(f.meal==5);kitchen();use(60);wait(75);save();wait(145);use(60);assert(!f.swallow);wait(101);use(60);use(60);
    assert(f.swallow && g.watch.approved);
    puts("5: knocks, drawer, cord, extra guest, desk, stamped letter, lift reload, swallow.");
    at(2,0,8,0,9);use(84);assert(!f.rose);
    at(1,8.3f,4.28f,9.05f,4.67f);use(70);
    at(1,8.22f,4.13f,9.75f,3.85f);use(71);
    at(1,1.18f,8.05f,1.75f,8.51f);use(73);
    g.watch.leg=29;
    for(int i=0;i<550;i++){g.patrolTick(p,.02f,lever);frame(false);}
    assert(f.unlatched);save();
    at(1,-2.35f,8.08f,-2.35f,9.07f);use(74);use(74);
    auto stool=[&](){at(1,-3.02f,8.1f,-3.63f,8.49f);use(75);};
    auto mirror=[&](){at(1,-4.37f,8,-4.87f,8);use(76);};
    stool();mirror();stool();mirror();assert(f.stitch==4);
    at(2,0,8,0,9);use(84);
    at(2,0,9.08f,0,8);frame(false);assert(!f.dance);
    for(int i=0;i<5;i++){p=Game::Feast::plate(i);frame(false);}
    assert(f.dance==5);
    at(2,0,7,0,6.22f);use(82);assert(f.invitation);
    puts("6: missing foot rejected, flag, latch, mirror, missed step, dance, invitation.");
    for(int side=0;side<2;side++)for(int i=0;i<10;i++){
        if(!side && i==4)continue;
        float z=3.1f-i*.8f;
        at(-2,side?-6.69f:-9.31f,z,-8,z);use(100+i);
        assert(!f.sealed && g.story.seat==10*side+i && g.story.toast>0);
    }
    at(-2,-9.31f,-.1f,-8,-.1f);use(104);assert(f.sealed && g.story.seat==4);
    at(2,8,6.42f,8.59f,5.96f);use(89);use(89);use(89);save();protocol();wait(100);
    assert(g.walkable({8,.69f}));
    at(2,8.66f,-2.8f,9.41f,-2.8f);use(91);
    at(2,7.34f,-2.62f,6.59f,-2.62f);use(92);
    at(2,7.81f,-4.14f,7.81f,-5.06f);use(93);assert(f.cups==7);
    auto pin=[&](int i){float z=.7f-i*.8f;at(-2,-9.31f,z,-8,z);use(78+i);};
    for(int i=0;i<3;i++)pin(i);
    at(1,8.3f,1.16f,8.85f,1.13f);use(72);
    for(int i:{1,0,2})pin(i);
    wait(110);pin(2);save();assert(f.water==4);
    at(1,8.3f,1.16f,8.85f,1.13f);use(72);
    at(-1,-2.8f,-8.06f,-2.8f,-9.19f);use(69);use(69);save();
    assert(f.cylinder && !f.writing);
    at(2,8,6.42f,8.59f,5.96f);use(89);protocol();
    for(int i=Text::CountDinner;i<=Text::Basket;i++){if(!g.story.heard[i])printf("Missing cue %d\n",i);assert(g.story.heard[i]);}
    at(-1,-.61f,-8,0,-8);use(67);assert(f.called);
    wait(2000);
    for(int page=Text::ranges[Text::CountDinner][0];page<Text::ranges[Text::Horse][0];page++)assert(shown[page]);
    puts("All pages shown from CountDinner through Basket.");
    // The witness account remains readable even when the player found the
    // alchemist before the feast. Restore a checkpoint mid-sentence.
    for(int i=0;i<8000 && g.story.count;++i)frame(false);
    assert(!g.story.count && g.owns(Game::Bag::Confession));
    g.bag.cursor=Game::Bag::Confession;
    g.selectItem(0);
    int first=Text::ranges[Text::Confession][0], next=first;
    int end=first+Text::ranges[Text::Confession][1];
    for(int i=0;i<8000 && next<end;++i){
        if(g.visibleCaption()==next){
            if(next==first+2){save();assert(g.visibleCaption()==next);}
            ++next;
        }
        frame(false);
    }
    assert(next==end);
    puts("Witness account: all pages replayed from inventory including mid-read restore.");
    puts("7: seal, pipe, three goblets, water, wax, cylinder, reusable calls.");
}
