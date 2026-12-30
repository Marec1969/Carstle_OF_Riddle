#pragma once
#include <aaudio/AAudio.h>
#include <atomic>

// Immutable 48 kHz stereo samples. Only the playhead crosses the audio thread boundary.
class Dialogue {
    AAudioStream* stream=nullptr;
    vector<char> samples;
    atomic<int> cursor{0};
    static aaudio_data_callback_result_t fill(AAudioStream*,void* user,void* out,int32_t frames){
        auto& self=*static_cast<Dialogue*>(user);
        int start=self.cursor.load();
        int remaining=int(self.samples.size())-start;
        int bytes=min(frames*4,remaining);
        memset(out,0,frames*4);
        if(bytes>0){
            memcpy(out,self.samples.data()+start,bytes);
            self.cursor.compare_exchange_strong(start,start+bytes);
        }
        return AAUDIO_CALLBACK_RESULT_CONTINUE;
    }
public:
    void load(vector<char> data){
        samples=std::move(data);
        cursor=int(samples.size());
        AAudioStreamBuilder* builder=nullptr;
        if(AAudio_createStreamBuilder(&builder)!=AAUDIO_OK)return;
        AAudioStreamBuilder_setDirection(builder,AAUDIO_DIRECTION_OUTPUT);
        AAudioStreamBuilder_setUsage(builder,AAUDIO_USAGE_GAME);
        AAudioStreamBuilder_setContentType(builder,AAUDIO_CONTENT_TYPE_SPEECH);
        AAudioStreamBuilder_setFormat(builder,AAUDIO_FORMAT_PCM_I16);
        AAudioStreamBuilder_setChannelCount(builder,2);
        AAudioStreamBuilder_setSampleRate(builder,48000);
        AAudioStreamBuilder_setDataCallback(builder,fill,this);
        auto result=AAudioStreamBuilder_openStream(builder,&stream);
        AAudioStreamBuilder_delete(builder);
        LOG("Dialogue output %d",result);
    }
    float level()const{
        int end=cursor.load();
        if(end<=0 || end>=int(samples.size()))return 0;
        float sum=0;
        int n=0;
        for(int i=max(0,end-7680);i+1<end;i+=32){
            int16_t v;
            memcpy(&v,samples.data()+i,2);
            sum+=abs(int(v));
            ++n;
        }
        return min(1.f,sum/(max(n,1)*2000.f));
    }
    void play(){
        cursor=0;
        if(stream && AAudioStream_getState(stream)!=AAUDIO_STREAM_STATE_STARTED)
            LOG("Finn audio start %d",AAudioStream_requestStart(stream));
    }
    void pause(){
        cursor=int(samples.size());
        if(stream)AAudioStream_requestPause(stream);
    }
    ~Dialogue(){if(stream)AAudioStream_close(stream);}
};

