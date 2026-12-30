#pragma once
#include <array>
#include <atomic>
#include <fstream>
#include <string>
#include <cstdio>
#ifdef _WIN32
#include <filesystem>
#endif
#include <algorithm>

// Preferences are per installation, independent of debug checkpoints.
struct SoundLevels {
    enum Bus {Master,Environment,Residents,Speech,Puzzles,Music,Count};
    inline static constexpr int percent[]={0,10,20,30,40,50,60,75,90,100};
    std::array<int,Count> index{9,9,9,9,9,9};
    std::atomic<float> target[Count];
    SoundLevels(){for(int i=0;i<Count;i++)target[i]=1;}
    int set(int bus,int value){
        if(bus<0 || bus>=Count)return -1;
        index[bus]=std::clamp(value,0,9);
        target[bus]=percent[index[bus]]*.01f;
        return percent[index[bus]];
    }
    bool read(const std::string& path){
        std::ifstream in(path);
        auto next=index;
        std::string tag;
        if(!(in>>tag) || tag!="COR-A1")return false;
        for(int& v:next)if(!(in>>v) || v<0 || v>9)return false;
        if(in>>tag)return false;
        for(int i=0;i<Count;i++)set(i,next[i]);
        return true;
    }
    bool write(const std::string& path)const{
        auto tmp=path+".tmp";
        std::ofstream out(tmp);
        out<<"COR-A1";
        for(int v:index)out<<' '<<v;
        out<<'\n';
        out.close();
        if(!out)return false;
#ifdef _WIN32
        std::error_code error;
        std::filesystem::rename(tmp,path,error);
        return !error;
#else
        return std::rename(tmp.c_str(),path.c_str())==0;
#endif
    }
};