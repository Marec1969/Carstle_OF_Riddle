// Shared puzzle state. Locations are in castle coordinates, heights in metres.
struct Feast {
    int lift=0,meal=0,cloth=0,stitch=0,dance=0,last=-1,pipe=0;
    int cups=0,placed=0,water=0,caller=-1;
    bool cord=false,board=false,roll=false,mug=false,table=false,called=false,visited=false;
    bool letter=false,stamp=false,coal=false,knife=false,swallow=false;
    bool unlatched=false,foot=false,rose=false,invitation=false,sealed=false,jug=false;
    bool writing=false,entered=false,cylinder=false;
    float lord=0,dog=0,away=0,winch=0,cooling=0,beat=0,waterTime=0;
    int filled=0;
    Point detour(float remaining)const{
        constexpr Point path[]={{-3.1f,8},{.79f,8},{1.37f,7.17f},{4.22f,7.17f},{4.52f,8},
            {6.25f,8},{6.7f,6.7f},{8,6.25f},{8,4.35f},{8.27f,4.35f}};
        return Entry::route(path,10,1.51f*std::min(52-remaining,remaining));
    }
    bool freeDesk()const{return called && lord>=17;}
    template<class F> void fields(F f){
        f(lift);f(meal);f(cloth);f(stitch);f(dance);f(last);f(pipe);f(cups);f(placed);f(water);f(caller);
        f(cord);f(board);f(roll);f(mug);f(table);f(called);f(visited);f(letter);f(stamp);f(coal);f(knife);f(swallow);
        f(unlatched);f(foot);f(rose);f(invitation);f(sealed);f(jug);f(writing);f(entered);f(cylinder);
        f(lord);f(dog);f(away);f(winch);f(cooling);f(beat);f(waterTime);f(filled);
    }
    bool valid()const{
        auto range=[](int a,int n){return a>=0 && a<=n;};
        return range(lift,12)&&range(meal,5)&&range(cloth,3)&&range(stitch,4)&&range(dance,5)&&
          last>=-1&&last<=4&&range(pipe,3)&&range(cups,7)&&range(placed,7)&&range(water,7)&&
          caller>=-1&&caller<3&&lord>=0&&lord<=17&&dog>=0&&dog<=1&&away>=0&&away<=60&&
          winch>=0&&winch<=6&&cooling>=0&&cooling<=5&&beat>=0&&beat<=2&&range(filled,7)&&
          waterTime>=0&&waterTime<=5&&(!rose||(swallow&&foot))&&(!invitation||dance==5)&&
          (!sealed||invitation)&&(!cylinder||(water==7&&placed==7&&sealed));
    }
    // From the writing chair to T3, up the spiral and along the inside aisle.
    XYZ lordPos()const{
        constexpr Point west[]={{2.85f,-7.865f},{1.6f,-7.99f},{-5.15f,-8},{-7.14f,-8}};
        constexpr Point hall[]={{-7.14f,-8},{-6.28f,-8},{-6.78f,-6.78f},{-8,-6.28f},{-8,-4.94f},{-6.6f,-4.94f},{-6.6f,3.8f}};
        if(lord<7){auto p=Entry::route(west,4,std::max(0.f,lord-1)*1.67f);return {p.x,2.8f,p.z};}
        if(lord<10.8f){
            float a=turn*(1+(lord-7)/3.8f);
            return {-8+.86f*cosf(a),stairHeight(a),-8-.86f*sinf(a)};
        }
        auto p=Entry::route(hall,7,(lord-10.8f)*2.34f);return {p.x,5.6f,p.z};
    }
    static Point plate(int i){
        constexpr Point tiles[]={{0,8},{.54f,8},{.54f,8.54f},{.54f,9.08f},{0,9.08f}};
        return tiles[i];
    }
} feast;

bool occupiedArea(Point p,bool study)const{
    for(int i=0;i<3;i++){
        Point a=actorPosition(i,p);
        float h=i==active?elevation():places[i].height();
        if(study?(fabsf(h-2.8f)<.1f && a.x>.1f && a.z< -5.6f):
                 (fabsf(h-5.6f)<.1f && a.x>5.6f && fabsf(a.z)<5.35f))return true;
    }
    return false;
}
void feastTick(Point p,float dt){
    auto& f=feast;
    if(!entry.secured)return;
    auto decay=[&](float& x){x=std::max(0.f,x-dt);};
    decay(f.cooling);decay(f.waterTime);
    if(f.called && f.lord>=17 && (f.beat-=dt)<=0){
        f.beat=1.84f;watch.play(Entry::CountPlate,f.lordPos());
    }
    if(f.called){
        if(!tower[5])tower[5]=.001f;
        if(!tower[8])tower[8]=.001f;
        if(occupiedArea(p,true))f.visited=true;
        else if(f.visited && f.lord>=17)f.called=f.visited=false;
    }
    float before=f.lord;
    f.lord=std::clamp(f.lord+(f.called?dt:-dt),0.f,17.f);
    if(before<17 && f.lord>=17){story.cue(Story::CountGuest,true);watch.play(Entry::CountPlate,f.lordPos());}
    auto& sceneBeat=story;
    if(bedroom && reading && !secondFloor && p.z< -6 && p.x> -2.05f && !f.called && !f.lord)
        story.cue(Story::CountDinner);
    decay(sceneBeat.ink);decay(sceneBeat.stand);decay(sceneBeat.foot);
    decay(sceneBeat.hook);decay(sceneBeat.shelf);decay(sceneBeat.knock);
    if(secondFloor && !reading && p.x>5.6f && p.z>0 && p.z<5.35f && !f.writing)
        story.cue(Story::Woof);
    decay(story.toast);
    if(story.dictation && story.count && story.pending[0]==Story::Protocol && roleNotice<=0){
        story.dictation=0;f.writing=true;
        entry.play(Entry::Claws,{8.24f,.76f});
    }
    if(f.writing){
        if(occupiedArea(p,false))f.entered=true;
        else if(f.entered)f.writing=f.entered=false;
    }
    f.dog=std::clamp(f.dog+(f.writing?dt:-dt)*.54f,0.f,1.f);
    if(f.winch>0){
        decay(f.winch);
        if(!f.winch && f.lift==9){
            f.lift=10;entry.play(Entry::Knock,{-9.07f,.49f});
            entry.say(33);
        }
    }
    if(watch.leg!=32)story.wardrobe=0;
    else if(!f.away && !f.foot){
        if(!story.wardrobe){
            watch.wait=2.6f;
            watch.play(Entry::Keys,watch.position());
        }
        story.wardrobe=std::min(5.f,story.wardrobe+dt);
        if(bedroom && !secondFloor && p.z>6.1f && p.x<.3f)story.cue(Story::Sheets);
    }
    if(f.cloth==3 && !f.away && !f.foot && watch.leg==32 && f.caller>=0 &&
       Entry::distance(actorPosition(f.caller,p),{1.75f,8.51f})<1.65f &&
       fabsf((active==f.caller?elevation():places[f.caller].height())-2.8f)<.1f){
        if(!tower[3])tower[3]=.001f;
        if(!tower[6])tower[6]=.001f;
        f.away=52;f.unlatched=true;watch.wait=0;watch.target=-1;watch.alarm=0;
        story.cue(Story::Flag,true);
        watch.play(Entry::Keys,watch.position());
    }
    if(f.away>0){
        auto here=f.detour(f.away);
        decay(f.away);
        if(Entry::distance(here,f.detour(f.away))>.0001f && (watch.steps-=dt)<0){
            watch.steps=.37f;
            watch.play(int(f.away*3)%2?Entry::Keys:Entry::Foot,{here.x,2.8f,here.z});
        }
        if(!f.away){f.cloth=0;f.caller=-1;f.unlatched=f.foot;}
    }
}
void danceStep(int tile){
    auto& f=feast;
    if(!f.rose || f.dance==5 || tile<0 || tile>4)return;
    if(tile==f.dance){
        ++f.dance;watch.play(Entry::Tile,{Feast::plate(tile).x,5.6f,Feast::plate(tile).z});
        if(f.dance==5)entry.say(35);
    }else if(tile!=f.dance-1){
        f.dance=tile==0?1:0;entry.play(Entry::Bolt,Feast::plate(tile));
        entry.say(36);
    }
}
int feastAction(Point p,float yaw,bool use){
    if(!entry.secured || cellar || onStairs())return 0;
    auto& f=feast;
    float best=1.62f;
    int hit=0;
    auto aim=[&](int id,float x,float z,float range=1.5f){
        float a=x-p.x,b=z-p.z,d=hypotf(a,b);
        float lateral=fabsf(a*cosf(yaw)-b*sinf(yaw));
        float score=d*.39f+lateral*1.52f;
        if(d<=range && score<best && -a*sinf(yaw)-b*cosf(yaw)>.42f*d){hit=id;best=score;}
    };
    if(!bedroom){
        if(kitchen(p)){
            aim(60,-9.07f,.49f,1.72f);
            if(drawer[0]>.7f && !f.knife)aim(61,-7.14f,2.84f,1.15f);
        }
        if(bakery(p)){
            if(!f.roll || !f.board)aim(62,-5.04f,-6.89f);
            if(f.stamp && baking==2 && !watch.stamp)aim(63,-1.64f,-7.09f);
            if(watch.bread && watch.stamp && f.meal<5)aim(64,-1.64f,-7.09f);
        }
        if(p.x>6 && p.z>0 && !f.coal)aim(65,9.21f,4.24f,1.7f);
    }else if(!secondFloor){
        if(reading){
            if(!f.mug)aim(66,-9.44f,1.75f);
            if(f.table && !f.called && p.x<0)aim(67,0,-8,2.15f);
            if(!f.letter && p.x>0)aim(68,2.12f,-8.59f,1.8f);
            if(f.water>=5 && f.water<7)aim(69,-2.8f,-9.19f,1.8f);
        }else if(p.x>5.5f && p.z>0 && p.z<5.4f){
            if(!f.foot && !f.cloth)aim(70,9.05f,4.67f);
            if(f.cloth==1)aim(71,9.75f,3.85f,2.56f);
            aim(72,8.85f,1.13f);
        }else if(p.z>5.6f){
            if(f.cloth>=2 && !f.away)aim(73,1.75f,8.51f,1.65f);
            aim(74,-2.35f,9.07f);
            aim(75,-3.63f,8.49f);
            aim(76,-4.87f,8);
        }
    }else if(reading && p.x< -5.4f && fabsf(p.z)<5.35f){
        if(!f.table && p.z>3.18f)aim(77,-8,3.39f,1.86f);
        if(!f.sealed && !hit){
            for(int i=0;i<10;i++)aim(100+i,-8+(p.x<-8?-.29f:.29f),3.1f-i*.8f,1.7f);
        }else if(f.sealed){
            for(int i=0;i<3;i++)aim(78+i,-8,.7f-.8f*i,1.86f);
        }
    }else if(!reading && p.z>5.6f && fabsf(p.x)<5.4f){
        if(!f.cord)aim(81,4.72f,6.21f,1.8f);
        aim(82,0,6.22f,1.32f);
        int under=-1;
        for(int i=0;i<5;i++){
            Point q=Feast::plate(i);
            if(Entry::distance(q,p)<.236f)under=i;
            if(f.dance<5)aim(84+i,q.x,q.z,1.37f);
        }
        if(under!=f.last && f.rose) danceStep(under);
        f.last=under;
        if(!f.rose && under==0)hit=84;
    }else if(!reading && p.x>5.6f){
        if(p.z>5.42f && p.z<7.22f)aim(89,8.59f,5.96f,1.32f);
        else if(p.z>0 && p.z<5.35f)aim(90,9.11f,2.8f,2);
        else if(p.z<0 && p.z> -5.25f){
            // Select the real vessel by heading and controller elevation.
            struct Vessel {float x,y,z;int type;};
            constexpr Vessel shelf[]={
                #include "cup_locations.inc"
            };
            float pitch=asinf(std::clamp(entry.aimY,-1.f,1.f));
            float height=entry.grip.y>5.6f?entry.grip.y-5.6f:1.24f;
            best=.29f;
            for(auto v:shelf){
                float x=v.x-p.x,z=v.z-p.z,dist=hypotf(x,z);
                float forward=-x*sinf(yaw)-z*cosf(yaw);
                if(forward<=0 || dist>1.68f)continue;
                float score=hypotf(x*cosf(yaw)-z*sinf(yaw),dist*(pitch-atan2f(v.y-height,dist)));
                if(score<best){best=score;hit=v.type<0?94:91+v.type;}
            }
        }
    }
    if(!hit || !use)return hit;
    auto say=[&](int text,int sound=Entry::Wood){
        entry.say(text,4);watch.play(sound,{p.x,elevation(),p.z});
    };
    // Only restrict an explicit choice. Free hands retain the context action.
    int needs=Bag::Empty;
    if(hit==60 && f.lift==4)needs=Bag::Cord;
    if(hit==60 && (f.lift==7 || f.lift==8))needs=Bag::Bread;
    if(hit==63)needs=Bag::Stamp;
    if(hit==64)needs=f.meal==2?Bag::Letter:f.meal==3?Bag::Charcoal:Bag::Knife;
    if(hit==71)needs=Bag::Sheet;
    if(hit==77 && bag.item!=Bag::Roll && bag.item!=Bag::Mug)needs=Bag::Board;
    if(hit==84 && !f.rose && bag.item!=Bag::Foot)needs=Bag::Swallow;
    if(hit==104 && p.x<-8)needs=Bag::Invite;
    if(hit>=78 && hit<=80){
        if(!(f.placed&(1<<(hit-78))))needs=Bag::Silver+hit-78;
        else if(f.water<3 && f.placed==7)needs=Bag::Jug;
    }
    if(needs!=Bag::Empty && !allowItem(needs))return hit;
    switch(hit){
    case 60:
        switch(f.lift){
        case 0:say(37);break;
        case 1:f.lift++;story.knock=3.1f;say(38,Entry::Exchange);break;
        case 2:if(!story.knock){f.lift++;story.shelf=1.5f;say(39);}break;
        case 3:if(!story.shelf){f.lift++;story.hook=1.6f;say(40,Entry::Leaves);}break;
        case 4:if(story.hook)break;else if(f.cord){f.lift++;f.winch=2;say(41,Entry::Winch);}
               else say(42);break;
        case 5:if(f.winch)break;
               if(f.letter){f.lift++;story.cue(Story::Bread);entry.play(Entry::Bolt,{-9.07f,.49f});}
               else say(44);break;
        case 6:f.lift=7;f.stamp=true;say(45,Entry::Key);break;
        case 7:case 8:
            if(f.meal==5 && inspectBread()){f.lift=9;f.winch=4;entry.play(Entry::Winch,p);}
            else say(46);break;
        case 10:f.lift=11;f.winch=2;entry.play(Entry::Winch,{-9.07f,.49f});break;
        case 11:if(!f.winch){f.lift=12;story.cue(Story::Reply);entry.play(Entry::Grain,p);}break;
        case 12:f.swallow=true;story.cue(Story::Swallow,true);entry.play(Entry::Key,p);break;
        }break;
    case 61:f.knife=true;say(48);break;
    case 62:f.board=f.roll=true;say(49);break;
    case 63:putAway(Bag::Stamp);watch.stamp=true;say(50);break;
    case 64:
        if(f.cooling>0){say(51);break;}
        if(!f.knife){say(52);break;}
        if(f.meal==0){++f.meal;say(53);break;}
        if(f.meal==1){putAway(Bag::Knife);++f.meal;say(54,Entry::Grain);break;}
        if(f.meal==2 && f.letter){++f.meal;say(55);break;}
        if(f.meal==3 && !f.coal){say(56);break;}
        if(f.meal==3){++f.meal;say(57);break;}
        if(f.meal==4){putAway(Bag::Knife);++f.meal;say(58);break;}
        break;
    case 65:f.coal=true;say(59);break;
    case 66:f.mug=true;say(60);break;
    case 67:f.called=true;story.cue(Story::CallGuest,true);break;
    case 68:
        if(!f.freeDesk()){story.ink=1.8f;story.cue(Story::CountDinner,true);entry.play(Entry::Wood,p);}
        else {f.letter=true;story.cue(Story::Letter);entry.play(Entry::Grain,p);}break;
    case 69:if(f.water==5){f.water=6;say(64);}
        else {f.water=7;f.cylinder=true;story.cue(Story::Confession);story.cue(Story::Basket);say(65,Entry::Catch);}break;
    case 70:f.cloth=1;story.cue(Story::Sheets);say(66);break;
    case 71:f.cloth=2;say(67);break;
    case 72:if(f.water==4){f.water=5;say(68,Entry::Pour);}
        else {f.jug=true;say(69,Entry::Pour);}break;
    case 73:f.caller=active;f.cloth=3;say(70);break;
    case 74:if(!f.unlatched)say(71);
        else if(!f.foot){f.foot=true;story.foot=2;say(72,Entry::Bolt);}
        else {f.stitch=std::max(f.stitch,1);say(73);}break;
    case 75:if(f.stitch==1){++f.stitch;say(74);}
        else if(f.stitch==3){++f.stitch;say(75);}
        else say(76);break;
    case 76:if(f.stitch==2){++f.stitch;say(77);}
        else if(f.stitch==4)say(78);
        else say(79);break;
    case 77:if(f.mug && f.roll && f.board){f.table=true;say(80,Entry::CountPlate);}
        else say(81);break;
    case 82:if(f.dance==5){f.invitation=true;story.cue(Story::Invitation,true);say(82,Entry::Grain);}
        else say(83);break;
    case 81:f.cord=true;say(84);break;
    case 84:case 85:case 86:case 87:case 88:
        if(!f.rose){
            if(hit==84 && f.swallow && f.foot){f.rose=true;danceStep(0);}
            else say(85);
        }else danceStep(hit-84);break;
    case 89:
        if(!f.pipe){f.pipe=1;story.cue(Story::Woof);say(86,Entry::Gurgle);}
        else if(f.pipe==1){
            f.pipe=2;story.cue(Story::Whisper);story.cue(Story::Listen);story.cue(Story::Sign);
            entry.play(Entry::Bolt,p);
        }
        else if(!f.writing && !story.dictation){
            story.cue(f.pipe==3?Story::AgainDictate:Story::Dictate,true);
            story.cue(Story::Protocol,true);f.pipe=3;story.dictation=1;
        }break;
    case 90:if(!f.writing)story.cue(Story::Woof,true);say(f.writing?89:90,Entry::Gurgle);break;
    case 94:say(96);break;
    case 91:case 92:case 93:
        if(!f.writing){say(91,Entry::Growl);break;}
        if(f.cups&(1<<(hit-91))){say(92);break;}
        f.cups|=1<<(hit-91);
        say(hit==91?93:hit==92?94:95,Entry::Key);break;
    case 78:case 79:case 80:{
        int bit=1<<(hit-78);
        if(!(f.placed&bit)){
            if(!(f.cups&bit))say(96);
            else {f.placed|=bit;say(f.placed==7?97:98,Entry::Tile);}
        }else if(f.placed==7 && f.water<3 && f.jug){
            if(f.filled&bit)break;
            f.filled|=bit;
            ++f.water;f.waterTime=2;say(hit==80?99:100,hit==80?Entry::Gurgle:Entry::Pour);
        }else if(f.water==3 && hit==80 && !f.waterTime){f.water=4;say(101,Entry::Gurgle);}
        else if(f.water<3)say(102);
        break;}
    default:
        if(hit<100 || hit>109)break;
        story.seat=hit-100+(p.x<-8?0:10);story.toast=3;
        if(hit==104 && p.x<-8){
        if(f.invitation){putAway(Bag::Invite);f.sealed=true;say(103,Entry::Bolt);}
        else say(104);
    }else say(hit%2?105:106);
    }
    return hit;
}
