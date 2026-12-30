#version 300 es
precision highp float;
in vec2 ndc;
uniform mat3 view;
uniform vec4 projection;
uniform sampler2D sky;
uniform bool srgb;
out vec4 color;
void main(){
    vec3 d=normalize(transpose(view)*vec3((ndc+projection.zw)/projection.xy,-1.));
    vec3 rgb=textureLod(sky,vec2(.59+atan(d.x,d.z)*.159155,.5-asin(clamp(d.y,-1.,1.))*.31831),0.).rgb;
    color=vec4(srgb?pow(rgb,vec3(2.2)):rgb,1.);
}
