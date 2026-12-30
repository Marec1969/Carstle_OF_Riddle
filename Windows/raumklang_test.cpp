#include <cassert>
#include <cstdio>
#include <fstream>
#include <vector>
#include <cmath>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/debug_checkpoint.h"
#include "../Quest/ambience.h"

struct Result {double level,sharp,left,right;};
static Result measure(Ambience& mix,int frames=72000,const int16_t* voice=nullptr,const int16_t* score=nullptr){
    std::vector<int16_t> pcm(frames*2);
    mix.render(pcm.data(),frames,voice,score);
    double l=0,r=0,h=0;
    for(int j=frames/3;j<frames;j++){
        double x=pcm[2*j],y=pcm[2*j+1],dx=x-pcm[2*j-2];
        assert(fabs(x)<32767 && fabs(y)<32767);
        l+=x*x;r+=y*y;h+=dx*dx;
    }
    return {sqrt((l+r)/frames*.75),sqrt(h/(l+1)),sqrt(l/frames),sqrt(r/frames)};
}
int main(){
    setvbuf(stdout,nullptr,_IONBF,0);
    using namespace checkpoint;
    using L=SoundLevels;
    Ambience mix;
    auto read=[](const char* name){
        std::ifstream in(std::string("assets/")+name,std::ios::binary);
        return std::vector<char>(std::istreambuf_iterator<char>(in),{});
    };
    mix.load(read,12345);
    auto& levels=mix.levels;
    auto b=preset(Yard).game;
    auto hear=[&](float x,float z,float yaw=0,bool talking=false){
        mix.listen(x,z,yaw,b,talking);
        return measure(mix);
    };
    levels.set(L::Residents,0);levels.set(L::Puzzles,0);
    auto closed=hear(3.15f,6.14f);
    b.door[0]=.5f;
    auto ajar=hear(3.15f,6.14f);
    b.door[0]=1;
    auto open=hear(3.15f,6.14f);
    printf("R1 door RMS %.1f / %.1f / %.1f, brightness %.3f -> %.3f\n",closed.level,ajar.level,open.level,closed.sharp,open.sharp);
    assert(open.level>ajar.level && ajar.level>closed.level && open.sharp>closed.sharp);
    b=preset(Hearth).game;
    auto a=hear(-4,-8),c=hear(-4,-8,3.14159265f);
    printf("Fire L/R %.1f %.1f -> %.1f %.1f\n",a.left,a.right,c.left,c.right);
    assert(a.right>a.left && c.left>c.right);
    levels.set(L::Environment,0);levels.set(L::Puzzles,9);
    b=preset(Yard).game;
    mix.listen(0,4,0,b,false);
    auto hum=measure(mix,48000*12);
    auto silence=hear(0,4,0,true);
    printf("T4 courtyard %.1f / speech pause %.1f\n",hum.level,silence.level);
    assert(hum.level>20 && silence.level<1);
    mix.listen(0,18,0,b,false);
    assert(measure(mix,48000*13).level>10);
    b=preset(Access).game;
    b.steel[0]=1;
    assert(hear(8,-8).level>1 || measure(mix,48000*12).level>50);
    levels.set(L::Master,0);
    assert(hear(8,-8).level==0);
    levels.set(L::Master,9);levels.set(L::Puzzles,0);
    std::vector<int16_t> probe(144000,1000);
    auto music=measure(mix,72000,nullptr,probe.data());
    auto both=measure(mix,72000,probe.data(),probe.data());
    assert(music.level>990 && both.level<1500 && both.level>1300);
    levels.set(L::Speech,0);levels.set(L::Music,0);
    assert(measure(mix,72000,probe.data(),probe.data()).level==0);
    levels.set(L::Environment,9);
    b=preset(Library).game;
    hear(-7.3f,-1);
    for(int j=0;j<10;j++)mix.listen(-7.3f,-1+j*.1f,0,b,false);
    assert(measure(mix,3400).level>90);
    auto quiet=measure(mix);
    assert(quiet.level<60);
    printf("Library bed RMS %.1f, step, speech priority, buses and mute passed\n",quiet.level);
}