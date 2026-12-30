#include <cassert>
#include <cstdio>
struct Friend {float x,z;};
constexpr Friend friends[]={{-.21f,23.5f},{1.13f,23.38f}};
#include "../Quest/bridge.h"
int main(){
    using V=BridgePuzzle::XYZ;
    Solids<V> glass;
    int counts[29]={};
    char unused[28]={};
    glass.load(unused,0,unused,counts);
    assert(glass.faces.size()==222);
    // Closed panes must stop the picker from either side. The throwing
    // window has no glass anywhere within the stone targeting rectangle.
    assert(glass.hit({3.65f,1.35f,9.6f},{3.65f,1.35f,10.6f},.03f));
    assert(glass.hit({3.65f,1.35f,10.6f},{3.65f,1.35f,9.6f},.03f));
    for(float x:{-3.85f,-3.65f,-3.45f})
        assert(!glass.hit({x,1.35f,10.6f},{x,1.35f,9.6f},.035f));
    puts("111 panes loaded. Gatehouse solid both ways, brake window open.");
}
