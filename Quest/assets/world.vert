#version 300 es
layout(location=0) in vec3 position;
layout(location=1) in vec2 uv;
layout(location=2) in vec3 normal;
layout(location=3) in float shade;
uniform vec3 eye;
uniform mat3 view;
uniform vec4 projection;
uniform bool bake;
uniform bool miniature;
#ifdef FIXED_MATERIAL
const int mat=FIXED_MATERIAL;
#else
uniform int mat;
#endif
uniform int hint;
uniform float bridgeAngle;
uniform vec3 origin;
uniform vec4 orientation;
uniform float handedness, curl;
uniform mat4 joints[14];
uniform vec2 expression;
uniform vec2 gait;
uniform float time;
out vec3 pigment;
vec3 rotated(vec3 v){
    return v+2.*cross(orientation.xyz,cross(orientation.xyz,v)+orientation.w*v);
}
out vec2 tex;
out vec3 world;
out vec3 norm;
out float tone;
out vec3 shadowCoord;
vec3 shadowPosition(vec3 p){
    return vec3(dot(p,vec3(.83205,0.,-.5547))/49.,
                dot(p,vec3(-.211,.925,-.316))/49.,
                -dot(p,vec3(.513,.38,.77))/65.);
}
// Hand coordinates are common to bare hands and leather gloves.
mat2 hinge(float a){
    return mat2(cos(a),-sin(a),sin(a),cos(a));
}
void freeHand(inout vec3 p,inout vec3 n,float squeeze){
    float t=-p.y;
    if(shade>=5. && shade<=8.){
        int k=int(shade)-5;
        float start=vec4(.074,.077,.075,.068)[k];
        float len=vec4(.078,.083,.077,.064)[k];
        float rest=.12+.055*float(k);
        // Distal first so child rotations inherit their parent hinge.
        for(int j=2;j>=0;--j){
            float pivot=start+len*vec3(.11,.45,.71)[j];
            float a=mix(rest*vec3(1.,1.45,.8)[j],vec3(1.12,1.53,.94)[j],squeeze);
            mat2 rot=hinge(a*smoothstep(pivot-.007,pivot+.007,t));
            vec2 centre=vec2(0.,-pivot);
            p.xy=centre+rot*(p.xy-centre);
            n.xy=rot*n.xy;
        }
    }else if(shade==9.){
        float u=smoothstep(.03,.104,t);
        mat2 rot=hinge(-u*(.2+.65*squeeze));
        vec2 centre=vec2(-.012,.02);
        p.xz=centre+rot*(p.xz-centre);
        n.xz=rot*n.xz;
        p.y-=u*.009*squeeze;
        p.x-=u*.012*squeeze;
        p.z-=u*.023*squeeze;
    }
}
// Follow the circumference of the shaft. The wrist stays at the cuff
// while the finger pads and the opposing thumb close around the wood.
void grasp(inout vec3 p,inout vec3 n){
    float t=-p.y;
    float a=clamp((t-.078)/.041,-.38,2.25);
    float radius=.041+p.x;
    vec2 arc=radius*vec2(cos(a),sin(a));
    vec2 wrist=vec2(.058+p.x-.013*smoothstep(0.,.065,t),t-.078);
    p.xy=mix(wrist,arc,smoothstep(.051,.084,t));
    n.xy=hinge(-a)*vec2(n.x,-n.y);
    if(shade==9.){
        float u=smoothstep(.02,.104,t);
        // Keep the thumb pad below the shaft, opposed to the fingers.
        float x=position.x+.02*u;
        float angle=1.07+.4*u;
        p.xy=vec2(.048-.084*u,-.073+.045*u-.006*sin(u*3.14159))+
             vec2(-cos(angle),-sin(angle))*x;
        n.xy=hinge(angle)*vec2(normal.x,-normal.y);
        p.z-=.021*u;
    }
}
void main(){
    pigment=vec3(1.);
    tex=uv;
    world=position;
    norm=normal;
    tone=shade;
    if(mat==15 && hint>=0)tex.y=(tex.y+float(hint))/7.;
    if(mat==26 || mat==27)world.y+=origin.y;
    if(mat==13 || mat==14 || mat==28){
        mat4 joint=joints[int(uv.x)];
        vec3 local=position;
        if(mat==14 && uv.x==1.)local*=1.04;
        if(uv.x==0. && position.y<-.105){
            float hem=smoothstep(.105,.435,-position.y);
            local.z+=hem*position.z*(.25+.64*gait.x+.39*gait.y);
            local.z+=.028*hem*sin(38.*position.x+time*5.)*gait.x;
        }
        if(uv.x==0. && mat==14 && position.y<-.105){
            local.z+=smoothstep(.105,.6,-position.y)*(.105+.055*gait.y);
        }
        bool isHand=uv.x==4. || uv.x==10.;
        if(isHand){
            float side=uv.x==4.?-1.:1.;
            vec3 rest=position,rn=normal,g=position,gn=normal;
            freeHand(rest,rn,.06);
            rest.x*=side;
            rn.x*=side;
            grasp(g,gn);
            vec3 closed=vec3(-side*g.z,g.x-.068,g.y+.032);
            vec3 cn=vec3(-side*gn.z,gn.x,gn.y);
            closed.z+=.039*(1.-smoothstep(.0,.075,-position.y));
            if(curl<0.){
                closed=vec3(-side*g.z,-g.y-.028,g.x-.03);
                cn=vec3(-side*gn.z,-gn.y,gn.x);
            }
            local=mix(rest,closed,abs(curl));
            norm=mix(rn,cn,abs(curl));
        }
        if(uv.x==1. && shade==2.){
            local.y-=expression.y*.009*(1.-smoothstep(-.108,-.058,local.y));
        }
        world=(joint*vec4(local,1.)).xyz;
        norm=mat3(joint)*norm;
        pigment=mod(floor(uv.y/vec3(65536.,256.,1.)),256.)/255.;
        tex=position.xy+position.z*vec2(.56,.33);
        tone=0.;
        if(isHand){
            tone=-5.;
            tex=position.xy+position.z*vec2(.62,.27);
        }else if(mat==28 && shade==4.){
            tone=4.;
            float a=atan(position.x,position.z+.015);
            float t=clamp((position.y+.075)/.216,0.,1.);
            tex=vec2(.49+.305*sin(a+.29*sin(5.*t)),.013+.089*(1.-t)+.01*sin(a*7.+t*5.));
        }else if(mat==28 && shade==2.){
            tone=smoothstep(.011,.047,position.z);
            tex=position.xy;
        }else if(mat==14 && shade==4.){
            tone=4.;
            // Use the entire top hairline strip around the head, keeping the
            // part in front. The texture must never sample forehead or ears.
            float a=atan(position.x,position.z+.014);
            float t=clamp((position.y-.054)/.081,0.,1.);
            tex=vec2(.5+sin(a)*.265,.082-.078*t+.007*sin(a*7.+t*3.));
        }else if(mat==14 && shade>=2.){
            tex=position.xy;
            tone=smoothstep(.017,.051,position.z);
            if(shade==3.)tone=-tone;
        }else if(shade==2.){
            tex=position.xy;
            tone=smoothstep(.042,.077,position.z);
        }
    }else if(mat==25){
        world=origin+position;
        world.y=.047-.235*max(0.,length(world.xz)-22.);
    }else if(mat==23){
        world.x+=.048*(1.-uv.y)*sin(time*7.+position.x*5.);
        world.y+=.028*(1.-uv.y)*sin(time*13.+position.x);
    }else if(mat==19){
        float span=position.z;
        vec3 anchor=vec3(0.,3.05,10.4);
        vec3 lip=vec3(0.,3.88*sin(bridgeAngle),12.6+3.88*cos(bridgeAngle));
        vec3 along=normalize(lip-anchor);
        norm=vec3(normal.x,normal.y*along.z,-normal.y*along.y);
        world=mix(anchor,lip,span)+vec3(position.x,position.y*along.z,-position.y*along.y);
    }else if(mat>=15 && mat<=22 && mat!=20){
        vec3 local=position;
        // DEV_BEGIN
        if(mat==15 && hint<=-2){
            local.y*=4.1015625;
            tone=10.+float(-hint-2);
        }
        // DEV_END
        if(miniature && (mat==21 || mat==22)){
            local=(local-vec3(0.,0.,2.55))*vec3(.16,.16,.056);
        }
        if(mat==16){
            bool glove=shade>=5. && shade<=11.;
            if(shade==12.){tone=.48;tex=position.xy;}
            bool onPole=curl>1.;
            if(glove){
                tex=position.xy*6.+position.z*vec2(2.1,3.8);
                pigment=position;
                tone=shade==11.?3.45:3.;
                if(onPole){
                    grasp(local,norm);
                }else{
                    freeHand(local,norm,curl);
                    vec3 socket=vec3(0.,0.,.026)+vec3(.962,0.,-.275)*local.x+
                        vec3(.15,.839,.526)*local.z+vec3(.23,-.546,.805)*local.y;
                    local=mix(socket,vec3(local.x,local.z,local.y+.032),smoothstep(.0,.034,-local.y));
                    norm=norm.xzy;
                }
            }else if(onPole){
                local.x+=.04;
                local.z+=.056;
                local.yz=vec2(-local.z,local.y);
                norm.yz=vec2(-norm.z,norm.y);
            }
            if(!onPole){
                mat2 wrist=hinge(.20944);
                local.yz=wrist*local.yz;
                norm.yz=wrist*norm.yz;
            }
            local*=abs(handedness);
            local.x*=sign(handedness);
            norm.x*=sign(handedness);
        }
        world=rotated(local)+origin;
        norm=rotated(norm);
    }
    vec3 shadow=shadowPosition(world);
    shadowCoord=shadow*.5+.5;
    vec3 p=view*(world-eye);
    gl_Position=bake ? vec4(shadow,1.) : vec4(p.xy*projection.xy+p.z*projection.zw,-1.0006*p.z-.12004,-p.z);
}
