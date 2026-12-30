// Part of BridgePuzzle. Inactive locations use the same stair angle as travel().
struct Place {
    bool upper=false,west=false,top=false,below=false;
    float angle=-1;
    bool away()const{return below || upper || angle>=-mouth;}
    float height()const{return below?-3.2f:angle>=-mouth?stairHeight(angle):top?5.6f:upper?2.8f:0;}
} places[3];
using Stop=PatrolStop;
inline static constexpr Stop route[]={
    {1.3f,8.85f,5.6f},{0,8,5.6f},{-4.2f,8,5.6f},{-4.7f,9.21f,5.6f},
    {-6.6f,9.21f,5.6f},{-6.6f,-4.84f,5.6f},{-8,-4.94f,5.6f,8},
    {-8,-6.28f,5.6f},{-6.78f,-6.78f,5.6f},{-6.28f,-8,5.6f},
    {-7.14f,-8,5.6f},{-7.14f,-8,0},{-6.28f,-8,0,2},
    {-3.15f,-8,0},{-3.15f,-6.36f,0,15},{-3.15f,-3.6f,0},
    {3.15f,-3.6f,0},{5.9f,-4.17f,0},{4.25f,1.52f,0},{6.83f,1.52f,0},
    {4.25f,1.52f,0},{3.15f,4.62f,0,12},{3.15f,7.24f,0},{5.11f,7.24f,0},
    {5.11f,8,0,0},{7.14f,8,0},{7.14f,8,2.8f},{6.28f,8,2.8f,3},
    {4.52f,8,2.8f},{4.22f,7.17f,2.8f},{1.37f,7.17f,2.8f},{.79f,8,2.8f},
    {-3.1f,8,2.8f},{-4.45f,8,2.8f},{-4.45f,8.91f,2.8f},{-4.62f,9.21f,2.8f,18},
    {-6.6f,9.21f,2.8f},{-6.6f,6,2.8f,17},{-6.6f,4.52f,2.8f},
    {-7.96f,4.52f,2.8f},{-8,-4.94f,2.8f,4},{-8,-6.3f,2.8f},{-6.78f,-6.78f,2.8f},{-6.28f,-8,2.8f},
    {-7.14f,-8,2.8f},{-7.14f,-8,5.6f},{-6.28f,-8,5.6f},{-6.78f,-6.78f,5.6f},
    {-8,-6.28f,5.6f,8},{-8,-4.94f,5.6f},{-6.6f,-4.84f,5.6f},{-6.6f,9.21f,5.6f},
    {-4.7f,9.21f,5.6f},{-4.2f,8,5.6f},{0,8,5.6f}
};
static constexpr int stops=sizeof(route)/sizeof(Stop);
struct Watch {
    int leg=0,target=-1,expulsions=0;
    float t=0,steps=0,alarm=0,search=0,warn=0,wait=0,dog=0,age=0;
    bool bread=false,stamp=false,approved=false;
    int tinOwner=-1;
    Entry sound;
    float soundHeight=0;
    unsigned heard=0;
    float investigate=0;
    Point noise{};
    void play(int fx,XYZ p){soundHeight=p.y;sound.play(fx,{p.x,p.z});}
    XYZ position(float ahead=0)const{
        auto a=route[leg],b=route[(leg+1)%stops];
        float f=std::min(1.f,t+ahead);
        if(a.y==b.y)return {a.x+(b.x-a.x)*f,a.y,a.z+(b.z-a.z)*f};
        float angle=(a.y+(b.y-a.y)*f)*turn/2.8f,sign=a.x<0?-1.f:1.f;
        return {sign*(8-.86f*cosf(angle)),stairHeight(angle),sign*(8+.86f*sinf(angle))};
    }
    float bearing()const{
        auto d=position(.001f)-position();
        return atan2f(d.x,d.z);
    }
} watch;
template<class F> void patrolFields(F field){
    for(auto& loc:places){field(loc.upper);field(loc.west);field(loc.top);field(loc.below);field(loc.angle);}
    auto& w=watch;
    field(w.leg);field(w.t);field(w.steps);field(w.alarm);field(w.target);field(w.search);
    field(w.expulsions);field(w.warn);field(w.wait);field(w.dog);field(w.age);
    field(w.bread);field(w.stamp);field(w.approved);field(w.tinOwner);field(w.investigate);field(w.noise.x);field(w.noise.z);
}
bool patrolValid()const{
    for(auto loc:places)if((loc.top&&!loc.upper)||(loc.below&&loc.upper)||
        (loc.angle!=-1 && (loc.angle< -mouth || loc.angle>2*turn+mouth)))return false;
    return watch.leg>=0 && watch.leg<stops && watch.t>=0 && watch.t<1 &&
        watch.target>=-1 && watch.target<=2 && watch.alarm>=0 && watch.alarm<=3 &&
        watch.tinOwner>=-1 && watch.tinOwner<=2 && watch.expulsions>=0 && watch.age>=0;
}
bool clearSight(XYZ a,Point p,float y)const{
    if(y<0 || fabsf(a.y-y)>.62f)return false;
    float d=hypotf(a.x-p.x,a.z-p.z);
    if(d>5.6f)return false;
    // Trace in the floor plan, excluding other actors as occluders.
    auto map=*this;
    map.dive.diver=-1; // A strapped rider cannot walk, but the yard remains visible.
    map.cellar=false;map.stairAngle=-1;map.bedroom=y>1.4f;map.secondFloor=y>4.2f;
    for(auto& m:map.people)m.p={30,30};
    int steps=int(d/.065f)+1;
    for(int i=1;i<steps;i++){
        float f=float(i)/steps;
        Point q={a.x+(p.x-a.x)*f,a.z+(p.z-a.z)*f};
        map.reading=map.bedroom && (q.z<0 || (q.x< -5.2f && q.z<5.4f));
        auto r=localStair(q);
        if(hypotf(r.x,r.z)<1.36f){
            if(hypotf(r.x,r.z)<.43f)return false;
        }else if(!map.walkable(q))return false;
    }
    return true;
}
bool inspectBread(){
    if(!watch.bread)return false;
    watch.approved=watch.stamp;
    entry.say(watch.approved?31:30);
    if(watch.approved)watch.bread=false;
    return watch.approved;
}
void expel(Point& player,int& lever){
    auto& w=watch;
    if(dive.riding()){
        dive.rising=dive.interrupted=true;
        w.target=-1;w.alarm=0;w.wait=10;lever=0;
        entry.say(136,4);return;
    }
    if(dive.rig){dive.rig=0;dive.hitched=false;}
    ++w.expulsions;
    entry.say(w.expulsions==1?27:28,4);
    for(auto& loc:places)loc={};
    bedroom=secondFloor=cellar=reading=duck=guided=pulling=blocked=false;
    stairAngle=-1;crouch=roleNotice=0;lever=0;
    player={0,18.55f};
    for(int i=0;i<2;++i)people[i]=Walker{{i?.98f:-.98f,19.36f},3.14f};
    entry.can=-1;entry.shake=0;
    if(entry.fruit>=Entry::Following && entry.fruit<=Entry::Bait)entry.fruit=Entry::Returning;
    clock.winding=false;
    w.target=-1;w.t=w.alarm=w.steps=w.search=0;w.leg=0;w.wait=6;w.warn=w.investigate=0;
}
bool patrolTick(Point& player,float dt,int& lever){
    auto& w=watch;
    diveTick(player,std::clamp(dt,0.f,.06f));
    if(!entry.secured || !released)return false;
    // Do not catch a player on the wrong side of a raised drawbridge.
    if(raised>0){w.target=-1;w.alarm=0;return false;}
    dt=std::clamp(dt,0.f,.06f);
    w.age+=dt;w.dog=std::max(0.f,w.dog-dt);
    if(!feast.writing && secondFloor && !reading && hypotf(player.x-8,player.z-.56f)<1.55f && !w.dog){
        w.dog=6;entry.say(29);w.play(Entry::Growl,{8,5.6f,.56f});
    }
    if(feast.away>0)return false;
    if(!entry.joined && gate && !story.heard[Story::Dented] && story.gateDown)return false;
    if(story.heard[Story::Dented] && !story.heard[Story::Lady]){
        if(!story.lookWindow)w.play(Entry::Keys,w.position());
        story.lookWindow+=dt;
        if(story.lookWindow>4.5f){story.cue(Story::Lady);story.cue(Story::Warning);}
        return false;
    }
    XYZ a=w.position();
    Point center={a.x,a.z};
    float distance=Entry::distance(player,center);
    w.warn=std::max(0.f,w.warn-dt);
    if(w.wait<=0 && distance<6.4f && fabsf(elevation()-a.y)<.8f && !w.warn && w.target<0 && !w.search){
        w.warn=9;entry.say(24,1.65f);w.play(Entry::Keys,a);w.steps=.45f;
    }
    if(w.heard!=entry.serial){
        w.heard=entry.serial;
        if(fabsf(a.y-elevation())<.65f && Entry::distance(entry.source,center)<4.8f){
            w.noise=entry.source;w.investigate=3.6f;
        }
    }
    w.investigate=std::max(0.f,w.investigate-dt);
    if(w.target>=0){
        auto pos=actorPosition(w.target,player);
        float h=active==w.target?elevation():actorFloor(w.target);
        if(!clearSight(a,pos,h)){
            w.target=-1;w.alarm=0;w.search=3;entry.say(26,2);
        }else if((w.alarm+=dt)>2.65f){
            expel(player,lever);return !dive.riding();
        }
        return false;
    }
    if(w.wait>0){w.wait=std::max(0.f,w.wait-dt);return false;}
    if(w.search>0){w.search=std::max(0.f,w.search-dt);return false;}
    if(dive.riding() && !dive.rising && w.age>2){
        for(int id=0;id<3;++id){
            if(id==dive.diver)continue;
            Point pos=actorPosition(id,player);
            if(Entry::distance(pos,center)<2.45f && clearSight(a,pos,0)){
                w.target=id;entry.say(25,2.6f);return false;
            }
        }
    }
    Point dir=player-center;
    if(!(feast.cloth==3 && feast.caller==active && Entry::distance(player,{1.75f,8.51f})<1.65f) && distance<5.6f && w.age>2 && w.warn<7.7f &&
        (distance<1 || (w.investigate>0 && Entry::distance(player,w.noise)<1.9f) || dir.x*sinf(w.bearing())+dir.z*cosf(w.bearing())>.51f*distance)
        && clearSight(a,player,elevation())){
        w.target=active;entry.say(25,2.6f);return false;
    }
    auto u=route[w.leg],v=route[(w.leg+1)%stops];
    if(u.door>=0){
        float& doorState=u.door<12?tower[u.door]:u.door<17?door[u.door-12]:gallery[u.door-17];
        if(doorState<1){if(!doorState)doorState=.001f;return false;}
    }
    float len=u.y!=v.y?fabsf(v.y-u.y)*2.22f:hypotf(u.x-v.x,u.z-v.z);
    float step=dt*(w.investigate>0?1.31f:.94f);
    w.t+=step/len;
    if(w.t>=1){w.t=0;w.leg=(w.leg+1)%stops;}
    if((w.steps-=step)<=0){
        bool plank=center.x< -5.5f && center.z>5.4f;
        w.play(plank?Entry::Creak:(int(w.age*2)%3?Entry::Keys:Entry::Foot),a);
        w.steps=.49f;
    }
    return false;
}
