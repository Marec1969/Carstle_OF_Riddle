#define XR_USE_PLATFORM_ANDROID
#define XR_USE_GRAPHICS_API_OPENGL_ES
#include <android_native_app_glue.h>
#include <android/imagedecoder.h>
#include <android/log.h>
#include <EGL/egl.h>
#include <GLES3/gl3.h>
#include <openxr/openxr.h>
#include <openxr/openxr_platform.h>
#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstring>
#include <stdexcept>
#include <string>

#define LOG(...) __android_log_print(ANDROID_LOG_INFO,"BurgVR",__VA_ARGS__)
#define CHECK(call) do { auto result = (call); if (result < 0) { LOG("%s: %d",#call,(int)result); throw std::runtime_error(#call); } } while(0)
using namespace std;

#include "opening.h"
#include "bridge.h"
#include "motion.h"
#include "rooms.h"
#include "room_animation.h"
#ifdef BURG_DEBUG
#include "debug_checkpoint.h"
#endif

struct Graphics {
    Solids<BridgePuzzle::XYZ> solids;
    BridgePuzzle puzzle;
    RoomAnimation fittings;
    int lever=0;
    bool hadGrip=false,hadBoth=false;
    Point marker{};
    bool targeting=false;
    motion::Pose pose[2];
    float animationTime=0;
    Hand hands[2];
    GLuint hints{}, roadTexture{}, dialogue[BridgePuzzle::Story::pageCount]{};
    XrPosef viewer{};
    bool subtitle=false;
#ifdef BURG_DEBUG
    enum Panel {Menu,Saved,Loaded,Error,Missing,Help};
    GLuint panels[24]{};
    int overlay=-1,selection=0;
#endif
    XrGraphicsBindingOpenGLESAndroidKHR binding{XR_TYPE_GRAPHICS_BINDING_OPENGL_ES_ANDROID_KHR};
    EGLSurface surface{};
    AAssetManager* assets{};
    using AttachMS=void(*)(GLenum,GLenum,GLenum,GLuint,GLint,GLsizei);
    AttachMS attachMS=nullptr;
    int samples=1;
    GLuint world{}, sky{}, shadows{}, framebuffer{}, depth{}, vao{}, vertices{};
    static constexpr int materialCount=29;
    GLuint maps[materialCount]{}, bumps[5]{}, skyTexture{};
    struct Cell {uint32_t count; float x,y,z,r;};
    vector<Cell> cells[materialCount];
    int counts[materialCount]{};
    GLuint elements{}, specialized[materialCount]{};
    GLuint current{};
    struct Params {
        GLint view,projection,eye,time,bridgeAngle,feet,mat,origin,orientation,gait,joints,expression,handedness,curl;
        void init(GLuint id){
            auto loc=[id](const char* key){return glGetUniformLocation(id,key);};
            *this={loc("view"),loc("projection"),loc("eye"),loc("time"),loc("bridgeAngle"),
                   loc("feet"),loc("mat"),loc("origin"),loc("orientation"),loc("gait"),
                   loc("joints[0]"),loc("expression"),loc("handedness"),loc("curl")};
        }
    };
    Params baseParams{},skyParams{},params[materialCount]{};
    const Params* activeParams=&baseParams;
    float cameraMatrix[9]{},projection[4]{};
    XrVector3f cameraEye{};
    float frameTime=0;
    void cameraUniforms(const Params& p){
        glUniformMatrix3fv(p.view,1,GL_FALSE,cameraMatrix);
        glUniform4fv(p.projection,1,projection);
        glUniform3f(p.eye,cameraEye.x,cameraEye.y,cameraEye.z);
        glUniform1f(p.time,frameTime);
    }
    float planes[5][4]{};
    void setFrustum(const float* view,float l,float r,float u,float d,XrVector3f eye){
        float camera[5][3]={{1,0,l},{-1,0,-r},{0,1,d},{0,-1,-u},{0,0,-1}};
        for(int i=0;i<5;i++){
            auto p=planes[i];
            auto v=camera[i];
            float len=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);
            for(int j=0;j<3;j++)
                p[j]=(view[3*j]*v[0]+view[3*j+1]*v[1]+view[3*j+2]*v[2])/len;
            p[3]=-p[0]*eye.x-p[1]*eye.y-p[2]*eye.z;
        }
    }
    bool visible(const Cell& c,int i)const{
        for(auto& p:planes)
            if(c.x*p[0]+c.y*p[1]+c.z*p[2]+p[3]<-c.r)return false;
        if(i==11 && hypotf(c.x-viewer.position.x,c.z-viewer.position.z)>16+c.r)return false;
        return true;
    }
    void batch(int i,int start,bool bake){
        int pending=0;
        auto flush=[&](){
            if(pending)glDrawElements(GL_TRIANGLES,pending,GL_UNSIGNED_INT,
                                     (const void*)(uintptr_t((start-pending)*4)));
            pending=0;
        };
        for(auto& c:cells[i]){
            if(bake || cells[i].size()==1 || visible(c,i))pending+=c.count;
            else flush();
            start+=c.count;
        }
        flush();
    }
    bool srgb{};
    void init(AAssetManager* manager){
        assets=manager;
        auto& b=binding;
        b.display=eglGetDisplay(EGL_DEFAULT_DISPLAY);
        eglInitialize(b.display,nullptr,nullptr);
        EGLint opts[]={EGL_SURFACE_TYPE,EGL_PBUFFER_BIT,EGL_RENDERABLE_TYPE,0x40,
            EGL_RED_SIZE,8,EGL_GREEN_SIZE,8,EGL_BLUE_SIZE,8,EGL_ALPHA_SIZE,8,EGL_SAMPLES,0,EGL_NONE};
        EGLint count=0;
        eglChooseConfig(b.display,opts,&b.config,1,&count);
        EGLint ctx[]={EGL_CONTEXT_CLIENT_VERSION,3,EGL_NONE};
        EGLint dim[]={EGL_WIDTH,16,EGL_HEIGHT,16,EGL_NONE};
        b.context=eglCreateContext(b.display,b.config,EGL_NO_CONTEXT,ctx);
        surface=eglCreatePbufferSurface(b.display,b.config,dim);
        if(!eglMakeCurrent(b.display,surface,surface,b.context))throw runtime_error("EGL");
        LOG("GPU %s",glGetString(GL_RENDERER));
    }
    ~Graphics(){
        if(binding.display){
            eglMakeCurrent(binding.display,EGL_NO_SURFACE,EGL_NO_SURFACE,EGL_NO_CONTEXT);
            eglDestroySurface(binding.display,surface);
            eglDestroyContext(binding.display,binding.context);
            eglTerminate(binding.display);
        }
    }
    vector<char> read(string name){
#ifdef BURG_BENCH
        FILE* input=fopen(("assets/"+name).c_str(),"rb");
        if(!input)throw runtime_error(name);
        fseek(input,0,SEEK_END);
        vector<char> bytes(ftell(input));
        rewind(input);
        auto count=fread(bytes.data(),1,bytes.size(),input);
        fclose(input);
        if(count!=bytes.size())throw runtime_error(name);
        return bytes;
#else
        auto file=AAssetManager_open(assets,name.c_str(),AASSET_MODE_BUFFER);
        if(!file)throw runtime_error(name);
        vector<char> data(AAsset_getLength(file));
        int size=AAsset_read(file,data.data(),data.size());
        AAsset_close(file);
        if(size!=int(data.size()))throw runtime_error(name);
        return data;
#endif
    }
    GLuint texture(string name){
        auto bytes=read(name);
        AImageDecoder* decoder=nullptr;
        CHECK(AImageDecoder_createFromBuffer(bytes.data(),bytes.size(),&decoder));
        auto header=AImageDecoder_getHeaderInfo(decoder);
        int w=AImageDecoderHeaderInfo_getWidth(header),h=AImageDecoderHeaderInfo_getHeight(header);
        CHECK(AImageDecoder_setAndroidBitmapFormat(decoder,ANDROID_BITMAP_FORMAT_RGBA_8888));
        AImageDecoder_setUnpremultipliedRequired(decoder,true);
        vector<char> pixels(w*h*4);
        CHECK(AImageDecoder_decodeImage(decoder,pixels.data(),w*4,pixels.size()));
        AImageDecoder_delete(decoder);
        GLuint id;
        glGenTextures(1,&id);
        glBindTexture(GL_TEXTURE_2D,id);
        glTexImage2D(GL_TEXTURE_2D,0,GL_RGBA8,w,h,0,GL_RGBA,GL_UNSIGNED_BYTE,pixels.data());
        glGenerateMipmap(GL_TEXTURE_2D);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);
        return id;
    }
    GLuint program(string name,int material=-1){
        GLuint id=glCreateProgram();
        for(auto type:{GL_VERTEX_SHADER,GL_FRAGMENT_SHADER}){
            auto code=read(name+(type==GL_VERTEX_SHADER?".vert":".frag"));
            if(material>=0){
                string define="#define FIXED_MATERIAL "+to_string(material)+"\n";
                code.insert(find(code.begin(),code.end(),'\n')+1,define.begin(),define.end());
            }
            code.push_back(0);
            auto text=code.data();
            GLuint shader=glCreateShader(type);
            glShaderSource(shader,1,&text,nullptr);
            glCompileShader(shader);
            GLint ok;
            glGetShaderiv(shader,GL_COMPILE_STATUS,&ok);
            char log[2048]{};
            glGetShaderInfoLog(shader,sizeof(log),nullptr,log);
            if(!ok)throw runtime_error(log);
            glAttachShader(id,shader);
            glDeleteShader(shader);
        }
        glLinkProgram(id);
        GLint ok;
        glGetProgramiv(id,GL_LINK_STATUS,&ok);
        if(!ok){
            char log[2048]{};
            glGetProgramInfoLog(id,sizeof(log),nullptr,log);
            throw runtime_error(log);
        }
        glUseProgram(id);
        glUniform1i(glGetUniformLocation(id,"sky"),2);
        glUniform1i(glGetUniformLocation(id,"shadowMap"),3);
        glUniform1i(glGetUniformLocation(id,"normalMap"),1);
        glUniform1i(glGetUniformLocation(id,"roadMap"),4);
        glUniform1i(glGetUniformLocation(id,"forestMap"),5);
        glUniform1i(glGetUniformLocation(id,"coverage"),samples>1);
        glUniform1i(glGetUniformLocation(id,"srgb"),srgb);
        return id;
    }
    void bind(int unit,GLuint id){
        glActiveTexture(GL_TEXTURE0+unit);
        glBindTexture(GL_TEXTURE_2D,id);
    }
    void transform(XrVector3f origin,XrQuaternionf rotation){
        glUniform3f(activeParams->origin,origin.x,origin.y,origin.z);
        glUniform4f(activeParams->orientation,rotation.x,rotation.y,rotation.z,rotation.w);
    }
    void picker(){
        XrVector3f tip{};
        float yaw=0,tilt=0;
        if(puzzle.stored){
            auto& hand=hands[puzzle.inventoryHand];
            auto p=hand.transform.position;
            p.y+=.105f;
            transform(p,hand.transform.orientation);
            return;
        }
        if(puzzle.phase==BridgePuzzle::Search){
            auto p=BridgePuzzle::pickerTip;
            tip={p.x,.098f-.235f*(hypotf(p.x,p.z)-22),p.z};
            yaw=BridgePuzzle::pickerAngle;
            Point end=p+Point{0,BridgePuzzle::staffLength}.rotate(yaw);
            tilt=atan2f(BridgePuzzle::floorAt(p)-BridgePuzzle::floorAt(end),BridgePuzzle::staffLength);
            // Lay the crook flat in the grass, then lift it upright when picked up.
            float a=tilt*.5f, k=.70710678f;
            transform(tip,withYaw({k*sinf(a),-k*sinf(a),k*cosf(a),k*cosf(a)},yaw));
            return;
        }else{
            auto p=puzzle.poleFront(),h=puzzle.poleBack();
            tip={p.x,p.y,p.z};
            tilt=atan2f(p.y-h.y,hypotf(h.x-p.x,h.z-p.z));
            yaw=atan2f(h.x-p.x,h.z-p.z);
        }
        transform(tip,withYaw({sinf(tilt/2),0,0,cosf(tilt/2)},yaw));
    }
    void geometry(bool bake){
        float angle=(1.f-puzzle.lowering())*float(M_PI/2);
        glUniform1f(baseParams.bridgeAngle,angle);
        int hint=subtitle && puzzle.roleNotice<=0?-1:int(puzzle.hint);
        bool showText=subtitle || hint>=0;
        GLuint textMap=hint>=0?hints:maps[15];
        float textHeight=subtitle?.53f:.79f;
        if(puzzle.visibleCaption()>=0 && (puzzle.roleNotice<=0 || puzzle.bag.open())){
            showText=true;hint=-1;textHeight=.59f;textMap=dialogue[puzzle.visibleCaption()];
        }
#ifdef BURG_DEBUG
        if(overlay>=0){
            showText=true;
            hint=overlay==Menu?-2-selection%10:-1;
            textMap=panels[overlay==Menu && selection>=10?5+selection/10:overlay];
            textHeight=overlay==Menu?.04f:.53f;
        }
#endif
        glUniform1i(glGetUniformLocation(world,"hint"),hint);
        Point f=puzzle.companion(0),e=puzzle.companion(1);
        glUniform4f(baseParams.feet,f.x,f.z,e.x,e.z);
        glUniform1i(glGetUniformLocation(world,"miniature"),puzzle.stored);
        // Draw opaque geometry before alpha coverage and the subtitle.
        constexpr int order[]={13,14,28,26,27,16,21,22,17,18,19,3,0,1,4,10,6,5,20,7,9,2,12,23,24,25,11,8,15};
        static_assert(sizeof(order)/sizeof(int)==materialCount);
        current=world;
        activeParams=&baseParams;
        int starts[materialCount]={};
        for(int j=1;j<materialCount;j++)starts[j]=starts[j-1]+counts[j-1];
        for(int i:order){
            int start=starts[i];
            int actorIndex=-1;
            if(i==13 || i==14 || i==28){
                actorIndex=puzzle.slotFor(i==28?BridgePuzzle::Oskar:i-13);
                if(actorIndex<0)continue;
            }
            if(bake && (i==9 || i==11 || i==12 || (i>=13 && i!=20)))continue;
            if((i==21 || i==22) && puzzle.phase==BridgePuzzle::Carry && !puzzle.stored && (!hands[puzzle.side].visible || !puzzle.guided))continue;
            if((i==21 || i==22) && puzzle.stored &&
               (puzzle.inventoryHand<0 || !hands[puzzle.inventoryHand].visible))continue;
            if(!bake && (i==13 || i==14 || i==28)){
                auto center=puzzle.companion(actorIndex);
                if(!visible({0,center.x,motion::ground(center.x,center.z)+puzzle.actorFloor(puzzle.role(actorIndex))+.87f,center.z,1.42f},i))continue;
            }
            GLuint id=(!bake && specialized[i])?specialized[i]:world;
            if(id!=current){
                glUseProgram(id);
                current=id;
                activeParams=id==world?&baseParams:&params[i];
                if(id!=world){
                    cameraUniforms(*activeParams);
                    glUniform1f(activeParams->bridgeAngle,angle);
                    glUniform4f(activeParams->feet,f.x,f.z,e.x,e.z);
                }
            }
            if(i==26 || i==27)transform({0,puzzle.gateHeight(),0},{0,0,0,1});
            if(i==25){
                if(!targeting)continue;
                transform({marker.x,motion::ground(marker.x,marker.z)+.065f,marker.z},{0,0,0,1});
            }
            if(i==15 && !showText)continue;
            glUniform1i(activeParams->mat,i);
            bind(0,i==15?textMap:maps[i]);
            if(i==17 || i==18)transform({0,0,12.6f},{-sinf(angle/2),0,0,cosf(angle/2)});
            if(i==21 || i==22)picker();
            bind(1,i==2 || i==7 ? maps[7] : bumps[i==17?4:(i==13 || i==14 || i==28?3:(i<5?i:2))]);
            if(i==13 || i==14 || i==28){
                auto& actor=pose[actorIndex];
                auto& movement=puzzle.people[actorIndex];
                glUniform1f(activeParams->curl,puzzle.atGate(actorIndex)?-movement.hold:movement.hold);
                glUniform2f(activeParams->gait,movement.walk,puzzle.atGate(actorIndex)?0.f:movement.hold);
                glUniformMatrix4fv(activeParams->joints,14,GL_FALSE,actor.bone[0]);
                glUniform2f(activeParams->expression,actor.blink,actor.voice);
            }
            if(i==15){
                // Place text at a common binocular depth just below the line of sight.
                auto q=viewer.orientation;
                float angle=atan2f(2*(q.w*q.y+q.x*q.z),1-2*(q.x*q.x+q.y*q.y));
                auto center=viewer.position;
                center.x-=1.72f*sinf(angle);
                center.z-=1.72f*cosf(angle);
                center.y-=textHeight;
                transform(center,withYaw({0,0,0,1},angle));
                glDepthFunc(GL_ALWAYS);
            }
            bool mask=i==8 || i==11 || i==15;
            if(mask && !bake && samples>1)glEnable(GL_SAMPLE_ALPHA_TO_COVERAGE);
            if(i==16){
                for(int side=0;side<2;side++){
                    auto& hand=hands[side];
                    if(!hand.visible)continue;

                    glUniform1f(activeParams->handedness,(side?1.f:-1.f)*(puzzle.active==BridgePuzzle::Emma?.91f:1.f));
                    bool carrying=puzzle.carrying() && puzzle.side==side;
                    bool gripping=carrying || (puzzle.assisting() && puzzle.side==side && puzzle.held[side]);
                    auto rotation=hand.transform.orientation;
                    if(gripping){
                        auto p=carrying?puzzle.tip:puzzle.anchor();
                        auto h=carrying?puzzle.handle:puzzle.rear();
                        float tilt=atan2f(p.y-h.y,hypotf(h.x-p.x,h.z-p.z));
                        rotation=withYaw({sinf(tilt/2),0,0,cosf(tilt/2)},atan2f(h.x-p.x,h.z-p.z));
                    }
                    auto palm=hand.transform.position;
                    if(carrying)palm={puzzle.handle.x,puzzle.handle.y,puzzle.handle.z};
                    else if(gripping){
                        auto contact=puzzle.onShaft(palm.z);
                        if(hypotf(contact.x-palm.x,contact.y-palm.y)<.29f)
                            palm={contact.x,contact.y,contact.z};
                        else {gripping=false;rotation=hand.transform.orientation;}
                    }
                    transform(palm,rotation);
                    glUniform1f(activeParams->curl,gripping?2.f:hand.curl);
                    batch(i,start,bake);
                }
            }else{
                batch(i,start,bake);
            }
            if(mask && !bake && samples>1)glDisable(GL_SAMPLE_ALPHA_TO_COVERAGE);
            if(i==15)glDepthFunc(GL_LESS);
        }
        glUseProgram(world);
    }
    void setup(int w,int h){
        world=program("world");
        sky=program("sky");
        baseParams.init(world);
        skyParams.init(sky);
        for(int i=0;i<8;i++)maps[i]=texture(to_string(i)+".jpg");
        roadTexture=maps[3];
        // Preserve fine detail at grazing angles on the path and bridge only.
        if(strstr((const char*)glGetString(GL_EXTENSIONS),"GL_EXT_texture_filter_anisotropic")){
            constexpr GLenum maxAnisotropy=0x84FE;
            for(GLuint map:{roadTexture,maps[4]}){
                glBindTexture(GL_TEXTURE_2D,map);
                glTexParameterf(GL_TEXTURE_2D,maxAnisotropy,2.f);
            }
            LOG("Path and wood anisotropy 2x");
        }
        maps[3]=texture("ashlar.jpg");
        for(int i=0;i<5;i++)bumps[i]=texture(i==3?"ashlar_n.jpg":to_string(i)+"n.jpg");
        maps[8]=texture("leaves.png");
        maps[9]=maps[10]=maps[11]=maps[2];
        maps[12]=maps[7];
        maps[13]=texture("freunde.png");
        maps[14]=texture("emma.png");
        maps[26]=maps[4];maps[27]=maps[10];maps[28]=texture("oskar.png");
        maps[15]=texture("finn.png");
        maps[16]=maps[4];
        maps[17]=maps[18]=maps[19]=maps[21]=maps[22]=maps[4];
        maps[20]=maps[7];
        maps[25]=maps[23]=maps[24]=maps[4];
        hints=texture("aufgabe.png");
        for(int i=0;i<BridgePuzzle::Story::pageCount;i++)dialogue[i]=texture("entry"+to_string(i)+".png");
#ifdef BURG_DEBUG
        int panelIndex=0;
        for(auto name:{"menu","saved","loaded","error","missing","help","upper","treasury","patrol","dive"})
            panels[panelIndex++]=texture(string("dev_")+name+".png");
        for(int i=0;i<6;i++)panels[panelIndex++]=texture("dev_sound"+to_string(i)+".png");
        for(int i=0;i<8;i++)panels[panelIndex++]=texture("dev_home"+to_string(i)+".png");
#endif
        skyTexture=texture("sky.jpg");
        auto data=read("world.bin");
        glGenVertexArrays(1,&vao);
        glBindVertexArray(vao);
        glGenBuffers(1,&vertices);
        glBindBuffer(GL_ARRAY_BUFFER,vertices);
        size_t src=0;
        auto next=[&](size_t size){
            if(size>data.size()-src)throw runtime_error("Truncated world mesh");
            const char* p=data.data()+src;
            src+=size;
            return p;
        };
        auto word=[&](){uint32_t n;memcpy(&n,next(4),4);return n;};
        size_t total=0;
        for(int i=0;i<materialCount;i++){
            counts[i]=word();
            total+=counts[i];
            cells[i].resize(word());
        }
        if(memcmp(next(4),"COR9",4))throw runtime_error("Regenerate world.bin with world.py");
        static_assert(sizeof(Cell)==20);
        for(auto& group:cells){
            size_t bytes=group.size()*sizeof(Cell);
            memcpy(group.data(),next(bytes),bytes);
        }
        size_t bytes=word();
        auto vertexData=next(bytes);
        glBufferData(GL_ARRAY_BUFFER,bytes,vertexData,GL_STATIC_DRAW);
        glGenBuffers(1,&elements);
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER,elements);
        auto indexData=next(total*4);
        glBufferData(GL_ELEMENT_ARRAY_BUFFER,total*4,indexData,GL_STATIC_DRAW);
        fittings.load(vertexData,bytes);
        solids.load(vertexData,bytes,indexData,counts);
        puzzle.scene=&solids;
        LOG("Staff collision mesh: %zu triangles",solids.faces.size());
        if(src!=data.size())throw runtime_error("World mesh layout");
        int dims[]={3,2,3,1};
        constexpr uintptr_t offsets[]={0,12,20,26};
        for(int i=0;i<4;i++){
            glEnableVertexAttribArray(i);
            glVertexAttribPointer(i,dims[i],i<2?GL_FLOAT:GL_HALF_FLOAT,GL_FALSE,28,(void*)offsets[i]);
        }
        glEnable(GL_DEPTH_TEST);
        glUseProgram(world);
        glUniform1i(glGetUniformLocation(world,"shadowMap"),3);
        glUniform1i(glGetUniformLocation(world,"normalMap"),1);
        glGenFramebuffers(1,&framebuffer);
        glBindFramebuffer(GL_FRAMEBUFFER,framebuffer);
        glGenTextures(1,&shadows);
        glBindTexture(GL_TEXTURE_2D,shadows);
        glTexStorage2D(GL_TEXTURE_2D,1,GL_DEPTH_COMPONENT24,2048,2048);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_COMPARE_MODE,GL_COMPARE_REF_TO_TEXTURE);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_LINEAR);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MAG_FILTER,GL_LINEAR);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_S,GL_CLAMP_TO_EDGE);
        glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_T,GL_CLAMP_TO_EDGE);
        glFramebufferTexture2D(GL_FRAMEBUFFER,GL_DEPTH_ATTACHMENT,GL_TEXTURE_2D,shadows,0);
        glViewport(0,0,2048,2048);
        glClear(GL_DEPTH_BUFFER_BIT);
        glUniform1i(glGetUniformLocation(world,"bake"),1);
        geometry(true);
        glUniform1i(glGetUniformLocation(world,"bake"),0);
        glGenRenderbuffers(1,&depth);
        glBindRenderbuffer(GL_RENDERBUFFER,depth);
        // OpenXR receives single-sample images. Resolve MSAA on the tile GPU
        // when leaving the framebuffer, before releasing the swapchain image.
        if(strstr((const char*)glGetString(GL_EXTENSIONS),"GL_EXT_multisampled_render_to_texture")){
            attachMS=(AttachMS)eglGetProcAddress("glFramebufferTexture2DMultisampleEXT");
            using StorageMS=void(*)(GLenum,GLsizei,GLenum,GLsizei,GLsizei);
            auto storage=(StorageMS)eglGetProcAddress("glRenderbufferStorageMultisampleEXT");
            GLint limit=0;
            glGetIntegerv(GL_MAX_SAMPLES,&limit);
            if(attachMS && storage && limit>=4){
                samples=4;
                storage(GL_RENDERBUFFER,samples,GL_DEPTH_COMPONENT24,w,h);
            }
        }
        if(samples==1)glRenderbufferStorage(GL_RENDERBUFFER,GL_DEPTH_COMPONENT24,w,h);
        LOG("MSAA %dx",samples);
        glFramebufferRenderbuffer(GL_FRAMEBUFFER,GL_DEPTH_ATTACHMENT,GL_RENDERBUFFER,depth);
        glUniform1i(glGetUniformLocation(world,"coverage"),samples>1);
        glUniform1i(glGetUniformLocation(world,"roadMap"),4);
        glUniform1i(glGetUniformLocation(world,"forestMap"),5);
        bind(4,roadTexture);
        glActiveTexture(GL_TEXTURE5);
        texture("forest.png");
        bind(2,skyTexture);
        bind(3,shadows);
        glViewport(0,0,w,h);
        // Compile the high-volume materials separately so the mobile GPU can
        // discard all unrelated lighting paths and unused vertex attributes.
        for(int i:{0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18,19,20,23,24})
        {
            specialized[i]=program("world",i);
            params[i].init(specialized[i]);
        }
        LOG("Scene loaded %d x %d GL=%x",w,h,glGetError());
    }
    void draw(GLuint image,XrFovf fov,XrVector3f eye,XrQuaternionf q,float time){
        glBindFramebuffer(GL_FRAMEBUFFER,framebuffer);
        if(samples>1)attachMS(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,GL_TEXTURE_2D,image,0,samples);
        else glFramebufferTexture2D(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,GL_TEXTURE_2D,image,0);
        if(glCheckFramebufferStatus(GL_FRAMEBUFFER)!=GL_FRAMEBUFFER_COMPLETE)
            throw runtime_error("Eye framebuffer incomplete");
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);
        float x=q.x,y=q.y,z=q.z,w=q.w;
        float view[]={1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),
            2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),
            2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)};
        float l=tan(fov.angleLeft),r=tan(fov.angleRight),u=tan(fov.angleUp),d=tan(fov.angleDown);
        setFrustum(view,l,r,u,d,eye);
        memcpy(cameraMatrix,view,sizeof(view));
        projection[0]=2/(r-l);
        projection[1]=2/(u-d);
        projection[2]=(r+l)/(r-l);
        projection[3]=(u+d)/(u-d);
        cameraEye=eye;
        frameTime=time;
        glUseProgram(world);
        cameraUniforms(baseParams);
        geometry(false);
        glUseProgram(sky);
        cameraUniforms(skyParams);
        glDepthFunc(GL_LEQUAL);
        glDrawArrays(GL_TRIANGLES,0,3);
        glDepthFunc(GL_LESS);
        GLenum attachment=GL_DEPTH_ATTACHMENT;
        glInvalidateFramebuffer(GL_FRAMEBUFFER,1,&attachment);
        glBindFramebuffer(GL_FRAMEBUFFER,0);
        glFlush();
    }
};
#ifndef BURG_BENCH
#include "ambience.h"
#include <aaudio/AAudio.h>
#include <chrono>

class CastleSound {
    AAudioStream* stream=nullptr;
    static aaudio_data_callback_result_t fill(AAudioStream*,void* user,void* out,int32_t frames){
        static_cast<Ambience*>(user)->render(static_cast<int16_t*>(out),frames);
        return AAUDIO_CALLBACK_RESULT_CONTINUE;
    }
public:
    Ambience mix;
    void start(Graphics& gfx){
        mix.load([&](const char* name){return gfx.read(name);},
                 uint32_t(std::chrono::steady_clock::now().time_since_epoch().count()));
        AAudioStreamBuilder* builder=nullptr;
        if(AAudio_createStreamBuilder(&builder)!=AAUDIO_OK)return;
        AAudioStreamBuilder_setDirection(builder,AAUDIO_DIRECTION_OUTPUT);
        AAudioStreamBuilder_setUsage(builder,AAUDIO_USAGE_GAME);
        AAudioStreamBuilder_setFormat(builder,AAUDIO_FORMAT_PCM_I16);
        AAudioStreamBuilder_setChannelCount(builder,2);
        AAudioStreamBuilder_setSampleRate(builder,48000);
        AAudioStreamBuilder_setDataCallback(builder,fill,&mix);
        auto result=AAudioStreamBuilder_openStream(builder,&stream);
        AAudioStreamBuilder_delete(builder);
        if(result==AAUDIO_OK)result=AAudioStream_requestStart(stream);
        LOG("Castle ambience %d",result);
    }
    ~CastleSound(){
        if(stream){AAudioStream_requestStop(stream);AAudioStream_close(stream);}
    }
};
struct Eye {
    XrSwapchain chain{};
    vector<XrSwapchainImageOpenGLESKHR> images;
    XrCompositionLayerProjectionView layer{XR_TYPE_COMPOSITION_LAYER_PROJECTION_VIEW};
};
struct App {
    Graphics gfx;
    CastleSound sound;
    string audioFile;
    XrInstance instance{};
    XrSystemId system{};
    XrSession session{};
    XrSpace space{};
    XrActionSet actions{};
    XrAction swapRole{},crawl{},move{},turn{},acceptMenu{},bag[2]{};
    bool aiming=false;
    float sceneTime=0;
    bool started=false;
    Eye eyes[2];
    bool running=false,focus=false,quit=false,latched=false,stage=true,centered=false;
    Point camera{.46f,26},lastHead{};
    float yaw=0;
    XrTime first=0,previous=0;
    int frames=0;
#ifdef BURG_DEBUG
    XrAction devButton{};
    checkpoint::Controls dev;
    string checkpointFile;
    int slotMask=0;
    bool initialLoad=true,pauseFrame=false,waitForNeutral=false;
    float notice=0;
    void message(Graphics::Panel panel,float seconds=1.6f){
        gfx.overlay=panel;
        notice=seconds;
    }
    void restore(const checkpoint::State& s,float heading){
        gfx.puzzle=s.game;gfx.lever=0;gfx.hadGrip=gfx.hadBoth=false;
        gfx.puzzle.scene=&gfx.solids;
        camera=s.camera;
        yaw=s.heading-heading;
        sceneTime=s.sceneTime;
        gfx.animationTime=s.animation;
        started=s.started;
        gfx.subtitle=false;
        aiming=gfx.targeting=false;
        latched=true;
        LOG("Debug point: x=%.3f z=%.3f phase=%d role=%d",camera.x,camera.z,int(gfx.puzzle.phase),gfx.puzzle.active);
    }
    bool developer(float heading,float dt,float vertical,float horizontal,bool accept,bool cancel){
        using C=checkpoint::Controls;
        if(initialLoad){
            initialLoad=false;
            dev.open();
            accept=cancel=false;
        }
        if(notice>0 && (notice-=dt)<=0)gfx.overlay=-1;
        XrActionStateGetInfo get{XR_TYPE_ACTION_STATE_GET_INFO};
        get.action=devButton;
        XrActionStateBoolean key{XR_TYPE_ACTION_STATE_BOOLEAN};
        CHECK(xrGetActionStateBoolean(session,&get,&key));
        if(!key.isActive){dev.down=false;dev.duration=0;}
        auto event=dev.poll(key.isActive && key.currentState,vertical,accept,cancel,dt,horizontal);
        auto& levels=sound.mix.levels;
        if(event==C::SaveAudio && !levels.write(audioFile))LOG("Could not save audio settings");
        if(dev.menu){
            notice=0;gfx.overlay=Graphics::Menu;
            gfx.selection=dev.choice;
            if(dev.page==C::Home)gfx.selection=110+slotMask*10+dev.choice;
            if(dev.page==C::Audio){
                if(event==C::LevelUp || event==C::LevelDown)
                    levels.set(dev.sound,levels.index[dev.sound]+(event==C::LevelUp?1:-1));
                gfx.selection=50+10*dev.sound+9-levels.index[dev.sound];
            }
            aiming=gfx.targeting=false;
            return true;
        }
        if(event==C::Idle)return dev.down;
        gfx.overlay=-1;waitForNeutral=true;
        if(event==C::Cancel)return true;
        auto file=checkpoint::slotPath(checkpointFile,dev.slot);
        if(event==C::Save){
            checkpoint::State point{gfx.puzzle,camera,yaw+heading,sceneTime,gfx.animationTime,started};
            bool ok=checkpoint::write(file,point);
            if(ok)slotMask|=1<<dev.slot;
            message(ok?Graphics::Saved:Graphics::Error);
            LOG("Debug slot %d write %d",dev.slot+1,ok);
        }else if(dev.choice==checkpoint::Load){
            checkpoint::State point;
            if(checkpoint::read(file,point)){
                restore(point,heading);message(Graphics::Loaded);
            }else message(Graphics::Missing);
        }else restore(checkpoint::preset(dev.choice),heading);
        return true;
    }
#endif
    ~App(){
        if(session)xrDestroySession(session);
        if(instance)xrDestroyInstance(instance);
    }
    XrPath path(const char* name){
        XrPath id;
        CHECK(xrStringToPath(instance,name,&id));
        return id;
    }
    void input(){
        XrActionSetCreateInfo set{XR_TYPE_ACTION_SET_CREATE_INFO};
        strcpy(set.actionSetName,"walk");
        strcpy(set.localizedActionSetName,"Rundgang");
        CHECK(xrCreateActionSet(instance,&set,&actions));
        auto actionFor=[&](XrAction& action,const char* name,XrActionType type){
            XrActionCreateInfo info{XR_TYPE_ACTION_CREATE_INFO};
            strcpy(info.actionName,name);
            strcpy(info.localizedActionName,name);
            info.actionType=type;
            CHECK(xrCreateAction(actions,&info,&action));
        };
        actionFor(swapRole,"figur_wechseln",XR_ACTION_TYPE_BOOLEAN_INPUT);
        actionFor(crawl,"kriechen",XR_ACTION_TYPE_BOOLEAN_INPUT);
        actionFor(move,"gehen",XR_ACTION_TYPE_VECTOR2F_INPUT);
        actionFor(turn,"drehen",XR_ACTION_TYPE_VECTOR2F_INPUT);

        actionFor(bag[0],"inventar_links",XR_ACTION_TYPE_BOOLEAN_INPUT);
        actionFor(bag[1],"inventar_rechts",XR_ACTION_TYPE_BOOLEAN_INPUT);
        vector<XrActionSuggestedBinding> keys={
            {swapRole,path("/user/hand/left/input/y/click")},
            {crawl,path("/user/hand/right/input/thumbstick/click")},
            {bag[0],path("/user/hand/left/input/x/click")},
            {bag[1],path("/user/hand/right/input/b/click")},
            {move,path("/user/hand/left/input/thumbstick")},
            {turn,path("/user/hand/right/input/thumbstick")},

        };
#ifdef BURG_DEBUG
        actionFor(acceptMenu,"debug_menu",XR_ACTION_TYPE_BOOLEAN_INPUT);
        keys.push_back({acceptMenu,path("/user/hand/right/input/a/click")});
        actionFor(devButton,"pruefpunkt",XR_ACTION_TYPE_BOOLEAN_INPUT);
        keys.push_back({devButton,path("/user/hand/left/input/thumbstick/click")});
#endif
        for(int i=0;i<2;i++){
            auto& hand=gfx.hands[i];
            actionFor(hand.pose,i?"rechts":"links",XR_ACTION_TYPE_POSE_INPUT);
            actionFor(hand.point,i?"zeigen_rechts":"zeigen_links",XR_ACTION_TYPE_POSE_INPUT);
            actionFor(hand.squeeze,i?"greifen_rechts":"greifen_links",XR_ACTION_TYPE_FLOAT_INPUT);
            actionFor(hand.trigger,i?"stunden_rechts":"stunden_links",XR_ACTION_TYPE_FLOAT_INPUT);
            string base=i?"/user/hand/right/input/":"/user/hand/left/input/";
            keys.push_back({hand.pose,path((base+"grip/pose").c_str())});
            keys.push_back({hand.point,path((base+"aim/pose").c_str())});
            keys.push_back({hand.trigger,path((base+"trigger/value").c_str())});
            keys.push_back({hand.squeeze,path((base+"squeeze/value").c_str())});
        }
        XrInteractionProfileSuggestedBinding profile{XR_TYPE_INTERACTION_PROFILE_SUGGESTED_BINDING};
        profile.interactionProfile=path("/interaction_profiles/oculus/touch_controller");
        profile.countSuggestedBindings=keys.size();
        profile.suggestedBindings=keys.data();
        CHECK(xrSuggestInteractionProfileBindings(instance,&profile));
        XrSessionActionSetsAttachInfo attach{XR_TYPE_SESSION_ACTION_SETS_ATTACH_INFO};
        attach.countActionSets=1;
        attach.actionSets=&actions;
        CHECK(xrAttachSessionActionSets(session,&attach));
        for(auto& hand:gfx.hands){
            XrActionSpaceCreateInfo grip{XR_TYPE_ACTION_SPACE_CREATE_INFO};
            grip.action=hand.pose;
            grip.poseInActionSpace.orientation.w=1;
            CHECK(xrCreateActionSpace(session,&grip,&hand.grip));
            grip.action=hand.point;
            CHECK(xrCreateActionSpace(session,&grip,&hand.aim));
        }
    }
    void start(ANativeActivity* activity){
#ifdef BURG_DEBUG
        checkpointFile=string(activity->internalDataPath)+"/burg-debug.point";
        for(int i=0;i<3;i++){
            checkpoint::State point;
            if(checkpoint::read(checkpoint::slotPath(checkpointFile,i),point))slotMask|=1<<i;
        }
#endif
        PFN_xrInitializeLoaderKHR init=nullptr;
        CHECK(xrGetInstanceProcAddr(XR_NULL_HANDLE,"xrInitializeLoaderKHR",(PFN_xrVoidFunction*)&init));
        XrLoaderInitInfoAndroidKHR android{XR_TYPE_LOADER_INIT_INFO_ANDROID_KHR};
        android.applicationVM=activity->vm;
        android.applicationContext=activity->clazz;
        CHECK(init((XrLoaderInitInfoBaseHeaderKHR*)&android));
        const char* extensions[]={XR_KHR_ANDROID_CREATE_INSTANCE_EXTENSION_NAME,XR_KHR_OPENGL_ES_ENABLE_EXTENSION_NAME};
        XrInstanceCreateInfoAndroidKHR platform{XR_TYPE_INSTANCE_CREATE_INFO_ANDROID_KHR};
        platform.applicationVM=activity->vm;
        platform.applicationActivity=activity->clazz;
        XrInstanceCreateInfo info{XR_TYPE_INSTANCE_CREATE_INFO,&platform};
        strcpy(info.applicationInfo.applicationName,"Burg am Graben");
        info.applicationInfo.apiVersion=XR_MAKE_VERSION(1,0,34);
        info.enabledExtensionCount=2;
        info.enabledExtensionNames=extensions;
        CHECK(xrCreateInstance(&info,&instance));
        XrSystemGetInfo request{XR_TYPE_SYSTEM_GET_INFO};
        request.formFactor=XR_FORM_FACTOR_HEAD_MOUNTED_DISPLAY;
        CHECK(xrGetSystem(instance,&request,&system));
        PFN_xrGetOpenGLESGraphicsRequirementsKHR requirements=nullptr;
        CHECK(xrGetInstanceProcAddr(instance,"xrGetOpenGLESGraphicsRequirementsKHR",(PFN_xrVoidFunction*)&requirements));
        XrGraphicsRequirementsOpenGLESKHR req{XR_TYPE_GRAPHICS_REQUIREMENTS_OPENGL_ES_KHR};
        CHECK(requirements(instance,system,&req));
        gfx.init(activity->assetManager);
        audioFile=string(activity->internalDataPath)+"/sound-levels.txt";
        sound.mix.levels.read(audioFile);
        sound.start(gfx);
        XrSessionCreateInfo sessionInfo{XR_TYPE_SESSION_CREATE_INFO,&gfx.binding};
        sessionInfo.systemId=system;
        CHECK(xrCreateSession(instance,&sessionInfo,&session));
        input();
        XrReferenceSpaceCreateInfo ref{XR_TYPE_REFERENCE_SPACE_CREATE_INFO};
        ref.poseInReferenceSpace.orientation.w=1;
        ref.referenceSpaceType=XR_REFERENCE_SPACE_TYPE_STAGE;
        if(xrCreateReferenceSpace(session,&ref,&space)!=XR_SUCCESS){
            stage=false;
            ref.referenceSpaceType=XR_REFERENCE_SPACE_TYPE_LOCAL;
            CHECK(xrCreateReferenceSpace(session,&ref,&space));
        }
        XrViewConfigurationView views[2]={{XR_TYPE_VIEW_CONFIGURATION_VIEW},{XR_TYPE_VIEW_CONFIGURATION_VIEW}};
        uint32_t count=0;
        CHECK(xrEnumerateViewConfigurationViews(instance,system,XR_VIEW_CONFIGURATION_TYPE_PRIMARY_STEREO,2,&count,views));
        CHECK(xrEnumerateSwapchainFormats(session,0,&count,nullptr));
        vector<int64_t> formats(count);
        CHECK(xrEnumerateSwapchainFormats(session,count,&count,formats.data()));
        gfx.srgb=find(formats.begin(),formats.end(),GL_SRGB8_ALPHA8)!=formats.end();
        XrSwapchainCreateInfo swap{XR_TYPE_SWAPCHAIN_CREATE_INFO};
        swap.usageFlags=XR_SWAPCHAIN_USAGE_COLOR_ATTACHMENT_BIT|XR_SWAPCHAIN_USAGE_SAMPLED_BIT;
        swap.format=gfx.srgb?GL_SRGB8_ALPHA8:GL_RGBA8;
        swap.sampleCount=swap.arraySize=swap.mipCount=swap.faceCount=1;
        swap.width=views[0].recommendedImageRectWidth;
        swap.height=views[0].recommendedImageRectHeight;
        for(auto& eye:eyes){
            CHECK(xrCreateSwapchain(session,&swap,&eye.chain));
            CHECK(xrEnumerateSwapchainImages(eye.chain,0,&count,nullptr));
            eye.images.resize(count,{XR_TYPE_SWAPCHAIN_IMAGE_OPENGL_ES_KHR});
            CHECK(xrEnumerateSwapchainImages(eye.chain,count,&count,(XrSwapchainImageBaseHeader*)eye.images.data()));
            eye.layer.subImage.swapchain=eye.chain;
            eye.layer.subImage.imageRect.extent={(int)swap.width,(int)swap.height};
        }
        gfx.setup(swap.width,swap.height);
    }
    void events(){
        XrEventDataBuffer event{XR_TYPE_EVENT_DATA_BUFFER};
        while(xrPollEvent(instance,&event)==XR_SUCCESS){
            if(event.type==XR_TYPE_EVENT_DATA_SESSION_STATE_CHANGED){
                auto state=((XrEventDataSessionStateChanged*)&event)->state;
                LOG("Session %d",state);
                if(focus && state!=XR_SESSION_STATE_FOCUSED){
                    if(gfx.subtitle){sceneTime=0;started=false;}
#ifdef BURG_DEBUG
                    dev.down=false;dev.duration=0;
#endif
                }
                focus=state==XR_SESSION_STATE_FOCUSED;
                if(!focus)sound.mix.mute();
                if(state==XR_SESSION_STATE_READY){
                    XrSessionBeginInfo begin{XR_TYPE_SESSION_BEGIN_INFO};
                    begin.primaryViewConfigurationType=XR_VIEW_CONFIGURATION_TYPE_PRIMARY_STEREO;
                    CHECK(xrBeginSession(session,&begin));
                    running=true;
                }
                if(state==XR_SESSION_STATE_STOPPING){
                    CHECK(xrEndSession(session));
                    running=false;
                    centered=false;
                }
                if(state==XR_SESSION_STATE_EXITING || state==XR_SESSION_STATE_LOSS_PENDING)quit=true;
            }
            if(event.type==XR_TYPE_EVENT_DATA_REFERENCE_SPACE_CHANGE_PENDING)centered=false;
            if(event.type==XR_TYPE_EVENT_DATA_INSTANCE_LOSS_PENDING)quit=true;
            event.type=XR_TYPE_EVENT_DATA_BUFFER;
        }
    }
    void update(Point head,XrQuaternionf q,float dt){
        float heading=atan2f(2*(q.w*q.y+q.x*q.z),1-2*(q.x*q.x+q.y*q.y));
        if(!centered){
            yaw=-heading;
            lastHead=head;
            centered=true;
        }
        Point delta=(head-lastHead).rotate(yaw),stickStep{};
        lastHead=head;
        if(focus){
            XrActiveActionSet active{actions,XR_NULL_PATH};
            XrActionsSyncInfo sync{XR_TYPE_ACTIONS_SYNC_INFO};
            sync.countActiveActionSets=1;
            sync.activeActionSets=&active;
            CHECK(xrSyncActions(session,&sync));
            auto read=[&](XrAction action){
                XrActionStateGetInfo get{XR_TYPE_ACTION_STATE_GET_INFO};
                get.action=action;
                XrActionStateVector2f state{XR_TYPE_ACTION_STATE_VECTOR2F};
                CHECK(xrGetActionStateVector2f(session,&get,&state));
                return state.isActive ? state.currentState : XrVector2f{};
            };
            auto clicked=[&](XrAction action){
                XrActionStateGetInfo get{XR_TYPE_ACTION_STATE_GET_INFO};
                get.action=action;
                XrActionStateBoolean key{XR_TYPE_ACTION_STATE_BOOLEAN};
                CHECK(xrGetActionStateBoolean(session,&get,&key));
                return key.isActive && key.currentState && key.changedSinceLastSync;
            };
#ifdef BURG_DEBUG
            pauseFrame=developer(heading,dt,read(move).y,read(move).x,clicked(acceptMenu),clicked(bag[1]));
            if(pauseFrame)return;
#endif
            auto& game=gfx.puzzle;
            if(clicked(swapRole)){
                gfx.lever=0;
                game.cycle(camera,yaw+heading+float(M_PI));
                aiming=gfx.targeting=false;
                delta={};
                LOG("Playing role %d",game.active);
            }
            if(game.active==BridgePuzzle::Emma && game.phase==BridgePuzzle::Open && clicked(crawl))game.duck=!game.duck;
            if(game.patrolTick(camera,dt,gfx.lever)){yaw=-heading;aiming=gfx.targeting=false;delta={};}
            game.posture(dt,camera);
            auto stick=read(move);
#ifdef BURG_DEBUG
            if(waitForNeutral){
                if(hypotf(stick.x,stick.y)<.25f)waitForNeutral=false;
                stick={};
            }
#endif
            auto direction=read(turn);
            float horizontal=direction.x;
            if(!aiming && direction.y>.67f && fabsf(horizontal)<.45f)aiming=true;
            if(aiming){
                horizontal=0;
                gfx.targeting=gfx.puzzle.target(camera,yaw+heading,gfx.marker);
                if(direction.y<.27f){
                    if(gfx.targeting && direction.y>-.25f){camera=gfx.marker;gfx.puzzle.guided=false;}
                    aiming=gfx.targeting=false;
                    delta={};
                }
            }
            if(fabs(horizontal)<.33)latched=false;
            if(!latched && fabs(horizontal)>.68){
                yaw-=copysignf(M_PI/6,horizontal);
                latched=true;
            }
            float magnitude=hypotf(stick.x,stick.y);
            if(magnitude>.17){
                float scale=(1.65f-1.09f*game.cameraCrouch())*dt*(min(1.f,magnitude)-.17f)/(.83f*magnitude);
                stickStep=Point{stick.x*scale,-stick.y*scale}.rotate(yaw+heading);
            }
        }
        if(hypotf(delta.x,delta.z)>.5)return;
        if(gfx.puzzle.atLanding(camera) || gfx.puzzle.onStairs()){
            if(delta.x || delta.z)camera=gfx.puzzle.moveStick(camera,delta);
        }else{
            if(gfx.puzzle.walkable({camera.x+delta.x,camera.z}))camera.x+=delta.x;
            if(gfx.puzzle.walkable({camera.x,camera.z+delta.z}))camera.z+=delta.z;
        }
        gfx.puzzle.galleryWing(camera);
        // Room-scale head tracking remains independent of artificial locomotion.
        if(stickStep.x!=0 || stickStep.z!=0){
            auto& game=gfx.puzzle;
            camera=game.moveStick(camera,stickStep);
        }
    }
    void opening(Point head,XrTime now,float floor,float dt){
        for(auto& hand:gfx.hands)hand.visible=false;
        gfx.subtitle=false;
        if(!focus){aiming=gfx.targeting=false;return;}
        XrActionStateGetInfo get{XR_TYPE_ACTION_STATE_GET_INFO};
#ifdef BURG_DEBUG
        if(!pauseFrame){
#endif

        for(int i=0;i<2;++i){
            XrActionStateBoolean toggle{XR_TYPE_ACTION_STATE_BOOLEAN};
            get.action=bag[i];
            CHECK(xrGetActionStateBoolean(session,&get,&toggle));
            if(toggle.isActive && toggle.currentState && toggle.changedSinceLastSync)
                gfx.puzzle.browse(i);
        }
#ifdef BURG_DEBUG
        if(gfx.overlay!=Graphics::Help)
#endif
            sceneTime+=dt;
        if(!started && sceneTime>=introDelay){
            started=true;
            sceneTime=introDelay;
        }
#ifdef BURG_DEBUG
        }
#endif
        gfx.subtitle=started && sceneTime<introDelay+subtitleDuration;
        for(auto& hand:gfx.hands){
            XrSpaceLocation loc{XR_TYPE_SPACE_LOCATION};
            CHECK(xrLocateSpace(hand.grip,space,now,&loc));
            if((loc.locationFlags&3)!=3)continue;
            auto p=loc.pose.position;
            auto position=camera+(Point{p.x,p.z}-head).rotate(yaw);
            hand.transform={{}, {position.x,(gfx.puzzle.active==BridgePuzzle::Emma && !gfx.puzzle.dive.riding()?max(p.y+floor,.065f+motion::ground(camera.x,camera.z)):p.y+floor),position.z}};
            // Keep the palm at grip position, use the Touch pointing axis for the fingers.
            XrSpaceLocation aim{XR_TYPE_SPACE_LOCATION};
            CHECK(xrLocateSpace(hand.aim,space,now,&aim));
            if(!(aim.locationFlags&XR_SPACE_LOCATION_ORIENTATION_VALID_BIT))continue;
            hand.transform.orientation=withYaw(aim.pose.orientation,yaw);
            hand.visible=true;
            if(frames%720==0)LOG("Grip pose valid");
            XrActionStateFloat grip{XR_TYPE_ACTION_STATE_FLOAT};
            get.action=hand.squeeze;
            CHECK(xrGetActionStateFloat(session,&get,&grip));
            hand.curl=grip.isActive?grip.currentState:0;
            get.action=hand.trigger;
            CHECK(xrGetActionStateFloat(session,&get,&grip));
            hand.triggerValue=grip.isActive?grip.currentState:0;
        }
    }
    void frame(){
        XrFrameState state{XR_TYPE_FRAME_STATE};
        XrFrameWaitInfo wait{XR_TYPE_FRAME_WAIT_INFO};
        CHECK(xrWaitFrame(session,&wait,&state));
        XrFrameBeginInfo begin{XR_TYPE_FRAME_BEGIN_INFO};
        CHECK(xrBeginFrame(session,&begin));
        auto now=state.predictedDisplayTime;
        XrFrameEndInfo end{XR_TYPE_FRAME_END_INFO};
        end.displayTime=now;
        end.environmentBlendMode=XR_ENVIRONMENT_BLEND_MODE_OPAQUE;
        XrCompositionLayerProjection layer{XR_TYPE_COMPOSITION_LAYER_PROJECTION};
        layer.space=space;
        XrCompositionLayerProjectionView projected[2];
        const XrCompositionLayerBaseHeader* header=(XrCompositionLayerBaseHeader*)&layer;
        XrViewLocateInfo loc{XR_TYPE_VIEW_LOCATE_INFO};
        loc.space=space;
        loc.viewConfigurationType=XR_VIEW_CONFIGURATION_TYPE_PRIMARY_STEREO;
        loc.displayTime=now;
        XrViewState vs{XR_TYPE_VIEW_STATE};
        XrView views[2]={{XR_TYPE_VIEW},{XR_TYPE_VIEW}};
        uint32_t n=0;
        if(state.shouldRender)CHECK(xrLocateViews(session,&loc,&vs,2,&n,views));
        if(n==2 && (vs.viewStateFlags&3)==3){
            auto a=views[0].pose.position,b=views[1].pose.position;
            Point head{(a.x+b.x)*.5f,(a.z+b.z)*.5f};
            if(!first)first=now;
            float dt=clamp(float(now-previous)*1e-9f,0.f,.04f);
            update(head,views[0].pose.orientation,dt);
            float floor=BridgePuzzle::floorAt(camera)+gfx.puzzle.elevation();
            float originY=floor+(stage?0:1.65f);
            if(gfx.puzzle.dive.diver==gfx.puzzle.active){
                originY=floor+(gfx.puzzle.active==BridgePuzzle::Emma?1.47f:1.62f)-(a.y+b.y)*.5f;
            }else if(gfx.puzzle.active==BridgePuzzle::Emma){
                float eyes=(a.y+b.y)*.5f+originY-floor;
                float stand=min(eyes,1.47f);
                originY+=stand-eyes+gfx.puzzle.crouch*(min(.65f,stand)-stand);
            }
            gfx.viewer={withYaw(views[0].pose.orientation,yaw),{camera.x,(a.y+b.y)*.5f+originY,camera.z}};
            opening(head,now,originY,dt);
            if(focus){
                BridgePuzzle::Input controllers[2];
                for(int index=0;index<2;index++){
                    auto& hand=gfx.hands[index];
                    auto q=hand.transform.orientation;
                    auto p=hand.transform.position;
                    controllers[index]={hand.visible,hand.curl,p.z,p.x,p.y,
                        -2*(q.x*q.z+q.w*q.y),2*(q.w*q.x-q.y*q.z),2*(q.x*q.x+q.y*q.y)-1,hand.triggerValue,
                        1-2*(q.y*q.y+q.z*q.z),2*(q.x*q.y+q.w*q.z),2*(q.x*q.z-q.w*q.y)};
                }
                auto old=gfx.puzzle.phase;
#ifdef BURG_DEBUG
                if(!pauseFrame){
#endif
                    gfx.puzzle.update(camera,controllers,dt);
                    for(int i=0;i<2;++i)
                        gfx.hands[i].curl=gfx.puzzle.handCurl(i,controllers[i].grip);
                    gfx.animationTime+=dt;
                    const auto& gaze=gfx.viewer.orientation;
                    float facing=atan2f(2*(gaze.w*gaze.y+gaze.x*gaze.z),1-2*(gaze.x*gaze.x+gaze.y*gaze.y));
                    bool left=controllers[0].tracked && controllers[0].grip>.66f;
                    bool right=controllers[1].tracked && controllers[1].grip>.66f;
                    bool use=((left||right)&&!gfx.hadGrip) || (left&&right&&!gfx.hadBoth);
                    gfx.hadBoth=left&&right;
                    gfx.hadGrip=left||right;
                    int event=0;
                    int hours=int(controllers[1].tracked && gfx.hands[1].triggerValue>.66f)
                             -int(controllers[0].tracked && gfx.hands[0].triggerValue>.66f);
                    // Physics is capped at 40 ms. Keep the clock on display time during slow frames.
                    float elapsed=previous?float(now-previous)*1e-9f:dt;
                    updateRooms(gfx.puzzle,camera,facing,dt,use && (!gfx.lever || (left&&right)),
                                int(right)-int(left),gfx.lever,event,left && right,hours,elapsed);
                    sound.mix.listen(camera.x,camera.z,facing,gfx.puzzle,gfx.subtitle || sceneTime<introDelay || gfx.puzzle.visibleCaption()>=0);
                    gfx.fittings.update(gfx.puzzle,gfx.lever,gfx.animationTime,camera,gfx.viewer.position.y,
                        [&](size_t offset,size_t size,const void* data){
                            glBindBuffer(GL_ARRAY_BUFFER,gfx.vertices);
                            glBufferSubData(GL_ARRAY_BUFFER,offset,size,data);
                        });
#ifdef BURG_DEBUG
                }
#endif
                auto eye=gfx.viewer.position;
                for(int i=0;i<2;++i)
                    gfx.pose[i].solve(gfx.puzzle,i,{eye.x,eye.y,eye.z},gfx.animationTime,0);
                if(old!=gfx.puzzle.phase)LOG("Bridge phase %d",int(gfx.puzzle.phase));
            }
            for(int i=0;i<2;i++){
                auto& eye=eyes[i];
                auto pose=views[i].pose;
                eye.layer.pose=pose;
                eye.layer.fov=views[i].fov;
                projected[i]=eye.layer;
                uint32_t index;
                XrSwapchainImageAcquireInfo acq{XR_TYPE_SWAPCHAIN_IMAGE_ACQUIRE_INFO};
                CHECK(xrAcquireSwapchainImage(eye.chain,&acq,&index));
                XrSwapchainImageWaitInfo ready{XR_TYPE_SWAPCHAIN_IMAGE_WAIT_INFO};
                ready.timeout=XR_INFINITE_DURATION;
                CHECK(xrWaitSwapchainImage(eye.chain,&ready));
                Point pos=camera+(Point{pose.position.x,pose.position.z}-head).rotate(yaw);
                auto q=pose.orientation;
                gfx.draw(eye.images[index].image,views[i].fov,{pos.x,pose.position.y+originY,pos.z},
                         withYaw(q,yaw),(now-first)*1e-9f);
                XrSwapchainImageReleaseInfo release{XR_TYPE_SWAPCHAIN_IMAGE_RELEASE_INFO};
                CHECK(xrReleaseSwapchainImage(eye.chain,&release));
            }
            layer.viewCount=2;
            layer.views=projected;
            end.layerCount=1;
            end.layers=&header;
            if(frames++%360==0)LOG("Frame %d GL=%x",frames,glGetError());
        }
        previous=now;
        CHECK(xrEndFrame(session,&end));
    }
};
void android_main(android_app* app){
    JNIEnv* env=nullptr;
    auto activity=app->activity;
    activity->vm->AttachCurrentThread(&env,nullptr);
    try{
        App vr;
        vr.start(activity);
        while(!app->destroyRequested && !vr.quit){
            android_poll_source* source=nullptr;
            int events;
            while(ALooper_pollOnce(vr.running?0:12,nullptr,&events,(void**)&source)>=0){
                if(source)source->process(app,source);
                if(app->destroyRequested)break;
            }
            if(app->destroyRequested)break;
            vr.events();
            if(vr.running && !vr.quit)vr.frame();
        }
    }catch(const exception& error){
        LOG("Error: %s",error.what());
    }
    ANativeActivity_finish(activity);
    activity->vm->DetachCurrentThread();
}



#endif
