#pragma once
#include <algorithm>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <vector>
#include <iterator>

// Static triangle surfaces from the very same indexed meshes that GLES draws.
// Moving props, water and thin foliage are excluded. The upright bridge has a
// separate contact plane so the hook can pass through the small iron eyes.
template<class V> struct Solids {
    struct Face {V a,b,c;};
    struct Node {V low,high; int first,count,left,right;};
    std::vector<Face> faces;
    std::vector<Node> nodes;
    static float coord(V v,int k){return k==0?v.x:k==1?v.y:v.z;}
    static V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
    static float sat(float x){return std::clamp(x,0.f,1.f);}
    static float squared(V p){return p.dot(p);}
    static float edgeDistance(V p,V q,V a,V b){
        V d=q-p,e=b-a,v=p-a;
        float dd=d.dot(d),ee=e.dot(e),de=d.dot(e),dv=d.dot(v),ev=e.dot(v);
        float det=dd*ee-de*de;
        float t=det>1.e-12f?sat((de*ev-ee*dv)/det):0.f;
        float u=sat((ev+de*t)/std::max(ee,1.e-15f));
        t=sat((de*u-dv)/std::max(dd,1.e-15f));
        return squared(v+d*t-e*u);
    }
    static bool contact(V p,V q,const Face& f,float r){
        V a=f.a,b=f.b,c=f.c,n=cross(b-a,c-a);
        float h=n.dot(p-a),k=n.dot(q-a),rr=r*r;
        if(h*k>0 && std::min(h*h,k*k)>rr*squared(n))return false;
        float t=h==k?0:sat(h/(h-k));
        V m=p+(q-p)*t;
        if(squared(n)>1.e-16f && cross(b-a,m-a).dot(n)>=0 &&
           cross(c-b,m-b).dot(n)>=0 && cross(a-c,m-c).dot(n)>=0)return true;
        return edgeDistance(p,q,a,b)<rr || edgeDistance(p,q,b,c)<rr || edgeDistance(p,q,c,a)<rr;
    }
    int partition(int start,int count){
        int id=int(nodes.size());
        V lo=faces[start].a,hi=lo;
        for(int i=start;i<start+count;i++){
            const auto& f=faces[i];
            for(V v:{f.a,f.b,f.c}){
                lo={std::min(lo.x,v.x),std::min(lo.y,v.y),std::min(lo.z,v.z)};
                hi={std::max(hi.x,v.x),std::max(hi.y,v.y),std::max(hi.z,v.z)};
            }
        }
        nodes.push_back({lo,hi,start,count,-1,-1});
        if(count>8){
            V size=hi-lo;
            int k=size.x>size.z?0:2;
            if(size.y>coord(size,k))k=1;
            auto begin=faces.begin()+start;
            std::nth_element(begin,begin+count/2,begin+count,[k](const Face& a,const Face& b){
                return coord(a.a+a.b+a.c,k)<coord(b.a+b.b+b.c,k);
            });
            int left=partition(start,count/2),right=partition(start+count/2,count-count/2);
            nodes[id].left=left; nodes[id].right=right;
        }
        return id;
    }
    void load(const char* vertices,size_t bytes,const char* indices,const int* counts){
        faces.clear();nodes.clear();
        for(int mat=0;mat<=20;mat++){
            if(mat<=7 || mat==10 || mat==20){
                auto vertex=[&](int i){
                    uint32_t ix;
                    memcpy(&ix,indices+4*i,4);
                    V p{};
                    if(ix<bytes/28)memcpy(&p,vertices+28*ix,12);
                    return p;
                };
                for(int j=0;j+2<counts[mat];j+=3){
                    Face f{vertex(j),vertex(j+1),vertex(j+2)};
                    V c=(f.a+f.b+f.c)*(1.f/3);
                    if(fabsf(c.x)<51 && fabsf(c.z)<51 && c.y<8)faces.push_back(f);
                }
            }
            indices+=counts[mat]*4;
        }
        // Clear glass stops tools. The open windlass window has no pane.
        static constexpr Face panes[]={
            #include "panes.inc"
        };
        faces.insert(faces.end(),std::begin(panes),std::end(panes));
        if(!faces.empty())partition(0,int(faces.size()));
    }
    bool hit(V a,V b,float r,int id=0)const{
        if(nodes.empty())return false;
        const Node& n=nodes[id];
        float t0=0,t1=1;
        for(int i=0;i<3;i++){
            float p=coord(a,i),d=coord(b,i)-p,lo=coord(n.low,i)-r,hi=coord(n.high,i)+r;
            if(fabsf(d)<1.e-7f){if(p<lo || p>hi)return false;continue;}
            float u=(lo-p)/d,v=(hi-p)/d;
            t0=std::max(t0,std::min(u,v));t1=std::min(t1,std::max(u,v));
            if(t0>t1)return false;
        }
        if(n.left>=0)return hit(a,b,r,n.left) || hit(a,b,r,n.right);
        for(int i=n.first;i<n.first+n.count;i++)if(contact(a,b,faces[i],r))return true;
        return false;
    }
};
