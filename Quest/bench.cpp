// Standalone Quest 2 renderer benchmark. Never presents a view to the wearer.
#define BURG_BENCH
#include <chrono>
#include <cstdio>
#include "main.cpp"

struct Station {const char* name; float x,z,yaw,pitch; BridgePuzzle::Phase phase;};
#ifdef BURG_PARTY_TEST
constexpr Station pathViews[]={
    {"Baum",16,27,-1.15f,-.21f,BridgePuzzle::Search},
    {"Haken",19.85f,26.27f,-1.13f,-.63f,BridgePuzzle::Search},
    {"Griff",19.85f,26.27f,-1.13f,-.32f,BridgePuzzle::Search},
    {"Finn",-.21f,23.5f,-2.61f,-.25f,BridgePuzzle::Search},
    {"Emma",1.13f,23.38f,2.77f,-.25f,BridgePuzzle::Search},
    {"Gatter",.805f,10.55f,1.08f,-.75f,BridgePuzzle::Open}
};
#elif defined(BURG_OSKAR_TEST)
constexpr Station pathViews[]={
    {"Links",.27f,10.26f,-1.98f,0,BridgePuzzle::Open},
    {"Durchblick",1.034f,9.54f,3.0f,0,BridgePuzzle::Open},
    {"Rechts",1.35f,10.26f,1.98f,0,BridgePuzzle::Open},
    {"Heben",.3f,10.24f,-1.8f,0,BridgePuzzle::Open},
    {"Emma",0,11.38f,-.68f,0,BridgePuzzle::Open},
    {"Hof",.4f,8.48f,-2.93f,.1f,BridgePuzzle::Open}
};
#elif defined(BURG_HAND_TEST)
constexpr Station pathViews[]={
    {"Links",0,20,0,-.17f,BridgePuzzle::Search},
    {"Rechts",0,20,0,-.17f,BridgePuzzle::Search},
    {"Faust",0,20,0,-.17f,BridgePuzzle::Search},
    {"Emma",1.56f,23.89f,.7f,-.45f,BridgePuzzle::Search},
    {"Greifen",.11f,17.74f,0,-.79f,BridgePuzzle::Hooked},
    {"Zug",0,17.74f,0,-.42f,BridgePuzzle::Hooked}
};
#elif defined(BURG_PULL_TEST)
constexpr Station pathViews[]={
    {"Einrasten",0,17.74f,0,-.23f,BridgePuzzle::Hooked},
    {"Zug",0,17.74f,0,-.23f,BridgePuzzle::Lowering},
    {"Mitte",0,17.74f,0,-.23f,BridgePuzzle::Lowering},
    {"Halten",0,17.74f,0,-.26f,BridgePuzzle::Lowering},
    {"Seite",2.5f,18.3f,1.22f,-.21f,BridgePuzzle::Lowering},
    {"Loslassen",0,17.74f,0,-.26f,BridgePuzzle::Lowering}
};

#else
constexpr Station pathViews[]={
    {"Start",.46f,26,0,-.17f,BridgePuzzle::Search},
    {"Hof",0,4.7f,.45f,.12f,BridgePuzzle::Open},
    {"Kriechen",0,10.43f,0,0,BridgePuzzle::Open},
    {"Gatter",0,12.6f,0,-.17f,BridgePuzzle::Open},
    {"Ziehen",0,17.74f,0,-.28f,BridgePuzzle::Hooked},
    {"Tor",.18f,11.86f,0,.04f,BridgePuzzle::Open}
};

#endif
int main(){
    using Clock=chrono::steady_clock;
    constexpr int width=1440,height=1584;
    Graphics g;
    g.init(nullptr);
    g.srgb=true;
    GLuint images[2];
    glGenTextures(2,images);
    for(auto image:images){
        glBindTexture(GL_TEXTURE_2D,image);
        glTexStorage2D(GL_TEXTURE_2D,1,GL_SRGB8_ALPHA8,width,height);
    }
    g.setup(width,height);
    if(g.samples!=4 || glGetError())return 2;
    printf("pass,view,frame,ms\n");
    FILE* captures=fopen("views.rgba","wb");
    if(!captures)return 4;
    for(int pass=0;pass<3;pass++)for(int k=0;k<6;k++){
        auto v=pathViews[pass%2?5-k:k];
        g.puzzle=BridgePuzzle{};
#ifdef BURG_PULL_TEST
        g.puzzle.phase=BridgePuzzle::Hooked;
        g.puzzle.handle={.18f,1.14f,17.28f};
        for(int i=0;i<600;i++)g.puzzle.advance(1.f/72,{0,17.74f});
        for(int i=1;i<=55;i++){
            g.puzzle.progress=i/55.f;
            g.puzzle.advance(1.f/72,{0,17.74f});
        }
        g.puzzle.phase=v.phase;
        constexpr float times[]={0,.7f,1.7f,2.44f,2.44f,3.38f};
        BridgePuzzle::Input hands[2]={};
        for(int i=0;i<int(times[pass%2?5-k:k]*72);i++)
            g.puzzle.update({0,17.74f},hands,1.f/72);
#else
        g.puzzle.phase=v.phase;
        g.puzzle.progress=v.phase==BridgePuzzle::Hooked?.6f:0;
        for(int i=0;i<2;++i){
            auto& hand=g.hands[i];
            hand.visible=v.phase==BridgePuzzle::Hooked || v.phase==BridgePuzzle::Search;
            hand.transform={{0,0,0,1},{i?.18f:-.18f,1.14f,17.28f}};
            if(v.phase==BridgePuzzle::Search)hand.transform.position={v.x+(i?.19f:-.19f),motion::ground(v.x,v.z)+1.39f,v.z-.46f};
            hand.curl=i?1:0;
        }
        g.puzzle.handle={.18f,1.14f,17.28f-.48f*g.puzzle.progress};
        g.puzzle.held[1]=true;
        for(int i=0;i<600;i++)g.puzzle.advance(1.f/72,{v.x,v.z});
        if(v.phase==BridgePuzzle::Open && v.z!=11.86f){
            Point player{0,17.74f};
            g.puzzle.cycle(player);
            g.puzzle.cycle(player);
            BridgePuzzle::Input hands[2]={};
            for(int i=0;i<800;i++)g.puzzle.update(player,hands,1.f/72);
            if(!g.puzzle.ready() || g.puzzle.lift<1)return 6;
        }
#endif
#ifdef BURG_HAND_TEST
        int test=pass%2?5-k:k;
        for(int i=0;i<2;++i){
            auto& hand=g.hands[i];
            hand.visible=(test<3 && i==(test==0?0:1)) || (test==4 && i==1);
            if(test<3){
                hand.transform={withYaw({0,0,0,1},i?-1.24f:1.24f),{0,1.58f,19.74f}};
                hand.curl=test==2?1.f:0.f;
            }
        }
#endif
#ifdef BURG_PARTY_TEST
        int test=pass%2?5-k:k;
        for(auto& h:g.hands)h.visible=false;
        if(test==2){
            g.puzzle.held[1]=false;
            g.puzzle.scene=&g.solids;
            BridgePuzzle::Input h[2]={};
            h[1]={true,1,v.z-.003f,v.x+.45f,BridgePuzzle::floorAt({v.x,v.z})+1.08f,.905f,.02f,-.427f};
            g.puzzle.update({v.x,v.z},h,.01f);
            if(!g.puzzle.carrying() || g.puzzle.blocked)return 7;
            g.hands[1].visible=true;
        }
        if(test==3 || test==4){
            Point camera{.46f,26};
            g.puzzle.cycle(camera);
            if(test==4)g.puzzle.cycle(camera);
            BridgePuzzle::Input h[2]={};
            g.puzzle.update(camera,h,.01f);
            v.x=camera.x;v.z=camera.z;
        }
        if(test==5){
            Point camera{0,9.96f};
            g.puzzle.crouch=1;
            g.puzzle.cycle(camera);
            v.x=camera.x;v.z=camera.z;
        }
#endif
        XrQuaternionf q=withYaw({sinf(v.pitch/2),0,0,cosf(v.pitch/2)},v.yaw);
        float y=g.puzzle.active==BridgePuzzle::Emma?(v.z==10.43f?.65f:1.47f):motion::ground(v.x,v.z)+1.62f;
#ifdef BURG_OSKAR_TEST
        int view=pass%2?5-k:k;
        if(view==0 || view==2){g.puzzle.lift=.55f;y=1.39f;}
        if(view==3){g.puzzle.lift=.25f;y=1.18f;}
        if(view==5)y=.73f;
#endif
        for(int f=-12;f<48;f++){
            float time=4+f/72.f;
            float x=v.x+.035f*sinf(f*.075f);
            g.viewer={q,{x,y,v.z}};
            auto start=Clock::now();
            for(int i=0;i<2;++i)g.pose[i].solve(g.puzzle,i,{x,y,v.z},time,0);
            for(int i=0;i<2;++i){
                float shift=i?.032f:-.032f;
                g.draw(images[i],{-.8f,.8f,.83f,-.83f},
                     {x+shift*cosf(v.yaw),y,v.z-shift*sinf(v.yaw)},q,time);
            }
            glFinish();
            double ms=chrono::duration<double,milli>(Clock::now()-start).count();
            if(pass==0 && f==47){
                // Read the resolved image outside the timed interval.
                GLuint fbo;
                glGenFramebuffers(1,&fbo);
                glBindFramebuffer(GL_FRAMEBUFFER,fbo);
                glFramebufferTexture2D(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,GL_TEXTURE_2D,images[0],0);
                vector<unsigned char> pixels(width*height*4);
                glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,pixels.data());
                fwrite(pixels.data(),1,pixels.size(),captures);
                glDeleteFramebuffers(1,&fbo);
            }
            if(glGetError())return 3;
            if(f>=0)printf("%d,%s,%d,%.4f\n",pass,v.name,f,ms);
        }
        fflush(stdout);
    }
    fclose(captures);
}
