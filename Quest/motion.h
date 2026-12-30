#pragma once
#include <cmath>
#include <algorithm>

// Joint matrices in OpenGL column order. All coordinates in metres.
namespace motion {
struct V {
    float x,y,z;
    V operator+(V v)const{return {x+v.x,y+v.y,z+v.z};}
    V operator-(V v)const{return {x-v.x,y-v.y,z-v.z};}
    V operator*(float f)const{return {x*f,y*f,z*f};}
    float length()const{return sqrtf(x*x+y*y+z*z);}
    V unit()const{return *this*(1/std::max(.00001f,length()));}
    V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
inline V mix(V a,V b,float t){return a+(b-a)*t;}
inline float ground(float x,float z){return -.018f-.235f*std::max(0.f,hypotf(x,z)-22);}
struct Pose {
    float bone[14][16]{};
    float blink=0,voice=0;
    void put(int i,V p,V x,V y,V z){
        float a[]={x.x,x.y,x.z,0,y.x,y.y,y.z,0,z.x,z.y,z.z,0,p.x,p.y,p.z,1};
        std::copy(a,a+16,bone[i]);
    }
    void limb(int i,V p,V end,V ref,float length,float scale){
        V d=p-end,y=d.unit(),x=y.cross(ref).unit();
        if(x.length()<.1f)x=y.cross({1,0,0}).unit();
        put(i,p,x*scale,d*(1/length),x.cross(y)*scale);
    }
    void chain(int i,V a,V b,V pole,V ref,float l,float r,float scale){
        V d=b-a,u=d.unit(),perp=u.cross(pole).cross(u).unit();
        float t=std::min(d.length(),(l+r)*scale-.001f);
        float h=(t*t+(l*l-r*r)*scale*scale)/(2*std::max(t,.01f));
        V joint=a+u*h+perp*sqrtf(std::max(.00001f,l*l*scale*scale-h*h));
        limb(i,a,joint,ref,l,scale);
        limb(i+1,joint,b,ref,r,scale);
    }
    void solve(const BridgePuzzle& puzzle,int id,V eye,float time,float talk){
        auto& m=puzzle.people[id];
        float s=puzzle.scaleOf(id),side=puzzle.lane(id);
        bool lifting=puzzle.atGate(id);
        float crawl=puzzle.role(id)==BridgePuzzle::Emma?puzzle.crouch:0.f;
        float phase=m.stride,walk=m.walk,hold=m.hold;
        float breath=sinf(time*2.35f+id*1.7f);
        float sway=.013f*sinf(time*1.49f+id)+.019f*walk*sinf(phase);
        V right={cosf(m.yaw),0,-sinf(m.yaw)},up={0,1,0},front={sinf(m.yaw),0,cosf(m.yaw)};
        V base={m.p.x,ground(m.p.x,m.p.z)+puzzle.actorFloor(puzzle.role(id)),m.p.z};
        V root=base+up*((.899f+.004f*breath-.028f*walk*fabsf(cosf(phase))-.049f*hold)*s)+right*sway;
        float lean=.038f+.066f*walk+hold*(.21f-.13f*puzzle.progress);
        if(!lifting)lean+=hold*.11f*puzzle.follow();
        if(lifting){
            float squat=hold*(1-puzzle.gateHeight()/.98f);
            root.y-=.245f*squat;
            lean=.04f+.065f*walk+.035f*hold+.42f*squat;
        }
        // Keep Emma down when control changes under the portcullis.
        root=root-up*(.59f*crawl)-front*(.29f*crawl);
        lean+=1.36f*crawl;
        V spine=up*cosf(lean)+front*sinf(lean),chest=right.cross(spine);
        put(0,root,right*s,spine*s,chest*s);
        V head=root+(spine*.605f+chest*.021f)*s;
        V gaze=eye-head;
        float yaw=m.yaw+(m.look+.021f*sinf(.91f*time+id*2.7f))*(1-walk)*(1-hold);
        float pitch=std::clamp(atan2f(gaze.y,hypotf(gaze.x,gaze.z)),-.28f,.14f)*(1-walk)*(1-hold)
                    +std::clamp((puzzle.onShaft(17.36f).y-1.42f)*.85f,-.35f,.2f)*hold+.021f*breath-.042f*talk;
        V hx={cosf(yaw),0,-sinf(yaw)},hz={sinf(yaw)*cosf(pitch),sinf(pitch),cosf(yaw)*cosf(pitch)};
        put(1,head,hx*s,hz.cross(hx)*s,hz*s);
        blink=std::max(0.f,1-fabsf(fmodf(time+1.24f*id,3.83f+.37f*id)-2.15f)*12);
        voice=id?0:talk;
        for(int k=0;k<2;k++){
            int i=2+6*k;
            float w=k?1.f:-1.f;
            float a=phase+3.14159265f*k;
            float step=asinf(sinf(a))*.182f*walk;
            float lift=.107f*std::max(0.f,cosf(a))*walk;
            V ankle=base+right*(w*.104f*s)+front*(step+.062f*w*hold);
            ankle.y=ground(ankle.x,ankle.z)+puzzle.actorFloor(puzzle.role(id))+.11f*s+lift;
            ankle=ankle-front*(.85f*crawl);
            V hip=root+right*(w*.087f*s);
            chain(i+3,hip,ankle,front,front,.409f,.402f,s);
            put(i+5,ankle,right*s,up*s,front*s);
            V shoulder=root+(spine*.399f+right*(w*.19f))*s;
            V wrist=shoulder+(right*(w*(.073f+.046f*(puzzle.role(id)==BridgePuzzle::Emma)))-up*.533f+front*(.07f-step*.85f))*s;
            // Each hand uses its own station along the pole, shared with picker().
            float z=puzzle.helperZ(id)+side*.13f+side*w*.17f;
            auto station=puzzle.onShaft(z);
            V grip={station.x,station.y,z};
            V target=grip+up*.068f+V{side*.032f,0,0};
            if(lifting)target={side*.805f-w*.18f,.659f+puzzle.gateHeight(),10.095f};
            wrist=mix(wrist,target,hold);
            wrist=mix(wrist,base+front*.46f+right*(w*.21f)+up*.09f,crawl);
            if(puzzle.dive.riding() && puzzle.role(id)!=puzzle.dive.diver){
                bool pump=puzzle.role(id)==puzzle.dive.pump();
                float stroke=.5f-.5f*cosf(puzzle.dive.beat*4.553f);
                wrist=base+front*(pump?.45f:.54f)+right*(w*.14f)+up*(pump?1.29f-.31f*stroke:1.17f);
            }
            chain(i,shoulder,wrist,front*(-1)+right*(w*.5f),front,.303f,.265f,s);
            float angle=lifting?hold*1.52f:0;
            put(i+2,wrist,right*s,(up*cosf(angle)-front*sinf(angle))*s,
                (front*cosf(angle)+up*sinf(angle))*s);
        }
    }
};
}

