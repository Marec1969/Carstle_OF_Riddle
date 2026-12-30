#pragma once
#include "bridge.h"

// Each leg takes a turn. The planted shoe keeps its world transform until
// the opposite shoe lands. All waypoints are on the current room's floor.
struct ResidentWalk {
    struct Step { Point pos; float yaw=0; };
    Step root,from,to,foot[2],takeoff,landing;
    int waypoint=0, swing=0, remaining=0;
    float phase=0, pause=6.4f, duration=0, rise=0, bob=0, shift=0, swingArm=0;
    bool turning=false, closing=false;
    static float blend(float t){return t*t*(3-2*t);}
    static float angle(float a){return atan2f(sinf(a),cosf(a));}
    static Step mix(Step a,Step b,float t){
        return {{a.pos.x+(b.pos.x-a.pos.x)*t,a.pos.z+(b.pos.z-a.pos.z)*t},a.yaw+angle(b.yaw-a.yaw)*t};
    }
    void advance(int id,float dt,Point player,float facing){
        static constexpr Point ballroom[]={{-1.06f,-1.62f},{-4.25f,-1.62f},{-1.06f,-1.62f},{0,0}};
        static constexpr Point laboratory[]={{-.96f,.03f},{-.96f,-2.62f},{-.96f,.03f},{0,0}};
        const Point goal=(id==1?ballroom:laboratory)[waypoint];
        if(pause>0){pause-=dt;return;}
        if(duration==0){
            Point d=goal-root.pos;
            float distance=hypotf(d.x,d.z);
            float diff=angle(atan2f(d.x,d.z)-facing-root.yaw);
            if(!remaining && !closing){
                turning=fabsf(diff)>.01f;
                remaining=turning?int(ceilf(fabsf(diff)/.49f)):int(ceilf(distance/(id==1?.26f:.34f)));
                if(remaining==0)return;
            }
            // Yield before committing a step, never freeze with a raised foot.
            if(!turning && !closing){
                Point rel=player-root.pos;
                float ahead=(rel.x*d.x+rel.z*d.z)/distance;
                float lateral=(rel.z*d.x-rel.x*d.z)/distance;
                if(ahead>0 && ahead<1.04f && fabsf(lateral)<.61f){
                    if(hypotf(foot[swing].pos.x-root.pos.x,foot[swing].pos.z-root.pos.z)<.001f)return;
                    // Close the trailing foot before waiting.
                    takeoff=foot[swing];landing=from=to=root;
                    duration=.41f;
                }
            }
            if(closing){
                takeoff=foot[swing];landing=from=to=root;
                duration=turning?.27f:.36f;
            }else if(duration==0){
                from=root;
                to=turning?Step{root.pos,root.yaw+diff/remaining}:mix(root,{goal,root.yaw},1.f/remaining);
                takeoff=foot[swing];
                landing=remaining==1?to:mix(from,to,1.5f);
                duration=turning?.295f:(id==1?.55f:id==3?.51f:.57f);
                --remaining;
            }
        }
        phase=std::min(1.f,phase+dt/duration);
        float s=blend(phase);
        float arc=sinf(3.14159265f*phase);
        bool last=!remaining;
        // First/last steps accelerate and brake, middle steps keep a steady pace.
        float travel=phase;
        if(last)travel+=phase*phase*(1-phase);
        if(takeoff.pos.x==from.pos.x && takeoff.pos.z==from.pos.z)travel-=phase*(1-phase)*(1-phase);
        root=mix(from,to,travel);
        foot[swing]=mix(takeoff,landing,s);
        rise=arc*arc*(turning?.029f:.057f);
        bob=arc*(turning?.006f:.016f);
        shift=(swing?-.022f:.022f)*arc;
        Point span=foot[1].pos-foot[0].pos;
        swingArm=.144f*(span.x*sinf(facing+root.yaw)+span.z*cosf(facing+root.yaw));
        if(phase<1)return;
        root=to;
        foot[swing]=landing;
        swing=1-swing;
        phase=duration=rise=bob=shift=0;
        if(!remaining){
            if(!closing){closing=true;return;}
            closing=false;
            if(turning){turning=false;pause=.12f;}
            else{
                waypoint=(waypoint+1)%4;
                pause=waypoint==0?4.7f:waypoint==2?3.7f:.32f;
            }
        }
    }
};
