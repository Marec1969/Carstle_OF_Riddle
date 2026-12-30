"""Picker dimensions in metres from the hook origin."""
LENGTH = 5.05
TAIL = 0.55
GRIP = LENGTH - TAIL

def shaft(tube, wood, iron):
    tube(wood,(0,0,.19),(0,0,LENGTH),.027,.031,1.35,14)
    for i in range(6):
        z=GRIP-.1425+i*.053
        tube(iron,(0,0,z),(0,0,z+.02),.033,.033,.8,12)
