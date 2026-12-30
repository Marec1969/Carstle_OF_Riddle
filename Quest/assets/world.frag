#version 300 es
precision highp float;
precision highp sampler2DShadow;
in vec2 tex;
in vec3 pigment;
uniform vec2 expression;
uniform vec4 feet;
in vec3 world;
in vec3 norm;
in float tone;
in vec3 shadowCoord;
uniform vec3 eye;
#ifdef FIXED_MATERIAL
const int mat=FIXED_MATERIAL;
#else
uniform highp int mat;
#endif
uniform sampler2D forestMap,roadMap,diffuseMap,normalMap,sky;
uniform sampler2DShadow shadowMap;
uniform bool bake,coverage;
uniform float time;
uniform float bridgeAngle;
uniform bool srgb;
out vec4 color;
vec3 environment(vec3 d){
    return texture(sky,vec2(.59+atan(d.x,d.z)*.159155,.5-asin(clamp(d.y,-1.,1.))*.31831)).rgb;
}
void main(){
    bool actor=mat==13 || mat==14 || mat==28;
    vec4 albedo=actor?vec4(pigment,1.):texture(diffuseMap,tex);
#ifndef FIXED_MATERIAL
    if(bake){
        if(mat==8 && albedo.a<.45)discard;
        color=vec4(1.);
        return;
    }
#endif
    if(mat==8 || mat==11 || mat==15){
        mediump vec3 rgb=albedo.rgb;
        float alpha=albedo.a;
        if(mat==11){
            float u=tex.x*6.;
            float t=tex.y;
            float seed=fract(floor(u)*.618);
            float lean=(1.-t)*(seed-.5)*.81;
            float width=max(.045,fwidth(u)*.52);
            float blade=.33*t-abs(fract(u)-.5-lean);
            alpha=smoothstep(-width,width,blade)*smoothstep(seed*.48,seed*.48+.12,t);
            alpha*=1.-smoothstep(6.,16.,distance(world,eye));
            rgb=mix(vec3(.58,.58,.29),vec3(.19,.21,.08),t)*tone;
        }else if(mat==8){
            alpha=smoothstep(.22,.74,alpha);
            rgb*=vec3(1.16,1.12,.93)*tone;
        }
        // DEV_BEGIN
        if(mat==15 && tone>9.){
            float row=abs(tex.y*840.-135.-70.*(tone-10.));
            if(row<33. && tex.x>.035 && tex.x<.965){
                rgb=mix(rgb,vec3(.69,.46,.14),.45*(1.-smoothstep(.2,.8,rgb.r)));
                if(tex.x<.045)rgb=vec3(1.,.79,.41);
            }
        }
        // DEV_END
        if(mat!=15){
            float sun=texture(shadowMap,shadowCoord-vec3(0.,0.,.00058));
            rgb*=vec3(.48,.53,.64)+vec3(.59,.435,.28)*sun;
        }
        if(!coverage && alpha<.45)discard;
        color=vec4(srgb?pow(rgb,vec3(2.2)):rgb,coverage?alpha:1.);
        return;
    }
    vec3 incident=world-eye;
    vec3 dir=normalize(incident);
    vec3 n=normalize(norm);
    if(dot(n,dir)>0.)n=-n;
    mediump vec3 base=albedo.rgb;
    float complexion=0.;
    if(actor){
        float weave=texture(normalMap,tex*3.7).g;
        base=pigment*(.72+.54*weave);
        if(tone < -4.){
            base=pigment*(.92+.16*weave);
        }else if(mat==28 && tone>3.){
            base=mix(pigment,textureLod(diffuseMap,tex,max(0.,log2(length(incident)*3.2))).rgb,.86);
        }else if(mat==28 && tone>.001){
            vec2 p=tex;
            vec2 uv=vec2(634.+p.x*5310.-p.y*135.,510.-p.y*5330.);
            float width=.062-.014*smoothstep(.052,.109,-p.y);
            float mask=(1.-smoothstep(width-.011,width+.001,abs(p.x)))*
                       smoothstep(-.116,-.098,p.y)*(1.-smoothstep(.059,.086,p.y));
            float lod=max(0.,log2(max(.01,length(incident))*6.8));
            vec3 face=textureLod(diffuseMap,uv/1254.,lod).rgb;
            float ex=abs(abs(p.x)-.031);
            float lid=(1.-smoothstep(.012,.019,ex))*(1.-smoothstep(.004,.009,abs(p.y)));
            if(expression.x>.01 && lid>0.){
                vec3 closed=textureLod(diffuseMap,vec2(645.+p.x*1560.,318.-p.y*1600.)/1254.,lod).rgb;
                closed*=.89-.55*(1.-smoothstep(.00035,.00125,abs(p.y+.003-ex*ex*10.)));
                face=mix(face,closed,lid*smoothstep(.01,.94,expression.x));
            }
            complexion=tone;
            vec3 temple=pigment*(.96+.05*weave);
            base=mix(temple,face,mask*tone);
        }else if(mat==14 && tone>3.){
            base=mix(pigment,textureLod(diffuseMap,tex,max(0.,log2(length(incident)*2.8))).rgb,.91);
        }else if(mat==14 && abs(tone)>.001){
            // Frontal landmarks in the independent 1254 px portrait maps.
            bool lina=tone<0.;
            vec2 p=tex;
            vec2 centre=lina?vec2(635.,537.):vec2(627.,508.);
            vec2 scale=lina?vec2(5700.,-5810.):vec2(5780.,-5700.);
            float width=.065-.015*smoothstep(.058,.101,-p.y);
            float mask=(1.-smoothstep(width-.009,width+.003,abs(p.x)))*
                       (1.-smoothstep(.059,.078,p.y))*smoothstep(-.107,-.094,p.y);
            vec2 uv=centre+p*scale;
            // Keep the eye corners fixed during each blink.
            float ex=abs(abs(p.x)-.0315);
            float lid=(1.-smoothstep(.013,.019,ex))*(1.-smoothstep(.004,.01,abs(p.y)));
            float close=smoothstep(.02,.93,expression.x)*lid;
            vec2 shut=vec2(uv.x,280.-p.y*3700.);
            float lod=max(0.,log2(max(.01,length(incident))*7.7));
            uv.x-=1.4*exp(-pow(abs(p.y+.04)*58.,2.));
            vec3 face=textureLod(diffuseMap,uv/1254.,lod).rgb;
            if(close>0.){
                vec3 closed=textureLod(diffuseMap,shut/1254.,lod).rgb;
                closed*=.87-.63*(1.-smoothstep(.00025,.0013,abs(p.y+.003-ex*ex*11.)));
                face=mix(face,closed,close);
            }
            complexion=abs(tone);
            base=mix(pigment*.93,face,mask*complexion);
        }else if(tone>.001){
            vec2 p=tex;
            float skin=tone*(1.-smoothstep(.037,.058,abs(p.x)+.29*max(0.,-p.y-.022)))*smoothstep(-.096,-.078,p.y)*(1.-smoothstep(.046,.077,p.y));
            float mouth=exp(-pow(abs((p.y+.069)*55.),2.))* (1.-smoothstep(.018,.035,abs(p.x)));
            if(mat==13)p.y+=mouth*(p.y+.069)*(.95-1.42*expression.y);
            float lid=(1.-smoothstep(.002,.012,abs(p.y)))*(1.-smoothstep(.012,.022,abs(abs(p.x)-.031)));
            p.y+=lid*expression.x*.018;
            vec2 uv=vec2(304.+736.*p.x+120.*p.y,131.-724.*p.y+136.*p.x);
            uv.x-=1.4*exp(-pow(abs(p.y+.04)*58.,2.));
            vec3 face=textureLod(diffuseMap,uv/1254.,max(0.,log2(length(incident)*.93))).rgb;
            // Balance baked light on the nose across the sculpted centre line.
            float nose=(1.-smoothstep(.013,.025,abs(p.x)))*(1.-smoothstep(.012,.029,abs(p.y+.036)));
            vec2 opposite=uv+vec2(-1472.,-272.)*p.x;
            face=mix(face,textureLod(diffuseMap,opposite/1254.,max(0.,log2(length(incident)*.93))).rgb,.5*nose);
            base=mix(base,face*1.14,skin);
        }
    }
    if(mat==0 || mat==1 || mat==3 || mat==4 || mat==17 || mat==26){
        vec3 dx=dFdx(world),dy=dFdy(world);
        vec2 stx=dFdx(tex),sty=dFdy(tex);
        vec3 t=normalize(dx*sty.y-dy*stx.y);
        vec3 b=normalize(dy*stx.x-dx*sty.x);
        vec3 relief=texture(normalMap,tex).rgb*2.-1.;
        n=normalize(n+(.57-.34*smoothstep(3.,16.,length(incident)))*(t*relief.x-b*relief.y)*sign(stx.x*sty.y-stx.y*sty.x));
    }
    if(mat==2 || mat==7){
        float variation=texture(normalMap,world.xz*.054).g;
        base*=vec3(.88,1.10,.79)*(.84+variation*.49);
    }
    if(mat==2){
        float farBlend=smoothstep(38.,80.,length(world.xz));
        vec3 fields=mix(vec3(.32,.43,.22),vec3(.69,.64,.34),smoothstep(.26,.65,texture(normalMap,world.xz*.008).g));
        base=mix(base,fields,farBlend*.84);
        if(world.z>16.57 && world.z<92. && abs(world.x)<max(3.,1.4*(world.z-24.))){
            float t=max(world.z-21.,0.);
            float center=t<15.?.045*t*t:10.125+1.35*(t-15.)+4.*(cos((t-15.)*.15)-1.);
            float width=1.5+smoothstep(22.,36.,world.z)*.43;
            float border=abs(world.x-center)+.35*(albedo.g-.4);
            float weight=(1.-smoothstep(width-.28,width+.14,border))*(1.-smoothstep(70.,92.,world.z));
            vec3 gravel=texture(roadMap,world.xz*.295).rgb;
            float rut=abs(abs(world.x-center)-.78+.09*(gravel.g-.4));
            float track=1.-smoothstep(.064,.225,rut);
            base=mix(base,gravel*(1.34+.23*track),weight);
        }
        base*=texture(forestMap,clamp(.5+world.xz/256.,.002,.998)).r;

    }
    if(mat==12)base=vec3(.16,.29,.16)+.27*albedo.rgb;
    if(mat==0)base*=mix(vec3(.48,.57,.42),vec3(1.),smoothstep(0.,2.,world.y));

    if(mat==3){
        float dry=smoothstep(.04,1.44,world.y+.66*(base.g-.5));
        float paving=max(smoothstep(10.49,10.65,world.z),smoothstep(.85,.98,n.y));
        base*=mix(vec3(.54,.63,.49),vec3(1.),max(dry,.76*paving));
    }
    if(mat==16){
        if(tone>2.){
            float grain=texture(normalMap,tex*3.4).g;
            float mottling=texture(normalMap,pigment.yz*4.3).r;
            base=vec3(.49,.29,.16)*(.50+.65*grain+.40*mottling);
            float seam=abs(pigment.y+.061+.002*cos(pigment.z*95.));
            float aa=max(.0002,fwidth(seam));
            float thread=1.-smoothstep(.00035,.00055+aa,seam);
            float stitch=smoothstep(-.1,.3,sin(pigment.z*1070.));
            base=mix(base,vec3(.78,.55,.31),thread*stitch*smoothstep(.004,.012,pigment.x));
            // A darker inset on the sides of each finger, plus two knuckle folds.
            float fingers=smoothstep(.076,.095,-pigment.y);
            float across=abs(fract(pigment.z/.020)-.5);
            base*=1.-.26*fingers*smoothstep(.31,.5,across);
            float foldDist=abs(abs(pigment.y+.121)-.0105);
            base*=1.-.19*fingers*(1.-smoothstep(.0003,.0018,foldDist));
            base*=tone>3.2?.46:.333333;
        }else base*=vec3(.77,.54,.35);
    }
    if(mat==22)base=vec3(.18,.16,.135);
    if(mat==17)base*=vec3(1.02,.83,.62);
    if(mat==10 || mat==18 || mat==27){
        float patina=albedo.g;
        base=mix(vec3(.092,.099,.106),vec3(.29,.215,.156),patina);

    }
    if(mat==19)base=vec3(.37,.26,.15)*(.78+.36*albedo.r);
    if(mat==6 && world.z>11.8 && world.z<17.5)
        base*=mix(vec3(.39,.52,.49),vec3(1.),smoothstep(-.51,-.22,world.y+.12*(base.r-.5)));
    if(mat==20)base=vec3(.91,.068,.018);
    if(mat==21)base*=vec3(1.,.84,.59);

    float sun=texture(shadowMap,shadowCoord-vec3(0.,0.,.00058));
    if(mat==9){
        // Fixed, symmetric PCF taps in light space. No per-frame jitter.
        vec3 p=shadowCoord-vec3(0.,0.,.00058);
        vec2 stepUV=vec2(.72)/vec2(textureSize(shadowMap,0));
        sun=.25*(texture(shadowMap,p+vec3(stepUV,0.))+
                 texture(shadowMap,p-vec3(stepUV,0.))+
                 texture(shadowMap,p+vec3(stepUV.x,-stepUV.y,0.))+
                 texture(shadowMap,p-vec3(stepUV.x,-stepUV.y,0.)));
    }
    sun=mix(sun,1.,smoothstep(40.,48.,length(world.xz)));
    // Ray against the rotating deck. Only the moving deck occludes the moat.
    if((mat==9 || mat==7 || mat==3 || mat==6) && abs(world.x)<7. && world.z>6. && world.z<16.7){
        vec2 axis=vec2(sin(bridgeAngle),cos(bridgeAngle));
        vec2 normal=vec2(axis.y,-axis.x);
        vec2 rel=world.yz-vec2(0.,12.6);
        float denom=dot(normal,vec2(.38,.77));
        if(abs(denom)>.001){
            float d=-dot(normal,rel)/denom;
            float along=dot(rel+d*vec2(.38,.77),axis);
            float margin=max(abs(along-2.)-2.,abs(world.x+.513*d)-1.5);
            if(d>0.)sun*=smoothstep(-.025,.025,margin);
        }
    }
    float light=max(0.,dot(n,vec3(.513,.38,.77)));

    mediump vec3 rgb=base*(actor?1.:tone)*(vec3(.48,.53,.64)+vec3(.87,.64,.41)*sun*light);
    if((actor && tone< -4.) || (mat==16 && tone>2.)){
        float wrap=clamp((dot(n,vec3(.513,.38,.77))+.29)/1.29,0.,1.);
        float gloss=pow(max(0.,dot(n,normalize(vec3(.513,.38,.77)-dir))),18.);
        rgb=base*(actor?1.:tone)*(vec3(.63,.61,.64)+vec3(.62,.49,.38)*sun*wrap)
            +sun*gloss*vec3(.075,.052,.034);
    }
    if(mat==14 || mat==28){
        // Softer sky fill over the eye sockets and the side away from the sun.
        float wrap=clamp((dot(n,vec3(.513,.38,.77))+.38)/1.38,0.,1.);
        rgb=mix(rgb,base*(vec3(.72,.72,.74)+vec3(.53,.43,.32)*sun*wrap),complexion);
    }
    if(mat==10 || mat==18 || mat==27){
        float polish=pow(max(0.,dot(n,normalize(vec3(.513,.38,.77)-dir))),24.);
        rgb+=sun*polish* .28*vec3(1.,.86,.64);
    }
    if(mat==9){
        vec2 wave=texture(normalMap,tex*.48+vec2(time*.013,0.)).xy-.5;
        wave+=texture(normalMap,tex.yx*.22+vec2(0.,time*.009)).xy-.5;
        vec3 ripple=normalize(vec3(wave.x*.19,1.,wave.y*.19));
        vec3 reflected=environment(reflect(dir,ripple));
        rgb=mix(vec3(.085,.245,.21),reflected,.11+.61*pow(1.-abs(dir.y),4.))*(.63+sun*.37);
    }
    if((mat==2 || mat==3 || mat==6 || mat==7 || mat==17) && world.z>11.9 && world.z<25. && abs(world.x)<5.){
        vec2 a=world.xz-feet.xy,b=world.xz-feet.zw;
        float contact=min(dot(a,a),dot(b,b));
        rgb*=.52+.48*smoothstep(.01,.29,contact);
        // Project soft companion silhouettes along the low sun onto the approach.
        if(world.z>12. && world.z<24. && abs(world.x)<5.){
            vec2 axis=vec2(.5547,.83205);
            vec2 run=-vec2(dot(a,axis),dot(b,axis));
            vec2 lateral=abs(vec2(dot(a,axis.yx*vec2(1.,-1.)),dot(b,axis.yx*vec2(1.,-1.))));
            vec2 shade=(1.-smoothstep(vec2(.12),vec2(.35),lateral))*
                       smoothstep(vec2(-.12),vec2(.25),run)*(1.-smoothstep(vec2(3.2),vec2(4.),run));
            rgb*=1.-.39*max(shade.x,shade.y)*sun;
        }
    }
    if(world.z<14. && world.z>8. && abs(world.x)<4.4 && world.y<4.4){
        vec3 delta=vec3(abs(world.x),world.y,world.z)-vec3(2.34,2.1,10.84);
        float fire=1.+.065*sin(time*8.+world.x)+.046*sin(time*13.);
        float d2=dot(delta,delta);
        rgb+=base*vec3(1.,.43,.11)*fire*max(0.,dot(n,-delta))*(1.-smoothstep(1.,5.,d2))/(.19+d2);
        if(mat==23)rgb=mix(vec3(1.,.27,.032),vec3(1.,.96,.52),tex.y*fire);
        if(mat==24)rgb=vec3(1.,.59,.23)*(.68+.28*tex.y);
    }
    if(mat==9 || (world.z>12. && world.z<17. && world.y<.5))
        rgb=mix(rgb,vec3(.57,.62,.65),.14*(1.-smoothstep(-.56,.5,world.y))*smoothstep(2.,11.,length(incident)));
    if(mat==25)rgb=vec3(.24,.98,.69);
    float haze=smoothstep(26.,165.,length(incident));
    rgb=mix(rgb,vec3(.70,.65,.62),haze*.94);
    color=vec4(srgb?pow(max(rgb,vec3(0.)),vec3(2.2)):rgb,1.);
}

