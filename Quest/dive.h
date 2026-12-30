// Puzzle 8. Heights are relative to the cobbled yard, never to the cellar.
struct Dive {
    int bell=0,pumps=0,rig=0,bucket=0,diver=-1,search=0;
    bool hose=false,trial=false,weight=false,harness=false,hitched=false;
    bool rising=false,interrupted=false,full=false,reward=false;
    float depth=0,horse=0,rope=0,knock=0,silt=0,bob=0,beat=0,hoof=0;
    bool riding()const{return diver>=0;}
    int pump()const{return (diver+1)%3;}
    Point pony()const{
        float t=std::max(0.f,horse-.68f);
        if(t<3.82f)return Entry::exitStall(t);
        constexpr Point route[]={{5.45f,-2.18f},{2.1f,-4.52f},{0,-4.52f}};
        if(horse<8.39f)return Entry::route(route,3,(t-3.82f)*1.59f);
        return {0,-4.52f+depth*.52f};
    }
    template<class F> void fields(F f){
        f(bell);f(pumps);f(rig);f(bucket);f(diver);f(search);f(hose);f(trial);f(weight);f(harness);
        f(hitched);f(rising);f(interrupted);f(full);f(reward);f(depth);f(horse);f(rope);f(knock);f(silt);f(bob);f(beat);f(hoof);
    }
    bool valid()const{
        return bell>=0&&bell<=2&&pumps>=0&&pumps<=4&&rig>=0&&rig<=2&&bucket>=0&&bucket<=2&&
            diver>=-1&&diver<=2&&search>=0&&search<=4&&depth>=0&&depth<=4.6f&&horse>=0&&horse<=8.4f&&
            rope>=0&&rope<=2&&knock>=0&&knock<=1.6f&&silt>=0&&silt<=1.2f&&bob>=0&&bob<=3&&
            (!riding()||(rig==2&&weight&&hitched&&pumps==4&&horse>=8.39f))&&
            (riding()||(!rising&&!interrupted&&!depth));
    }
} dive;
float actorFloor(int who)const{return dive.diver==who?-dive.depth:places[who].height();}
void diveTick(Point& player,float dt){
    auto& d=dive;
    auto decay=[&](float& x){x=std::max(0.f,x-dt);};
    decay(d.knock);decay(d.silt);decay(d.bob);decay(d.beat);decay(d.hoof);
    if(d.bucket==1)d.rope=std::min(2.f,d.rope+dt*1.32f);
    if(d.bucket==2 && (d.rope=std::max(0.f,d.rope-dt*.86f))==0){
        d.bucket=0;d.full=true;entry.say(112);entry.play(Entry::Bucket,{0,0});
    }
    if(d.hitched || d.horse || d.rig || d.reward || (d.harness && dungeonKey))
        entry.pen=std::min(1.f,d.horse*1.6f);
    float before=d.horse,old=d.depth;
    d.horse=std::clamp(d.horse+(d.hitched?1:-1)*dt*1.37f,0.f,8.4f);
    if(d.riding()){
        d.depth=std::clamp(d.depth+(d.rising?-1:1)*dt*.64f,0.f,4.6f);
        auto set=[&](int id,Point pos,float yaw){
            if(active==id)player=pos;
            else people[slotFor(id)]=Walker{pos,yaw};
        };
        set(d.diver,{0,.12f},3.141593f);
        set(d.pump(),{8.08f,1.27f},1.57f);
        auto horse=d.pony();
        set((d.diver+2)%3,{horse.x+.94f,horse.z-.36f},-1.57f);
        if(!d.beat){entry.play(Entry::Bellows,active==d.diver?player:Point{8.85f,1.25f});d.beat=1.38f;}
        if(old<4.6f && d.depth>=4.6f)entry.say(127,5);
        if(d.rising && !d.depth){
            set(d.diver,{0,1.38f},3.141593f);
            d.diver=-1;d.rising=false;d.knock=d.silt=0;d.rig=1;
            d.search=dungeonKey?4:0;
            entry.say(d.interrupted?136:dungeonKey?134:135,4);
            d.interrupted=false;watch.wait=6;
        }
    }
    if(!d.horse && before>0)entry.pen=0;
    if(!d.hoof && (before!=d.horse || old!=d.depth) && d.beat<1.36f && (active!=d.diver || d.depth<2.33f)){
        entry.play(Entry::Hoof,d.pony());d.hoof=.51f;
    }
}
int diveAction(Point p,float yaw,bool use){
    auto& d=dive;
    auto say=[&](int id,int sound=Entry::Wood){entry.say(id,3.8f);entry.play(sound,p);};
    if(d.riding()){
        if(!use)return 110;
        if(active!=d.diver){say(active==d.pump()?137:138,active==d.pump()?Entry::Bellows:Entry::Hoof);return 110;}
        if(d.rising)return 110;
        if(d.depth>=4.6f && cosf(yaw)>.61f && !dungeonKey){
            if(!d.search){d.search=1;d.silt=1.2f;say(128,Entry::Gurgle);}
            else if(!d.silt){
                ++d.search;
                if(d.search==4)dungeonKey=true;
                say(127+d.search,Entry::Key);
            }
        }else if(d.knock>0){d.rising=true;d.knock=0;say(133,Entry::Copper);}
        else {d.knock=1.6f;say(132,Entry::Copper);}
        return 110;
    }
    if(!entry.secured || !released || cellar || onStairs())return 0;
    int hit=0;float best=1.56f;
    auto aim=[&](int id,float x,float z){
        x-=p.x;z-=p.z;float r=hypotf(x,z);
        if(r<best && -x*sinf(yaw)-z*cosf(yaw)>.76f*r){best=r;hit=id;}
    };
    if(secondFloor && !reading && feast.writing){
        if(d.bell<2)aim(111,7.18f,5.08f);
        if(!d.hose)aim(112,6.83f,5.21f);
    }else if(!bedroom && !secondFloor){
        if(d.pumps<4 && d.bell==2 && d.hose)aim(113,9.08f,1.25f);
        if(!d.weight)aim(114,layout::weightX,layout::weightZ);
        if(!d.harness)aim(115,9.12f,-.84f);
        if(d.harness && !d.hitched && !d.horse && !dungeonKey)aim(116,Entry::bolt().x,Entry::bolt().z);
        aim(117,1.22f,.21f);
        if(!hit || fabsf(p.x)<.85f)aim(118,0,0);
        if(dungeonKey && !d.hitched && !d.horse && !d.reward){
            if(d.rig==0)aim(119,Entry::bolt().x,Entry::bolt().z);
        }
    }
    if(!hit || !use)return hit;
    switch(hit){
    case 111:say(112+(++d.bell),Entry::Copper);if(d.hose && d.bell==2)story.cue(Story::Lung);break;
    case 112:d.hose=true;if(d.bell==2)story.cue(Story::Lung);say(115);break;
    case 113:say(++d.pumps==4?117:116,Entry::Bellows);break;
    case 114:d.weight=true;say(118,Entry::Chain);break;
    case 115:d.harness=true;say(119);break;
    case 116:if(!allowItem(Bag::Harness))break;story.cue(Story::Work);story.cue(Story::Apple);d.hitched=true;say(120,Entry::Hoof);break;
    case 117:
        if(d.rig && !d.bob){
            d.rig=0;d.hitched=false;say(139,Entry::Winch);break;
        }
        if(d.bob){say(121);break;}
        if(!d.bucket){d.bucket=1;d.full=false;say(110,Entry::Winch);}
        else if(d.bucket==1 && d.rope==2){d.bucket=2;say(111,Entry::Winch);}
        break;
    case 118:
        if(d.bucket || d.bob)break;
        if(d.rig && dungeonKey){d.rig=0;d.hitched=false;say(139,Entry::Winch);}
        else if(dungeonKey)say(140);
        else if(d.pumps<4){story.cue(Story::Horse);story.cue(Story::Legs);say(122,Entry::Bucket);}
        else if(!d.trial){d.trial=true;d.bob=3;say(123,Entry::Pour);}
        else if(!d.weight || !d.hitched || d.horse<8.39f)say(124);
        else if(!d.rig){
            d.rig=1;d.full=false;
            for(int i=0;i<2;++i){
                places[role(i)]={};
                people[i]=Walker{{i?.71f:-.71f,1.31f},3.14f};
            }
            say(125,Entry::Chain);
        }
        else if(d.rig==1){d.rig=2;story.cue(Story::Signal,true);say(126,Entry::Copper);}
        else if(cosf(yaw)<.61f){say(143);}
        else {
            d.diver=active;d.full=false;d.search=0;
            for(auto& loc:places)loc={};
            for(auto& m:people)m.hold=0;
            watch.target=-1;watch.alarm=0;
            say(141,Entry::Winch);
        }break;
    case 119:d.reward=true;say(142,Entry::Straw);break;
    }
    return hit;
}
