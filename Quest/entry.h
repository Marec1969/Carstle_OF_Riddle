// Included in BridgePuzzle. All distances are metres in the shared Quest world.
struct Entry {
    enum Sound {Silent,Tension,Clank,Stone,Metal,Chain,Slam,Rattle,Leaves,Bolt,Hoof,
                Bucket,Foot,Grain,Key,Winch,Catch,Drop,Wood,Straw,Chair,Keys,Creak,Growl,Triple,Knock,CountPlate,Tile,Pour,Gurgle,Claws,Bellows,Copper,Exchange,Count};
    enum Fruit {Tree,Tool,Branch,Picked,Passed,Shown,Following,Bait,Returning,Done};
    bool blockedPull=false,brake=false,secured=false,joined=false;
    int limb=0;
    float pullHold=0;
    int fruit=Tree,owner=-1,hand=1,can=-1;
    float branch=0,pen=0,pony=0,keeper=0,away=0,stepTimer=0,guardTimer=0;
    float brakeTravel()const{return std::clamp(1-jerk/.24f,0.f,1.f);}
    float skew=0,jerk=0,knock=0,chain=0,shake=0,solo=0;
    bool slipped=false;
    float toss=0,aimY=0;
    int stone=-1;
    XYZ rock{},velocity{},palm{},grip{};
    int gripSide=1,lid=-1;
    float lidTime=0;
    int sound=Silent,words=0,extraTool=-1;
    unsigned serial=0;
    Point source{};
    float caption=0;
    void play(int fx,Point p){sound=fx;source=p;++serial;}
    void say(int id,float duration=3){words=id;caption=duration;}
    static float distance(Point a,Point b){return hypotf(a.x-b.x,a.z-b.z);}
    static Point route(const Point* path,int count,float t){
        for(int i=1;i<count;i++){
            float len=distance(path[i],path[i-1]);
            if(t<len){
                float k=t/len;
                return path[i-1]+Point{(path[i].x-path[i-1].x)*k,(path[i].z-path[i-1].z)*k};
            }
            t-=len;
        }
        return path[count-1];
    }
    Point guard(float t)const{
        constexpr Point path[]={{4.55f,8.48f},{4.55f,7.36f},{3.15f,7.1f},{3.15f,4.7f},
            {4.96f,1.5f},{5.82f,-2.62f},{3.4f,-2.56f},{1.37f,-1.89f}};
        return route(path,8,std::max(0.f,t-1));
    }
    static constexpr Point bolt(){return {layout::gateX-layout::gateSpan+.216f,layout::gateZ+.16f};}
    static bool atGate(Point p){
        return p.z>layout::gateZ && p.x<layout::gateX && distance(p,bolt())<1.48f;
    }
    static float gateAngle(float progress){
        float u=std::clamp((progress-.18f)/.82f,0.f,1.f);
        return 1.57079633f*u*u*(3-2*u);
    }
    static bool leafBlocks(Point p,float progress){
        auto local=(p-Point{layout::gateX,layout::gateZ}).rotate(-gateAngle(progress));
        return hypotf(local.x-std::clamp(local.x,-layout::gateSpan,0.f),local.z+.045f)<.225f;
    }
    static Point exitStall(float t){
        // Pivot into the side opening, then straighten in the aisle.
        constexpr Point path[]={{8.38f,layout::horseZ},{8.32f,-3.17f},{8.10f,-2.61f},
            {7.80f,-2.29f},{7.25f,-2.18f},{5.45f,-2.18f}};
        return route(path,6,t);
    }
    static float exitYaw(float t){
        auto smooth=[](float x){x=std::clamp(x,0.f,1.f);return x*x*(3-2*x);};
        return .94f*smooth(t/.65f)*(1-smooth((t-.65f)/1.35f));
    }
    Point horse(float t)const{
        if(t<3.82f)return exitStall(t);
        constexpr Point path[]={{5.45f,-2.18f},{1.35f,-2.18f},{.16f,-1.49f}};
        return route(path,3,(t-3.82f)*.844f);
    }
    bool distracted()const{return fruit==Bait && keeper>5.7f;}
    template<class Field> void fields(Field f){
        f(blockedPull);f(brake);f(secured);f(joined);f(fruit);f(owner);f(hand);f(can);
        f(branch);f(pen);f(pony);f(keeper);f(away);f(skew);f(jerk);f(knock);f(rock.x);f(rock.y);f(rock.z);
        f(stone);f(velocity.x);f(velocity.y);f(velocity.z);f(solo);f(shake);f(slipped);
    }
    bool valid()const{
        return extraTool>=-1 && extraTool<=2 && (extraTool<0 || fruit>=Picked) && fruit>=Tree && fruit<=Done && (fruit==Tree || fruit==Done || owner>=0) && owner>=-1 && owner<=2 && hand>=0 && hand<=1 &&
            can>=-1 && can<=2 && stone>=-2 && stone<=1 && branch>=0 && branch<=1 && pen>=0 &&
            pen<=1 && pony>=0 && pony<=10.5f && keeper>=0 && keeper<=19 && away>=0 &&
            away<180 && fabsf(skew)<=1 && (!brake||blockedPull) && (!joined||brake);
    }
} entry;
Point actorPosition(int who,Point player)const{return active==who?player:people[slotFor(who)].p;}
int toolOwner()const{return entry.fruit==Entry::Tool?entry.owner:entry.extraTool;}
bool picking()const{return phase==Open && toolOwner()==active;}
bool nearPole(Point q,float radius)const{
    XYZ a=poleFront(),b=poleBack();
    if(phase==Search){
        auto end=pickerTip+Point{0,staffLength}.rotate(pickerAngle);
        a={pickerTip.x,0,pickerTip.z};b={end.x,0,end.z};
    }
    float x=b.x-a.x,z=b.z-a.z;
    float t=std::clamp(((q.x-a.x)*x+(q.z-a.z)*z)/std::max(.001f,x*x+z*z),0.f,1.f);
    return hypotf(q.x-a.x-t*x,q.z-a.z-t*z)<radius;
}
inline static constexpr XYZ apples[]={
    #include "orchard.inc"
};
float branchDrop()const{return apples[entry.limb].y-floorAt({22,21})-1.64f;}
XYZ branchHook()const{
    XYZ pos=apples[entry.limb];
    pos.y+=.24f-branchDrop()*entry.branch;
    return pos;
}
// Test the visible shaft and the intended controller ray. A trunk collision
// may have stopped the shaft on its way to the fruit.
int aimedLimb(Point player,const Input& h)const{
    if(!h.tracked || !guided || Entry::distance(player,{22,21})>7.7f)return -1;
    XYZ aim=XYZ{h.dx,h.dy,h.dz}.unit(),shaft=(tip-handle).unit();
    float best=1.e6f;
    int which=-1;
    for(int i=0;i<10;++i){
        XYZ d=apples[i]-handle;
        float range=d.length();
        if(range>staffLength+1.f)continue;
        float along=d.dot(shaft);
        float miss=(d-shaft*std::clamp(along,0.f,(tip-handle).length())).length();
        float facing=d.unit().dot(aim);
        bool contact=along>.05f && miss<1.12f;
        if(!contact && (aim.y<-.12f || facing<.57f))continue;
        float score=miss*.35f+range*.13f+2.f*(1.f-facing)+(contact?0.f:.9f);
        if(score<best){which=i;best=score;}
    }
    return which;
}
// Ground apples use the same positions and IDs as the exported fruit meshes.
int fallenApple(Point player,const Input& h)const{
    if(!h.tracked || Entry::distance(player,{22,21})>6.f)return -1;
    XYZ aim=XYZ{h.dx,h.dy,h.dz}.unit();
    float best=10;
    int which=-1;
    for(int i=10;i<24;i++){
        XYZ d=apples[i]-XYZ{h.x,h.y,h.z};
        float along=d.dot(aim),range=d.length(),miss=(d-aim*along).length();
        if(range>.43f && !(aim.y<-.26f && along>0 && range<2.35f && miss<.34f))continue;
        float score=range<.43f?range*.1f:miss+range*.055f;
        if(score<best){best=score;which=i;}
    }
    return which;
}
bool toolInput()const{
    return phase==Search || (phase==Open && !bedroom && !cellar && !onStairs() &&
        (entry.fruit!=Entry::Branch || entry.owner==active));
}
int grabPole(Point player,const Input (&hands)[2],int pressed)const{
    for(int k=0;k<2;k++){
        int i=pressed>=0?pressed^k:k;
        auto& h=hands[i];
        if(!h.tracked || !held[i])continue;
        if(nearPole({h.x,h.z},1.06f) || nearPole(player,1.66f))return i;
    }
    return -1;
}
void entryStep(Point player,const Input (&hands)[2],int pressed,float dt){
    auto& e=entry;
    if(pressed>=0)e.gripSide=pressed;
    auto& controller=hands[e.gripSide];
    e.aimY=controller.tracked?controller.dy:0;
    e.grip=controller.tracked?XYZ{controller.x,controller.y,controller.z}:XYZ{};
    e.caption=std::max(0.f,e.caption-dt);
    e.jerk=std::max(0.f,e.jerk-dt);
    e.knock=std::max(0.f,e.knock-dt);

    e.lidTime=std::max(0.f,e.lidTime-dt);
    e.shake=std::max(0.f,e.shake-dt);
    e.chain=std::max(0.f,e.chain-dt);

    if(e.stone==-2){
        XYZ old=e.rock;
        e.rock=e.rock+e.velocity*dt;
        e.velocity.y-=9.81f*dt;
        auto crosses=[&](float z){return old.z>z && e.rock.z<=z;};
        auto at=[&](float z){return old+(e.rock-old)*((old.z-z)/(old.z-e.rock.z));};
        auto miss=[&](XYZ hit,bool wall){
            e.stone=-1;e.play(wall?Entry::Stone:Entry::Wood,{hit.x,hit.z});e.say(2,1.6f);
        };
        if(e.brake){
            if(e.rock.y<=.074f){e.rock.y=.074f;e.stone=-1;}
        }else{
            // Sweep both reveals, then the actual brake grip behind the window.
            for(float z:{10.23f,9.91f})if(crosses(z)){
                XYZ hit=at(z);
                if(fabsf(hit.x+3.65f)>=.236f || hit.y<=.9f || hit.y>=1.89f){
                    miss(hit,true);break;
                }
            }
            constexpr float radius=.07f,contact=layout::brakeZ+layout::brakeW+radius;
            if(e.stone==-2 && crosses(contact)){
                XYZ hit=at(contact);
                float dx=std::max(0.f,fabsf(hit.x-layout::brakeX)-layout::brakeW);
                float dy=std::max(0.f,fabsf(hit.y-layout::brakeY)-layout::brakeH);
                if(dx*dx+dy*dy<=radius*radius){
                    e.brake=true;e.jerk=.24f;story.inspect=false;
                    e.play(Entry::Metal,{hit.x,hit.z});e.say(3);
                    e.rock=hit;e.velocity={0,.3f,1.1f};
                }else miss(hit,false);
            }
            if(e.stone==-2 && (e.rock.y<-.45f || e.rock.z>21 || fabsf(e.rock.x)>16))
                miss(e.rock,true);
        }
    }
    if(!e.brake && e.blockedPull && phase==Carry && stored && e.stone!=-2){
        if(e.stone<0 && pressed>=0 && Entry::distance(player,{-3.65f,17.87f})<1.55f){
            e.stone=pressed;e.toss=0;e.rock={hands[pressed].x,hands[pressed].y,hands[pressed].z};e.say(1,2.4f);
        }
        if(e.stone>=0){
            auto& h=hands[e.stone];
            if(!h.tracked){e.stone=-1;return;}
            XYZ movement=XYZ{h.x,h.y,h.z}-e.rock;
            float forward=movement.dot({h.dx,h.dy,h.dz})/std::max(dt,.005f);
            e.toss=std::max(e.toss*expf(-dt*12),std::clamp(forward,0.f,3.f));
            e.rock={h.x,h.y,h.z};
            if(!held[e.stone]){
                // Bias the launch angle by the ballistic drop at the brake, not the lateral aim.
                float speed=13.5f+e.toss;
                e.velocity=XYZ{h.dx,h.dy,h.dz}.unit()*speed;
                e.velocity.y+=4.905f*std::clamp(h.z-layout::brakeZ,6.f,10.f)/speed;
                e.stone=-2;
            }
        }
        return;
    }
    if((phase==Search || phase==Carry || phase==Open) && pressed>=0 &&
       (e.fruit==Entry::Tree || (picking() && e.extraTool<0)) && !bedroom && !cellar){
        int apple=fallenApple(player,hands[pressed]);
        if(apple>=0){
            if(e.fruit==Entry::Tool){
                e.extraTool=active;
                if(side==pressed){stored=true;guided=false;inventoryHand=-1;}
            }
            bag.appleAway=false;e.limb=apple;e.owner=active;bag.appleAway=false;e.fruit=Entry::Picked;e.hand=pressed;
            e.palm=e.grip;e.play(Entry::Leaves,player);e.say(144,2);
            return;
        }
    }
    if(phase!=Open){
        if(e.fruit==Entry::Picked && e.owner==active && hands[e.hand].tracked){
            auto& h=hands[e.hand];e.palm={h.x,h.y,h.z};
        }
        return;
    }
    // Use the finite, rendered shaft. Either hand can be nearer than the head.
    // A held grip also works when the player reaches down after squeezing.
    bool ground=e.fruit==Entry::Tree || (e.fruit>=Entry::Picked && e.extraTool<0);
    bool pass=toolOwner()>=0 && toolOwner()!=active;
    int grab=bag.open() || bag.item!=Bag::Empty || (bag.blockUse && pressed<0)?-1:ground?grabPole(player,hands,pressed):pressed;
    if(ground && pressed<0 && (elapsed<descent+.4f || (e.fruit==Entry::Picked && e.owner==active && grab==e.hand)))grab=-1;
    bool fresh=false;
    if((ground || pass || (picking() && stored)) && grab>=0 && hands[grab].tracked &&
       !bedroom && !cellar && !onStairs()){
        auto& h=hands[grab];
        if(stored || nearPole(player,1.66f) || nearPole({h.x,h.z},1.06f)){
            guided=false;
            guide(h,true);
            if(guided){
                stored=false;inventoryHand=-1;
                if(e.fruit>=Entry::Picked)e.extraTool=active;
                else {e.owner=active;e.fruit=Entry::Tool;}
                side=grab;fresh=true;
                e.say(107,1.65f);
            }else if(pressed>=0)e.say(108,2);
        }
    }
    if(picking() && !stored && !fresh){
        auto& h=hands[side];
        if(h.tracked)guide(h,true);
        float dist=Entry::distance(player,{22,21});
        int target=aimedLimb(player,h);
        if((pressed>=0 || held[side]) && target>=0 && e.extraTool<0){
            e.limb=target;e.pullHold=0;e.fruit=Entry::Branch;
            e.play(Entry::Leaves,{apples[target].x,apples[target].z});e.say(7);
        }else if(pressed==1-side && hands[pressed].tracked){
            bool previous=guided;guided=false;
            guide(hands[pressed],true);
            if(guided)side=pressed;
            else {guided=previous;e.say(108,2);}
        }else if(pressed>=0 && dist<5.5f)e.say(e.extraTool>=0?144:109,2);
    }
    if(stored && picking())hint=inventoryHand>=0?Take:Stowed;
    if(e.fruit==Entry::Branch){
        e.branch=std::min(1.f,e.branch+dt*1.6f);
        bool close=Entry::distance(player,{apples[e.limb].x,apples[e.limb].z})<staffLength+1.5f;
        if(e.owner==active && close && e.branch>=.98f && held[side])e.pullHold+=dt;
        else e.pullHold=0;
        if(e.owner==active && close && e.branch>=.98f && (pressed>=0 || e.pullHold>=.45f)){
            e.fruit=Entry::Picked;e.hand=pressed>=0?pressed:side;e.play(Entry::Leaves,player);e.say(8);
            guided=false;
        }
    }else e.branch=std::max(0.f,e.branch-2*dt);
    if(e.owner==active && e.fruit>=Entry::Picked && e.fruit<=Entry::Following){
        auto& h=hands[e.hand];
        e.palm={h.x,h.y,h.z};
    }
    if(e.fruit==Entry::Following || e.fruit==Entry::Bait){
        float next=std::min(1.f,e.pen+dt);
        if(!Entry::leafBlocks(player,next))e.pen=next;
        auto lure=actorPosition(Emma,player);
        float before=e.pony;
        if(e.pen>=.97f && (e.fruit==Entry::Bait ||
           (Entry::distance(lure,e.horse(e.pony))<4.45f && Entry::distance(lure,e.horse(e.pony))>2.12f && Entry::distance(lure,e.horse(e.pony+.16f))<Entry::distance(lure,e.horse(e.pony)))))
            e.pony=std::min(10.31f,e.pony+dt*1.52f);
        if(before!=e.pony && (e.stepTimer-=dt)<=0){e.stepTimer=.38f;e.play(e.pony<2.35f?Entry::Straw:Entry::Hoof,e.horse(e.pony));}
    }
    if(e.fruit==Entry::Bait && e.pony>=10.30f){
        if(!e.away){e.knock=1.72f;e.play(Entry::Bucket,{.16f,.1f});story.cue(Story::Again,true);}
        e.away+=dt;
        if(e.away>.85f && !e.keeper)e.play(Entry::Chair,e.guard(0));
        if(e.away>.85f)e.keeper=std::min(18.6f,e.keeper+dt*1.46f);
        if(e.away>50 || (hasKey && e.away>18)){
            e.fruit=Entry::Returning;e.can=-1;if(!hasKey)e.say(13);
        }
    }
    if(e.fruit==Entry::Returning){
        e.pony=std::max(0.f,e.pony-dt*1.33f);
        if(e.pony==0 && !Entry::leafBlocks(player,e.pen-dt))e.pen=std::max(0.f,e.pen-dt);
        if(e.pony>0 && (e.stepTimer-=dt)<=0){e.stepTimer=.4f;e.play(e.pony<2.35f?Entry::Straw:Entry::Hoof,e.horse(e.pony));}
        if(e.pony<4.4f || e.keeper>14.1f)e.keeper=std::max(0.f,e.keeper-dt*1.43f);
        if(e.keeper==0 && e.pony==0 && e.pen==0){
            e.play(Entry::Chair,e.guard(0));
            e.fruit=hasKey?Entry::Done:Entry::Tree;
            if(!hasKey)e.limb=0;
            if(!hasKey && e.extraTool>=0){e.extraTool=-1;guided=stored=false;inventoryHand=-1;}
            e.away=0;e.owner=-1;handle.x=.18f;
        }
    }
    if(e.keeper>1 && e.keeper<18.5f && (e.guardTimer-=dt)<=0){
        e.guardTimer=.47f;e.play(Entry::Foot,e.guard(e.keeper));
    }
}
