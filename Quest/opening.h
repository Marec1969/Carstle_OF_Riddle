#pragma once

struct Hand {
    XrSpace grip{},aim{};
    XrAction pose{},point{},squeeze{},trigger{};
    XrPosef transform{};
    bool visible=false;
    float curl=0,triggerValue=0;
};

struct FriendPosition {float x,z;};
constexpr FriendPosition friends[]={{-.21f,23.5f},{1.13f,23.38f}};
constexpr float introDelay=.75f, subtitleDuration=5.0f;

XrQuaternionf withYaw(XrQuaternionf q,float yaw){
    float s=sinf(yaw*.5f),c=cosf(yaw*.5f);
    return {c*q.x+s*q.z,c*q.y+s*q.w,c*q.z-s*q.x,c*q.w-s*q.y};
}
