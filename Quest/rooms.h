#pragma once
#include "bridge.h"
inline int updateRooms(BridgePuzzle& b,Point p,float yaw,float dt,bool use,int drive,int& lever,int& event,bool bothGrips=false,
                       int hours=0,float elapsed=0){
    using Bag=BridgePuzzle::Bag;
    b.bag.nearLock=false;
    if(b.bag.open() || b.bag.blockUse){
        use=false;drive=hours=0;bothGrips=false;
    }
    // Ignore suspend/resume gaps. Only the timepiece can take a longer step.
    if(b.baking==5 && (b.bakeTime-=dt)<=6){b.baking=6;b.bakeTime=0;}
    if(b.baking==3 && (b.bakeTime+=dt)>=8){b.baking=4;b.bakeTime=8;}
    b.clock.advance(elapsed>dt && elapsed<=.25f?elapsed:dt);
    using E=BridgePuzzle::Entry;
    auto& e=b.entry;
    using S=BridgePuzzle::Story;
    auto& story=b.story;
    if(story.gateDown && !story.heard[S::Stay]){
        story.afterGate+=dt;
        if(b.active==BridgePuzzle::Emma && (cosf(yaw)<-.53f || story.afterGate>4)){
            story.cue(S::Stay);story.cue(S::Answer);
        }
    }
    if(b.released && !b.hasKey && !b.bedroom && !b.cellar){
        if(!story.opened && b.door[0]>=1 && p.x>1.8f && p.z>6.36f && p.z<9.8f){
            story.opened=true;story.doorBeat=3.4f;
        }
        if(story.doorBeat>0){
            float old=story.doorBeat;story.doorBeat=std::max(0.f,old-dt);
            if(old>2.35f && story.doorBeat<=2.35f)e.play(E::Wood,{3.89f,8.35f});
            if(old>1.81f && story.doorBeat<=1.81f)e.play(E::Key,{2.1f,layout::cans[1]});
        }
        if(!e.distracted() && p.x>1.85f && p.x<3.36f && p.z>7.16f && p.z<8.51f && !story.heard[S::Cans]){
            story.cue(S::Cans);story.stableBeat=8;
        }
        if(story.stableBeat>0){
            float old=story.stableBeat;story.stableBeat=std::max(0.f,old-dt);
            if(old>4.25f && story.stableBeat<=4.25f){e.play(E::Straw,E::bolt());story.cue(S::Thief);}
        }
        if(e.fruit==E::Tree && E::atGate(p) && !story.sniff){
            story.sniff=true;e.play(E::Straw,E::bolt());e.say(6);
        }
        if(b.active==BridgePuzzle::Emma && fabsf(p.x)<1.17f && p.z>8 && p.z<9.42f && e.fruit==E::Tree &&
           (story.sniff || story.opened))story.cue(S::NeedPole);
    }
    // The pawl only holds once it is actually engaged. Gravity keeps working
    // when the user turns away, changes characters or loads a partial lift.
    if(!e.secured && b.hoist>0 && !(lever==6 && drive) && !(use && lever==6)
       && !b.obstructed(false) && !(fabsf(p.x)<1.65f && p.z>9.31f && p.z<10.57f)){
        if(!e.slipped){e.say(15);e.slipped=true;}
        b.hoist=std::max(0.f,b.hoist-dt*.24f);
        if(!b.hoist)e.play(E::Slam,{0,10});
        else if(!e.chain){e.chain=.26f;e.play(E::Chain,{0,10});}
    }
    float cx=layout::clockX-p.x,cz=layout::clockZ+.26f-p.z;
    bool nearClock=b.bedroom && b.reading && !b.secondFloor && !b.onStairs() &&
        cz<0 && hypotf(cx,cz)<1.50f && -sinf(yaw)*cx-cosf(yaw)*cz>.65f*hypotf(cx,cz);
    b.feastTick(p,dt);
    if(nearClock && b.entry.secured && !b.feast.freeDesk()){
        if(use){story.stand=3.6f;story.cue(S::Clock,true);e.play(E::Chair,{2.85f,-7.865f});}
        nearClock=false;
    }
    int clockFocus=b.clock.interact(nearClock,use,drive,bothGrips,dt,hours);
    for(float& a:b.gallery)if(a>0 && a<1)a=std::min(1.f,a+dt*1.7f);
    for(float& a:b.steel)if(a>0 && a<1)a=std::min(1.f,a+dt*1.35f);
    if(b.cellar || (b.released && !b.bedroom && !b.onStairs() && b.northWing(p))){
        if(hypotf(p.x-2.8f,p.z+8)<.77f){
            lever=0;
            if(use){
                if(b.hatchKey && b.allowItem(Bag::HatchKey)){b.cellar=!b.cellar;b.putAway(Bag::HatchKey);}
                else event=3;
            }
            return b.cellar?31:30;
        }
        if(b.cellar){
            lever=0;
            for(int i=0;i<2;++i){
                float x=i?0.f:5.62f;
                if(b.steel[i]>0 || hypotf(p.x-x,p.z+8)>1.38f || (x-p.x)*(-sinf(yaw))<0)continue;
                if(use){
                    if(i?(b.dungeonKey && b.allowItem(Bag::DungeonKey)):b.knowsCode){b.steel[i]=.001f;if(i)b.putAway(Bag::DungeonKey);}
                    else event=3;
                }
                return 32+i;
            }
            return 0;
        }
    }
    // 1/2 doors, 3..5 cans, 6/7 winches. Select by hand reach and gaze.
    for(int i=0;i<int(sizeof(b.tower)/sizeof(b.tower[0]));++i){
        auto& a=b.tower[i];
        if(a<=0 || a>=1)continue;
        float next=std::min(1.f,a+dt*1.6f);
        // T1 to the gate room opens through the player on the narrow landing.
        if(i==0){a=next;continue;}
        bool side=i==1 || i==4 || i==6 || i==8 || i==10 || i==11;
        float sign=(i==3 || i==6 || i==7 || i==10 || i==11)?1.f:-1.f;
        if((i>=7 && i<=10)!=b.secondFloor || (i>=3 && i<=10)!=b.bedroom || b.leafClear(sign*(side?p.z:p.x),sign*(side?p.x:p.z),next))a=next;
    }
    if(!clockFocus){
        int action=b.diveAction(p,yaw,use);
        if(!action)action=b.feastAction(p,yaw,use);
        if(action){lever=0;return action;}
    }
    if(clockFocus){lever=0;return clockFocus;}
    if(b.onStairs()){lever=0;return 21;}
    int focus=0;
    float best=b.machineZone(p)?1.91f:1.22f;
    auto consider=[&](int id,float x,float z){
        float dx=x-p.x,dz=z-p.z;
        float along=-sinf(yaw)*dx-cosf(yaw)*dz;
        float score=hypotf(dx,dz)+1.4f*fabsf(cosf(yaw)*dx-sinf(yaw)*dz);
        if(along>.04f && score<best){best=score;focus=id;}
    };
    bool onLanding=b.atLanding(p);
    if(b.released){
        if(onLanding)best=1.69f;
        if(b.secondFloor){
            lever=0;
            if(b.reading){
                if(!b.tower[8])consider(26,-8.f,-5.57f);
                if(!b.tower[9])consider(27,-5.57f,-8.f);
            }else{
                if(!b.tower[7])consider(25,5.57f,8.f);
                if(!b.tower[10])consider(28,8.f,5.57f);
            }
            if(use && focus)b.tower[focus-18]=.001f;
            return focus;
        }
        if(b.bedroom && !onLanding){
            best=1.48f;
            if(!b.gallery[0])consider(34,layout::galleryX,5.45f);
            if(!b.gallery[1])consider(35,-5.45f,layout::galleryZ);
            if(focus>=34){
                lever=0;
                if(use)b.gallery[focus-34]=.001f;
                return focus;
            }
        }
        if(!b.bedroom || b.reading){
            if(!b.tower[b.bedroom?5:2])consider(b.bedroom?20:17,-5.57f,-8.f);
            if(!b.tower[b.bedroom?4:1])consider(b.bedroom?19:16,-8.f,-5.57f);
        }
        if(!b.bedroom && !b.tower[11])consider(29,8.f,5.57f);
        if(b.bedroom && !b.tower[6])consider(23,8.f,5.57f);
        if(b.bedroom && !onLanding && p.x>6.4f && p.z>0){
            consider(24,layout::closet[0],layout::closet[1]-.28f);
            consider(24,layout::wash[0]-.325f,layout::wash[1]);
        }
        if(!b.tower[b.bedroom?3:0])consider(b.bedroom?18:15,5.57f,8.f);
    }
    if(focus>=15 || b.bedroom || onLanding){
        lever=0;
        if(use && focus==24)b.linenAtWash=!b.linenAtWash;
        else if(use && focus==29)b.tower[11]=.001f;
        else if(use && focus==23)b.tower[6]=.001f;
        else if(use && focus>=15)b.tower[focus-15]=.001f;
        return focus;
    }

    if(b.released){
        if(b.bakery(p)){
            bool atTable=b.baking<2 || b.baking==6;
            auto f=layout::furniture[layout::bakeryStart+int(atTable)];
            if(atTable){
                for(float dx:{-.51f,0.f,.51f})consider(12,f.x+dx,f.z);
            }else consider(13,f.x,f.z+f.d);
        }
        if(!b.door[4])consider(14,3.15f,-5.73f);
        if(!b.door[3])consider(11,-3.15f,-5.73f);
        if(!b.door[2] && (p.x>-5.55f || b.tower[1]>=1))consider(8,-5.73f,3.15f);
        if(b.kitchen(p)){
            auto t=layout::furniture[8];
            if(p.x>t.x+t.w)for(int i=0;i<2;i++)consider(9+i,t.x+t.w,t.z+(i?-.48f:.48f));
        }
        if(b.tower[0]>=1 && p.z>6.36f && !b.door[0])consider(1,3.15f,5.73f);
        if(p.z<5.55f){
            if(!b.door[0])consider(1,3.15f,5.73f);
            // The approach is often off-centre because the lock is on the right.
            // Accept the full door leaf, a controller ray or actual key contact.
            if(!b.door[1] && p.z>3.78f && fabsf(p.x+3.15f)<1.32f){
                auto hitsDoor=[](float x,float z,float dx,float dz){
                    if(dz<.10f || z>5.84f)return false;
                    float t=std::max(0.f,5.65f-z)/dz;
                    return t<2.1f && fabsf(x+t*dx+3.15f)<.85f;
                };
                bool facing=hitsDoor(p.x,p.z,-sinf(yaw),-cosf(yaw));
                bool equipped=b.bag.item==Bag::IronKey && b.hasKey && !b.bag.open();
                const auto& hand=b.bag.pose;
                bool pointing=equipped && hand.tracked && hitsDoor(hand.x,hand.z,hand.dx,hand.dz);
                bool touching=false;
                if(equipped && hand.tracked){
                    auto tip=b.itemFrame().origin;
                    touching=fabsf(tip.x+2.69f)<.255f && fabsf(tip.y-.99f)<.30f &&
                        tip.z>5.38f && tip.z<5.91f;
                }
                bool close=p.z>4.73f && fabsf(p.x+3.15f)<.86f && -cosf(yaw)>.18f;
                if(facing || pointing || touching || close){
                    focus=2;
                    b.bag.nearLock=equipped;
                    if(equipped && !b.bag.justSelected && (touching || b.bag.keyPress))use=true;
                }
            }
        }else if(p.z>6.36f && p.x>2){
            for(int i=0;i<3;i++)consider(i+3,layout::furniture[0].x,layout::cans[i]);
        }else if(b.machineZone(p)){
            for(int i=0;i<2;i++){
                auto f=layout::furniture[i+5];
                if(i)consider(7,f.x+.79f,f.z-.20f);
                else consider(6,f.x,f.z-.69f);
            }
        }
    }
    if(b.released){
        if(e.fruit==E::Picked && b.active==e.owner && fabsf(p.x)<1.16f && p.z>=10.52f && p.z<11.63f){
            focus=53;
            if(use && !b.allowItem(Bag::Apple))return focus;
            if(use){
                auto emma=b.actorPosition(BridgePuzzle::Emma,p);
                if(fabsf(emma.x)<1.16f && emma.z>=8.22f && emma.z<=9.35f){
                    b.bag.appleAway=false;b.putAway(Bag::Apple);e.owner=BridgePuzzle::Emma;e.fruit=E::Passed;e.play(E::Leaves,{0,10});
                }else e.say(18);
            }
        }else if(E::atGate(p) && !b.hasKey && !e.pen){
            focus=54;
            if(use && !b.allowItem(Bag::Apple))return focus;
            if(use){
                if(b.active==e.owner && e.fruit==E::Passed){
                    b.bag.appleAway=false;e.fruit=E::Shown;e.say(10);e.play(E::Straw,E::bolt());
                }else if(b.active==e.owner && e.fruit==E::Shown){
                    e.fruit=E::Following;e.play(E::Bolt,E::bolt());
                }else e.say(6);
            }
        }else if(e.fruit==E::Following && e.owner==b.active && hypotf(p.x,p.z)<1.87f){
            focus=55;
            if(use && !b.allowItem(Bag::Apple))return focus;
            if(use){
                if(e.pony>=5.2f){
                    e.fruit=E::Bait;e.away=0;
                    if(!b.door[0])b.door[0]=.001f;
                }else e.say(19);
            }
        }
        if(focus>=53){lever=0;return focus;}
    }
    if(b.watch.bread && !e.distracted() && hypotf(p.x-4.55f,p.z-8.48f)<1.35f)focus=56;
    if(lever!=focus)lever=0;
    if(use){
        if(focus==56){if(b.allowItem(Bag::Bread))b.inspectBread();}
        else if(focus==1 || (focus==2 && b.hasKey)){
            if(focus==2){
                if(!b.allowItem(Bag::IronKey))return focus;
                b.putAway(Bag::IronKey);
                b.bag.nearLock=false;
                e.say(Bag::Unlocked,1.8f);
            }
            b.door[focus-1]=.001f;
            e.play(focus==1?E::Wood:E::Key,focus==1?p:Point{-2.69f,5.60f});

        }
        else if(focus==2){event=3;e.say(Bag::Locked,2.4f);}
        else if(focus>=3 && focus<=5){
            int id=focus-3;
            if(!e.distracted() && !b.hasKey){if(!story.heard[S::Cans]){story.cue(S::Cans);story.stableBeat=8;}e.play(E::Chair,e.guard(e.keeper));event=7;}
            else if(!(b.opened&(1<<id))){
                if(e.can!=id || b.watch.tinOwner!=b.active){
                    b.watch.tinOwner=b.active;
                    e.can=id;e.shake=.64f;
                    Point hand={e.grip.x,e.grip.z};
                    if(E::distance(hand,p)>1.45f)hand={2.37f,layout::cans[id]};
                    e.play(id==layout::keyCan?E::Key:E::Grain,hand);
                    e.say(id==layout::keyCan?21:22,1.8f);
                }else{
                    e.can=-1;e.lid=id;e.lidTime=.86f;b.opened|=1<<id;
                    if(id==layout::keyCan){b.hasKey=true;event=4;e.say(23);e.play(E::Key,p);}
                    else {event=5;e.play(E::Wood,p);}
                }
            }
        }else if(focus==8)b.door[2]=.001f;
        else if(focus==12 && b.baking<2){if(!b.baking)b.watch.stamp=false;++b.baking;}
        else if(focus==12 && b.baking==6){b.baking=0;b.bakeTime=0;b.watch.bread=true;b.feast.cooling=3;}
        else if(focus==13){if(b.baking==2 || b.baking==4)++b.baking;}
        else if(focus==14)b.door[4]=.001f;
        else if(focus==11)b.door[3]=.001f;
        else if(focus>=9){
            b.drawerMask^=1<<(focus-9);
            if(b.entry.secured && !b.feast.lift && !(b.drawerMask&(1<<(focus-9)))){
                b.feast.lift=1;e.play(E::Triple,{-9.07f,.49f});
            }
        }
        else if(focus==6){
            if(lever==6 && b.hoist>=.999f){
                e.secured=true;lever=0;e.play(E::Catch,{-2.82f,7.94f});e.say(16);
            }else if(lever==6){lever=0;e.say(15);}
            else{
                lever=6;
                e.play(E::Bolt,{-2.82f,7.94f});
            }
        }else if(focus==7)lever=lever?0:7;
    }

    if(lever && drive && !bothGrips){
        bool bridge=lever==7;
        if((bridge?drive>0:drive<0) && b.obstructed(bridge))event=6;
        else{
            float& value=bridge?b.raised:b.hoist;
            float before=value;
            value=std::clamp(value+drive*dt/(bridge?4.f:3.f),0.f,1.f);
            if(value!=before){
                if(!bridge)e.secured=false;
                if(!e.chain){e.chain=.24f;e.play(bridge?E::Winch:E::Chain,bridge?Point{layout::furniture[6].x,layout::furniture[6].z}:Point{-2.51f,8.52f});}
            }
        }
    }
    return focus;
}
