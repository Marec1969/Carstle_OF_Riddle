#pragma once
#include <algorithm>
#include <cmath>

// Only the hands are set. The escapement keeps its one-second beat.
struct StudyClock {
    double seconds=16*3600+40*60;
    float beat=0,door=0,weight=0,nextStrike=0;
    bool open=false,key=false,winding=false,ghostHour=false;
    int strikes=0;
    unsigned clicks=0;
    int held=0;
    float repeat=0;
    bool release=false;

    bool twelve()const{return int(seconds/60)%720==0;}
    bool ringing()const{return strikes>0 && strikes<12;}
    bool valid()const{
        return seconds>=0 && seconds<86400 && beat>=0 && beat<2 &&
            door>=0 && door<=1 && weight>=0 && weight<=1 &&
            strikes>=0 && strikes<=12 && nextStrike>=0 && nextStrike<=1.26f &&
            ghostHour==(strikes==12) && (!winding || key);
    }
    void strike(){
        ++strikes;
        weight=(12-strikes)/12.f;
        nextStrike=strikes==12?0.f:1.25f;
        ghostHour=strikes==12;
    }
    void advance(float dt){
        seconds=fmod(seconds+dt,86400.);
        beat=fmodf(beat+dt,2.f);
        door=std::clamp(door+(open?1:-1)*dt*2,0.f,1.f);
        if(winding){
            weight=std::min(1.f,weight+dt*.72f);
            if(weight>=1)winding=false;
        }
        if(ringing()){
            nextStrike-=dt;
            while(ringing() && nextStrike<=0){
                float late=-nextStrike;
                strike();
                if(ringing())nextStrike-=late;
            }
        }
        if(weight>=1 && twelve() && !strikes)strike();
    }
    int interact(bool near,bool use,int direction,bool both,float dt,int hours=0){
        // The trigger sets hours independently. The grip still advances minutes.
        if(hours && !both)direction=hours*60;
        if(!near){
            open=false;held=0;release=false;
            return 0;
        }
        if(!direction && !both){held=0;release=false;}
        if(!open){
            if(use){open=true;release=true;}
            return 36;
        }
        if(door<1 || winding || ringing())release=true;
        else if(!release){
            if(both || (use && !direction)){
                release=true;
                if(!key)++clicks;
                else if(weight==0 && !ghostHour)winding=true;
                else open=false;
            }else if(direction){
                if(held!=direction){held=direction;repeat=0;}
                repeat-=dt;
                if(repeat<=0){
                    bool hour=std::abs(direction)==60;
                    double base=hour?seconds:floor(seconds/60)*60;
                    seconds=fmod(base+direction*60+86400.,86400.);
                    repeat=hour?.32f:.075f;
                    if(!weight)++clicks;
                    if(twelve()){
                        release=true;
                        if(weight>=1 && strikes==0)strike();
                    }
                }
            }
        }
        if(ringing() || ghostHour)return 38+strikes;
        if(winding)return 52;
        if(!key)return 51;
        return weight>=1?38:37;
    }
};
