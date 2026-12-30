// Transform existing meshes rather than creating duplicate actors.
static void place(Vertex& v,float x,float z,float X,float Z,float c,float s){
    float a=v.x-x,d=v.z-z;
    v.x=X+c*a+s*d;v.z=Z+c*d-s*a;
    float nx=decode(v.normal[0]),nz=decode(v.normal[2]);
    v.normal[0]=encode(c*nx+s*nz);v.normal[2]=encode(c*nz-s*nx);
}
static void guardPose(Part& p,const BridgePuzzle::Entry& e){
    if(e.keeper<=0)return;
    const float t=e.keeper,rise=ease(t),travel=std::max(0.f,t-1);
    auto pos=e.guard(t),delta=e.guard(t+.16f)-e.guard(t-.16f);
    bool returning=e.fruit==BridgePuzzle::Entry::Returning;
    float angle=hypotf(delta.x,delta.z)>.001f?atan2f(-delta.x,-delta.z):0;
    if(returning)angle+=3.141593f*ease((t-1.08f)/.63f);
    float c=cosf(angle),s=sinf(angle);
    // Transfer weight over the boots before straightening the knees.
    float transfer=ease(t*1.6f),lean=.13f*transfer*(1-ease((t-.52f)/.58f));
    pos.z-=.34f*transfer*(1-ease(travel/.98f));
    float moving=ease(travel/.47f)*ease((18.55f-t)/.52f);
    float phase=travel*4.58f,beat=cosf(phase),swing=sinf(phase);
    float bob=.024f*moving*swing*swing;
    float lift=.343f*rise+bob;
    bool legs=p.name=="liveLegs0",hem=p.name=="liveHem0";
    bool apple=p.name=="liveAppleArm0",hand=p.name=="liveFreeHand0";
    bool sleeve=p.name=="liveSleeve0",arm=apple || hand || sleeve || p.name=="liveFreeArm0";
    // Linear support phase cancels the forward travel at the planted sole.
    float support=1.57079633f-acosf(std::clamp(beat,-1.f,1.f));
    for(unsigned j=0;j<p.range.count;++j){
        auto& v=p.current[j];
        const auto& src=p.source[j];
        if(p.name!="liveHead0")std::memcpy(v.normal,src.normal,sizeof(v.normal));
        float a=src.x-4.55f,h=src.y,d=8.48f-src.z,side=copysignf(1,a);
        auto pitch=[&](float radians,float y,float z){
            float co=cosf(radians),si=sinf(radians),u=v.y-y,w=v.z-z;
            v.y=y+co*u-si*w;v.z=z+si*u+co*w;
            u=decode(v.normal[1]);w=decode(v.normal[2]);
            v.normal[1]=encode(co*u-si*w);v.normal[2]=encode(si*u+co*w);
        };
        if(legs){
            // The seated trouser tube has transverse rings at hip and knee.
            // Reorient those sections as a unit, keeping their full thickness.
            float x=fabsf(a)-.148f,y=h-.534f,z=d-.383f;
            bool hip=d<.13f,knee=fabsf(x*x+y*y+z*z-.101f*.101f)<.00001f && h>.42f;
            if(hip || knee){
                float pivot=hip?.553f:.534f;
                pitch(-rise*(hip?1.52f:1.294f),pivot,hip?8.48f:8.097f);
                v.z+=rise*(hip?0:.345f);
                v.y+=rise*(hip?.343f:-.014f);
            }else{
                v.z+=rise*(.403f-.038f*ease((h-.15f)/.29f));
            }
            float ankle=1-ease((h-.14f)/.32f),upper=hip?1.f:0.f;
            float air=std::max(0.f,side*swing)*moving;
            float stride=side*moving*(returning?-1.f:1.f)*
                (side*swing>0?.343f*beat:support/4.58f);
            v.x-=side*rise*(hip?.034f:knee?.048f:.06f);
            // The very top of the breeches sits inside the folded tunic.
            if(hip){
                v.x-=.22f*rise*(a-side*.119f);
                v.z-=.18f*rise*(v.z-8.48f);
            }
            v.z+=(1-upper)*(stride*(.45f+.55f*ankle)-.111f*air*(1-ankle));
            v.y+=upper*bob+(1-upper)*(.092f*air*(.55f+.45f*ankle)+.042f*moving*beat*beat*(1-ankle));
            v.z+=(.403f*rise-.34f*transfer)*(upper-1)*(1-ease(travel/.4f));
        }else{
            if(hem){
                // Let the tunic and the hanging belt end fall off the lap.
                float drape=rise*ease((.68f-h)/.07f);
                float center=.109f+.043f*ease((.61f-h)/.09f);
                v.z+=drape*(d-.025f-(d-center)*.61f);
                v.y-=drape*(.063f+.018f*ease((.6f-h)/.11f));
                v.x-=a*.024f*drape;
                v.z+=drape*a*.39f*beat*moving*(returning?-1.f:1.f);
            }
            if(arm){
                if(!sleeve){
                    if(hand)pitch(.98f*rise,.719f,8.227f);
                    if(!apple)v.x+=.035f*rise*ease((d-.18f)/.073f);
                    pitch(-rise*(apple?1.98f:1.07f),.735f,8.375f);
                    if(apple){
                        // Unfold the forearm about the elbow without stretching the hand.
                        float ca=cosf(.53f*rise),sa=sinf(.53f*rise);
                        float u=v.x-4.289f,w=v.y-.735f;
                        v.x=4.289f+ca*u+sa*w;v.y=.735f-sa*u+ca*w;
                        u=decode(v.normal[0]);w=decode(v.normal[1]);
                        v.normal[0]=encode(ca*u+sa*w);v.normal[1]=encode(-sa*u+ca*w);
                    }
                }
                // The apple slice crosses the centre line but belongs to one hand.
                pitch((apple?-1.f:side)*.31f*beat*moving*(returning?-1.f:1.f),.935f,8.424f);
            }
            v.y+=lift;
            v.z-=lean*ease((h-.47f)/.56f);
        }
        v.x+=.024f*moving*swing*ease((h-.10f)/.44f);
        place(v,4.55f,8.48f,pos.x,pos.z,c,s);
    }
}
static void ponyPose(Part& p,const BridgePuzzle& b){
    auto& e=b.entry;
    auto& rig=b.dive;
    if(p.name.back()!='0' || (e.pony<=0 && !rig.horse))return;
    auto pos=e.horse(e.pony);
    float angle=BridgePuzzle::Entry::exitYaw(e.pony)+1.570796f*ease((e.pony-7.5f)/2.8f),c=cosf(angle),s=sinf(angle);
    float dip=ease((e.pony-8.94f)/1.35f);
    if(rig.horse){
        pos=rig.pony();
        angle=BridgePuzzle::Entry::exitYaw(rig.horse-.68f)-.61f*ease((rig.horse-4.1f)/.8f)-.961f*ease((rig.horse-6.7f)/1.69f);
        c=cosf(angle);s=sinf(angle);dip=0;
    }
    bool body=p.name=="horseBody0";
    for(auto& v:p.current){
        float front=std::clamp((8-v.x)*1.1f,0.f,1.f);
        if(body && v.y<1.12f){
            float step=sinf((rig.horse?rig.horse+rig.depth*.52f:e.pony)*5.7f)*(v.z< layout::horseZ?1:-1)*(v.x<8.38f?-1:1);
            float weight=(1-dip)*ease(1-v.y/1.12f);
            v.x+=.194f*step*weight;v.y+=.087f*std::max(0.f,step)*weight;
        }
        v.y-=dip*front*.47f;
        place(v,8.38f,layout::horseZ,pos.x,pos.z,c,s);
    }
}
static bool entryPose(Part& p,const BridgePuzzle& b,float time){
    using E=BridgePuzzle::Entry;
    auto& e=b.entry;
    auto& n=p.name;
    auto c=p.range.center;
    float angle=0,dx=0,dy=0,dz=0,bend=0;
    bool tilt=n=="questTilt",rope=n=="questCable",branch=n.find("questBranch")==0;
    auto& f=b.feast;
    int index=n.back()-'0';
    auto& d=b.dive;
    float offset=d.riding()?(d.diver==BridgePuzzle::Emma?1.47f:1.62f)-d.depth:1.19f;
    if(n.find("questBag")==0){
        int id=10*(n[n.size()-2]-'0')+index;
        const auto& h=b.bag.pose;
        bool show=h.tracked && b.shownItem()==id;
        if(!show && p.last==0)return false;
        p.last=show?1.f:0.f;
        auto frame=b.itemFrame();
        auto orient=[&](float x,float y,float z){return frame.vector(x,y,z);};
        auto origin=frame.origin;
        for(unsigned j=0;j<p.range.count;++j){
            auto& v=p.current[j];v=p.source[j];
            if(!show)continue;
            auto at=origin+orient(v.x,v.y+40.f,v.z);
            v.x=at.x;v.y=at.y;v.z=at.z;
            auto m=orient(decode(v.normal[0]),decode(v.normal[1]),decode(v.normal[2]));
            v.normal[0]=encode(m.x);v.normal[1]=encode(m.y);v.normal[2]=encode(m.z);
        }
        return true;
    }
    if(n=="questDiveBell" || n.find("questDiveScale")==0){
        if(!d.bell){dx=7.18f;dy=6.01f;dz=5.08f;angle=3.141593f;}
        else if(d.pumps && !d.rig && !d.trial){dx=8.88f;dy=.66f;dz=1.98f;}
        else if(d.rig || d.bob){dy=offset-2.15f*sinf(d.bob*1.04719755f);dz=.12f;angle=0;}
        else if(d.trial){dx=-1.05f;dy=.33f;dz=.84f;}
        else dy=-15;
        if((n!="questDiveBell" && index>=d.pumps) || b.shownItem()==BridgePuzzle::Bag::Bell)dy=-16;
    }else if(n=="questDivePump")bend=d.riding()?(.5f-.5f*cosf(d.beat*4.553f))*.53f:0;
    else if(n=="questDiveKey"){
        if(!d.search || b.dungeonKey)dy=-15;
        else if(d.search>=1){dz=.023f+.006f*sinf(3*time);angle=d.search>=3?1.57f:0;}
    }else if(n=="questDiveSilt")dy=d.silt>0?.16f*(1.2f-d.silt):-15;
    else if(n=="questDivePrize"){
        if(b.dungeonKey && d.rig && !d.riding() && b.shownItem()!=BridgePuzzle::Bag::DungeonKey){dx=.33f;dy=.94f;dz=.60f;}
        else dy=-15;
    }
    else if(n=="questDiveStand")dy=d.pumps && !d.trial?0:-15;
    else if(n=="questDiveHose")dy=d.hose?-15:0;
    else if(n=="questDiveWeight"){
        if(d.rig){dx=-c[0];dy=.13f-d.depth;dz=.14f-c[2];}
        else if(d.weight)dy=-15;
    }else if(n=="questDiveHarness")dy=d.harness?-15:0;
    else if(n=="questDiveTack"){
        auto pos=d.pony();dx=pos.x;dz=pos.z;dy=d.horse?0:-15;
    }else if(n=="questDiveDraw"){dy=d.rig?0:-15;bend=d.depth*.52f;}
    else if(n=="questDiveAir"){dy=d.trial?0:-15;bend=d.rig?offset-1:0;}
    else if(n=="questDiveSeat")dy=d.rig?-d.depth:-15;
    else if(n=="questDiveLine")bend=d.rig?d.depth:d.rope;
    else if(n=="questDiveCrank")angle=(d.rig?d.depth:d.rope)*8.8f;
    else if(n=="questDiveWater")dy=(d.full || (d.bucket==2 && d.rope<1.86f)) && !d.rig?-d.rope:-15;
    else if(n.find("questToast")==0){
        if(b.story.seat==index+(n[10]=='B'?10:0)){
            float lift=ease((3-b.story.toast)*2)*ease(b.story.toast*2);
            dy=.19f*lift;dz=.095f*lift;
        }
    }
    else if(n=="questInk"){
        float push=sinf(1.74533f*b.story.ink);
        dx=-.36f*push;dz=.14f*push;
    }else if(n=="questCrates"){
        if(f.lift>=3){float t=ease((1.5f-b.story.shelf)*1.61f);dx=t*.59f;dy=t>=1?-14:.077f*t;}
    }else if(n=="questLoopHook")dy=b.story.hook>0?-.69f*ease(1.6f-b.story.hook):-14;
    else if(n=="questCrust"){
        if(f.lift==9)dy=-(4-f.winch)*.68f;
        else if(f.lift==11)dy=-f.winch*1.36f;
        else if(f.lift==12 && !f.swallow)dx=-.19f;
        else dy=-14;
    }else if(n=="questShelf")bend=f.lift>=3?1-ease(b.story.shelf):0;
    else if(n=="questLoop")dy=f.lift>=4?-.69f*ease(1.6f-b.story.hook):0;
    else if(n=="questSplice")dy=f.lift>=5?0:-14;
    else if(n=="questTray")dy=f.lift<5 || f.lift==10?-14:f.lift==9?-(4-f.winch)*.68f:-f.winch*1.36f;
    else if(n=="questLetter")dy=(f.lift==6 && b.shownItem()!=BridgePuzzle::Bag::Letter) || (f.lift==12 && !f.swallow && b.shownItem()!=BridgePuzzle::Bag::Reply)?0:-14;
    else if(n=="questCord")dy=f.cord?-14:0;
    else if(n=="questGuest")dy=f.table?0:-14;
    else if(n=="questFlag")dy=f.cloth>=2?0:-14;
    else if(n=="questLatchDress")dx=f.foot?.78f:(f.unlatched || (b.story.wardrobe>0 && b.story.wardrobe<2.35f))?.245f:0;
    else if(n=="questDressFoot"){
        if(f.foot){
            if(!b.story.foot)dy=-14;
            else {float t=std::min(1.f,(2-b.story.foot)*2);dy=-1.145f*t*t;dx=.24f*t;dz=-.4f*t;}
        }else dx=f.unlatched?.245f:0;
    }
    else if(n.find("questHem")==0)dy=f.stitch>index?0:-14;
    else if(n.find("questStep")==0)dy=f.dance>index?-.01f:0;
    else if(n=="questBird")dy=f.rose?0:-14;
    else if(n=="questInvite")dy=(f.dance<5 || f.invitation)?-14:0;
    else if(n=="questFan")bend=f.dance==5?1:0;
    else if(n=="questBook")dy=f.writing?0:-14;
    else if(n.find("questCup")==0){
        if(f.placed&(1<<index)){
            dx=-8-c[0];dy=6.416f-c[1];dz=.7f-index*.8f-c[2];
            if(f.water>=5)dy=-14;
        }else if(f.cups&(1<<index))dy=-14;
    }else if(n.find("questPin")==0)dy=f.sealed?((f.placed&(1<<index))?-.039f:0):-14;
    else if(n.find("questWater")==0){
        dy=(f.filled&(1<<index)) && f.water<5?0:-14;
        if(index==2 && dy==0)dy-=.116f*(1-f.waterTime*.5f);
    }else if(n=="questFlap")dy=f.placed==7?.024f:-14;
    else if(n=="questCylinder")dy=f.cylinder?0:-14;
    else if(tilt)bend=e.skew;
    else if(rope)bend=e.brake?.24f*ease(e.brakeTravel())*(1-b.lowering()):-.025f*sinf(e.jerk*20);
    else if(branch)bend=index==e.limb?e.branch:0;
    else if(n=="questBrake")angle=e.brake?-1.13f*ease(e.brakeTravel()):.21f*sinf(e.jerk*19);
    else if(n=="questBucket"){
        angle=e.knock*.19f*sinf(e.knock*10);
        if(d.rig){dx=-.81f;dy=-.605f;dz=.94f;}
        else {dy=-d.rope;if(d.bucket==1)angle=.38f*ease((d.rope-1.6f)/.4f);}
    }
    else if(n=="questPen" || n=="questLatch"){
        float yaw=E::gateAngle(e.pen);
        float slide=n=="questLatch"?.14f*ease(e.pen/.18f):0.f;
        if(p.last==yaw+slide)return false;
        p.last=yaw+slide;
        float co=cosf(yaw),si=sinf(yaw);
        for(unsigned j=0;j<p.range.count;j++){
            auto& v=p.current[j];v=p.source[j];v.x+=slide;
            place(v,c[0],c[2],c[0],c[2],co,si);
        }
        return true;
    }
    else if(n=="questParing"){
        float f=ease((b.story.doorBeat-2.35f)/.92f);
        dx=.205f*f;dy=.062f*f;dz=-.062f*f;
    }
    else if(n=="questHalter"){
        if(e.keeper>14.1f){
            auto pos=e.guard(e.keeper);dx=pos.x+.29f-c[0];dy=-.15f;dz=pos.z-c[2];
        }
    }else if(n=="questStone"){
        if(e.stone!=-1 || e.brake){dx=e.rock.x-c[0];dy=e.rock.y-c[1];dz=e.rock.z-c[2];}
    }else if(n.find("questFruit")==0){
        int apple=n.back()>='A'?10+n.back()-'A':index;
        if(apple!=e.limb)dy=0;
        else if(e.fruit<=E::Branch)dy=-b.branchDrop()*e.branch;
        else if(e.fruit<=E::Following){
            auto loc=e.palm;
            if(b.bag.appleAway)loc={0,-40,0};
            if(b.shownItem()==BridgePuzzle::Bag::Apple && b.bag.open() && b.bag.pose.tracked){
                auto& h=b.bag.pose;loc={h.x,h.y+.12f,h.z};
            }
            if(e.owner!=b.active){
                auto friendPos=b.companion(b.slotFor(e.owner));
                loc={friendPos.x+.22f,BridgePuzzle::floorAt(friendPos)+.87f,friendPos.z};
            }
            dx=loc.x-c[0];dy=loc.y+.048f-c[1];dz=loc.z-c[2];
        }else{dx=.16f-c[0];dy=(e.fruit==E::Bait?.82f:-8.f)-c[1];dz=.106f-c[2];}
    }else if(n.find("tin")==0 || n.find("lid")==0){
        int id=n.back()-'0';
        if(b.story.doorBeat>1.29f && b.story.doorBeat<1.81f)
            dz=.013f*sinf((1.81f-b.story.doorBeat)*36);
        // opened records searched tins, never a permanent lid displacement.
        if(n[0]=='l' && id==e.lid && e.lidTime>0)
            dy=.112f*sinf(3.14159265f*e.lidTime/.86f);
        if(id==e.can && (b.watch.tinOwner<0 || b.watch.tinOwner==b.active)){
            dx=.27f;dy=.15f;dz=0;
            if(hypotf(e.grip.x-c[0],e.grip.z-c[2])<1.38f && e.grip.y>.55f){
                dx=e.grip.x-c[0];dy=e.grip.y+.115f-1.35f;dz=e.grip.z-c[2];
            }
            dy+=.045f*sinf(e.shake*38);dz+=.03f*sinf(e.shake*32);
        }
    }else return false;
    float token=dx+dy*1.72f+dz*2.51f+angle+bend;
    if(p.last==token)return false;
    p.last=token;
    float cs=cosf(angle),sn=sinf(angle);
    for(unsigned j=0;j<p.range.count;j++){
        auto& v=p.current[j];v=p.source[j];
        if((n=="questDiveBell" || n.find("questDiveScale")==0) && d.bell){
            if(d.pumps && !d.trial)place(v,0,0,0,0,0,1);
            else if((d.rig && !d.riding()) || d.bob)place(v,0,0,0,0,-1,0);
        }
        if(n=="questDiveLine" && v.y<1.38f)v.y-=bend;
        if(n=="questDiveDraw" && v.z<-2)v.z+=bend;
        if(n=="questDiveAir" && v.x<.34f)v.y+=bend;
        if(n=="questDivePump" && v.y>.63f)v.y-=bend*(v.y-.63f);
        if(n=="questShelf" && bend)place(v,-9.6f,.49f,-9.6f,.49f,cosf(bend*1.570796f),-sinf(bend*1.570796f));
        if(tilt)v.y+=.047f*(fabsf(bend)+bend*v.x/1.5f);
        if(n=="questFan" && bend){
            float x=v.x-c[0],y=v.y-c[1];
            v.x=c[0]+y;v.y=c[1]-x;
        }
        if(rope)v.y-=bend*4*v.z*(1-v.z);
        if(branch && bend>0)v.y-=b.branchDrop()*bend*ease(hypotf(v.x-22,v.z-21)/1.28f);
        if(angle){
            float h=v.y-c[1],d=v.z-c[2];
            v.y=c[1]+h*cs-d*sn;v.z=c[2]+d*cs+h*sn;
            float y=decode(v.normal[1]),z=decode(v.normal[2]);
            v.normal[1]=encode(y*cs-z*sn);v.normal[2]=encode(z*cs+y*sn);
        }
        v.x+=dx;v.y+=dy;v.z+=dz;
    }
    return true;
}