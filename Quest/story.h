// Ordered story cues survive role changes, short contextual hints and checkpoints.
struct Story {
    #include "story_ranges.inc"
    static constexpr int first=ranges[0][0];
    int pending[24]{},count=0,part=0;
    float remaining=0;
    bool heard[CueCount]{};
    float lead=0,doorBeat=0,stableBeat=0,afterGate=0,lookWindow=0,knock=0,wardrobe=0;
    float shelf=0,hook=0,ink=0,stand=0,foot=0,dictation=0,toast=0;
    int seat=-1;
    bool inspect=false,gateDown=false,opened=false,sniff=false,called=false;
    int page()const{return count?ranges[pending[0]][0]+part:-1;}
    void cue(Cue id,bool repeat=false){
        if(!repeat && heard[id])return;
        for(int i=0;i<count;i++)if(pending[i]==id)return;
        if(count==24)return;
        pending[count++]=id;heard[id]=true;
        if(count==1)remaining=seconds[page()-first];
    }
    void tick(float dt){
        if(!count || (remaining-=dt)>0)return;
        if(++part==ranges[pending[0]][1]){
            for(int i=1;i<count;i++)pending[i-1]=pending[i];
            --count;part=0;
        }
        remaining=count?seconds[page()-first]:0;
    }
    template<class F> void fields(F f){
        f(count);f(part);f(remaining);
        for(auto& id:pending)f(id);
        for(auto& h:heard)f(h);
        f(lead);f(doorBeat);f(stableBeat);f(afterGate);f(lookWindow);f(knock);f(wardrobe);
        f(shelf);f(hook);f(ink);f(stand);f(foot);f(dictation);f(toast);f(seat);
        f(inspect);f(gateDown);f(opened);f(sniff);f(called);
    }
    bool valid()const{
        for(auto id:pending)if(id<0 || id>=CueCount)return false;
        return seat>=-1 && seat<20 && toast>=0 && toast<=3 && count>=0 && count<=24 && part>=0 && part<ranges[pending[0]][1] && remaining>=0 && remaining<10;
    }
} story;
int visibleCaption()const{
    if(bag.open())return Story::bagBase+bag.cursor;
    if(bag.nearLock && !story.count)return Bag::DoorHelp;
    return story.count?story.page():entry.caption>0?entry.words:-1;
}
