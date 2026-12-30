// The quest state is the single source of ownership, also for pre-inventory saves.
struct Bag {
    #include "bag_ids.inc"
    int cursor=-1,item=Empty,hand=1,present=0;
    bool blockUse=false,appleAway=false,justSelected=false,keyPress=false,nearLock=false;
    static constexpr int KeyHelp=Story::bagBase+Count+2,DoorHelp=KeyHelp+1,Locked=DoorHelp+1,Unlocked=Locked+1;
    static bool key(int id){return id==IronKey || id==DungeonKey || id==HatchKey;}
    Input pose{};
    bool open()const{return cursor>=0;}
    void close(){cursor=-1;pose={};}
    bool valid()const{return item>=Empty && item<Count && hand>=0 && hand<=1;}
} bag;

bool owns(int id)const{
    const auto& f=feast;
    switch(id){
    case Bag::Empty:return true;
    case Bag::IronKey:return hasKey;
    case Bag::Pole:return phase==Carry || picking();
    case Bag::Apple:return entry.owner==active && entry.fruit>=Entry::Picked && entry.fruit<=Entry::Following;
    case Bag::Knife:return f.knife;
    case Bag::Board:return f.board && !f.table;
    case Bag::Roll:return f.roll && !f.table;
    case Bag::Mug:return f.mug && !f.table;
    case Bag::Cord:return f.cord && f.lift<5;
    case Bag::Letter:return f.letter && f.meal<3;
    case Bag::Stamp:return f.stamp;
    case Bag::Charcoal:return f.coal && f.meal<4;
    case Bag::Bread:return watch.bread;
    case Bag::Reply:return f.lift>=12;
    case Bag::Swallow:return f.swallow && !f.rose;
    case Bag::Sheet:return f.cloth==1;
    case Bag::Foot:return f.foot && !f.rose;
    case Bag::DancePlan:return f.stitch>=4;
    case Bag::Invite:return f.invitation;
    case Bag::Silver:case Bag::BirdCup:case Bag::Gold:return (f.cups & ~f.placed & (1<<(id-Bag::Silver)))!=0;
    case Bag::Jug:return f.jug;
    case Bag::Cylinder:return f.water>=6 && !f.cylinder;
    case Bag::Confession:return f.cylinder;
    case Bag::Bell:return dive.bell && !dive.rig;
    case Bag::Hose:return dive.hose && !dive.rig;
    case Bag::Weight:return dive.weight && !dive.rig;
    case Bag::Harness:return dive.harness && !dive.hitched && !dive.horse;
    case Bag::HatchKey:return hatchKey;
    case Bag::DungeonKey:return dungeonKey;
    default:return false;
    }
}
void browse(int hand){
    if(!bag.open()){
        bool stow=bag.item!=Bag::Empty && owns(bag.item);
        if((phase==Carry || picking()) && !stored)inventory(hand);
        bag.item=Bag::Empty;
        if(owns(Bag::Apple))bag.appleAway=true;
        bag.cursor=0;
        if(stow){bag.present=hand;inventoryHand=-1;return;}
    }
    bag.present=hand;
    bool any=false;
    for(int id=1;id<Bag::Count;id++)if(owns(id)){any=true;break;}
    if(!any){bag.close();entry.say(Story::bagBase+Bag::Count,1.8f);return;}
    do {bag.cursor=(bag.cursor+1)%Bag::Count;}while(!owns(bag.cursor));
    inventoryHand=bag.cursor==Bag::Pole?hand:-1;
}
bool allowItem(int id){
    if(bag.item==Bag::Empty || bag.item==id || !owns(bag.item))return true;
    bag.close();entry.say(Story::bagBase+Bag::Count+1,2.4f);
    return false;
}
void putAway(int id){if(bag.item==id)bag.item=Bag::Empty;}
void selectItem(int hand){
    int id=bag.cursor;
    bag.close();bag.hand=hand;bag.blockUse=bag.justSelected=true;
    inventoryHand=-1;
    bag.item=owns(id)?id:Bag::Empty;
    if(id==Bag::Pole){bag.item=Bag::Empty;return;}
    if(id==Bag::Apple){entry.hand=hand;bag.appleAway=false;}
    if(id==Bag::IronKey && !door[1])entry.say(Bag::KeyHelp,5);
    if(id==Bag::Reply)story.cue(Story::Reply,true);
    if(id==Bag::Letter)story.cue(Story::Letter,true);
    if(id==Bag::Invite)story.cue(Story::Invitation,true);
    if(id==Bag::Confession)story.cue(Story::Confession,true);
    if(id==Bag::DancePlan)entry.say(78,5);
    if(bag.pose.tracked)entry.play(Entry::Wood,{bag.pose.x,bag.pose.z});
}
int shownItem()const{
    int id=bag.open()?bag.cursor:bag.item;
    return owns(id)?id:Bag::Empty;
}

int shownHand()const{return bag.open()?bag.present:bag.hand;}
float handCurl(int hand,float squeeze)const{
    return hand==shownHand() && Bag::key(shownItem())?.86f:squeeze;
}
// Right, up and forward are taken from the same tracked pose as the glove.
// A desktop pointer has no roll. Reconstruct its orthogonal axis in that case.
struct ItemFrame {
    XYZ origin,right,up,forward;
    XYZ vector(float x,float y,float z)const{return right*x+up*y-forward*z;}
};
ItemFrame itemFrame()const{
    const auto& h=bag.pose;
    XYZ forward=XYZ{h.dx,h.dy,h.dz}.unit();
    XYZ right=XYZ{h.rx,h.ry,h.rz}.unit();
    if(right.length()<.8f)right=XYZ{-forward.z,0,forward.x}.unit();
    if(right.length()<.8f)right={1,0,0};
    XYZ up={right.y*forward.z-right.z*forward.y,right.z*forward.x-right.x*forward.z,
            right.x*forward.y-right.y*forward.x};
    XYZ palm={h.x,h.y,h.z};
    if(Bag::key(shownItem())){
        // Seat the centre of the bow between index finger and thumb.
        float scale=active==Emma?.91f:1.f;
        XYZ pinch=palm+(right*(shownHand()?-.029f:.029f)+up*.013f+forward*.053f)*scale;
        XYZ axis=forward*.939693f+up*.342020f;
        return {pinch+axis*.126f,right,axis*(-1.f),up*.939693f-forward*.342020f};
    }
    return {palm+forward*.075f+up*(bag.open()?.123f:.036f),right,up,forward};
}
