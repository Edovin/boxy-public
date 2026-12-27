# Boxy's picture studio

Boxy is a cardboard box. This folder builds his pictures: small 3D sets in solid colors with crisp shadows, 684 x 716 pixels.
The finished pictures are in `../w`. This repository is public: no names, no private facts, no real people, no brands, neither in a picture nor in the code.

    python3 -m venv v && v/bin/pip install -q bpy==5.3.1 pillow numpy      # about 1 GB
    v/bin/python studio/make.py examples coffee sheep                       # writes out/coffee.jpg, 10 to 20 s each
    v/bin/python studio/look.py words.json                                  # lays the words over them: out/look.png

## A scene
```python
from toon import *
from examples import arcs, ballot, X          # small helpers, if you need them
def umbrella():
    k=N('#5C86D6','#BFE6F2',cam=(0,-9.2,2.6),aim=(0,0,1.6))     # floor color, wall color, camera
    k.box((1.2,.3,1.0),(1.2,.8,2.0),'#F05D5E',.1)               # place (middle), size, color, roundness
    k.boxy((-1.2,-.7,0),yaw=.05,size=1.1,face='happy',pose='wave',neck='tie')
    return k
```
**Space:** x goes right (-2.5 to 2.5 is in the picture), y goes away from you (things stand between -1.8 and 1), z goes up (0 is the floor, about 4 is the top edge). The wall is at y = 3 (`hz` moves it).
**Keep free for words:** the top (z over 3.1, or the top left for a short title) and the bottom strip (nothing important in front of y = -1.8).

**Shapes** (all take a color like '#F05D5E', shading comes by itself; `k.solid(c)` is a color with no shading, for screens, print, lights):
`box(loc,size,c,r,rot=)` · `ball(loc,r,c,scale=,rot=)` · `lathe(loc,[(radius,height),...],c,rot=)` for cups, pots, hats, bells · `tube([points],r,c,taper=)` for arms, handles, ropes · `line([points],r,c)` a thin flat stroke (mouth, lines) · `plate([(x,z),...],thickness,c,loc=,rot=,r=,smooth=)` a flat cut-out standing up · `quad([4 points],c)` · `mesh(points,faces,c,smooth=)` · `text('MON',loc,size,k.solid(c))` only for a word that is part of a thing (MONDAY on a calendar) · `with k.group(loc,rot,scale):` moves everything inside it.
**Faces for things:** `eyes(x,y,z,r,gap,look=(sideways,up),lid=0..0.5,lidc=color of the thing,sad=)` · `brow(x,y,z,gap,w,tilt)` tilt over 0 is angry, under 0 worried · a mouth is a `line` of 3 points. y must be a little in front of the thing's front side.

**Boxy** `k.boxy(loc,yaw,size,face,pose,wear=,neck=,hat=,shut=)`: this is his fixed look, never change his shape or colors.
- face: happy smile smirk shock stare angry evil sad sleepy dead think awe panic wink cool star cry suspicious
- pose: stand wave hips jump sit run think sneak fall, or change single points (`rh=(x,y,z)` right hand, `lh`, `re`, `le` elbows, `lf`, `rf` feet; his box is 1 wide, y is up here, z comes towards you)
- yaw between -0.35 and 0.12: further to the right his face falls into shade. 2.75 shows his back.
- wear: pajamas, suit, sweater · neck: 'tie' or a color · hat: a function that gets the kit and draws on top of his head · shut=True closes his lid with tape
- lying on his side: `rx=(0,.12,1.38),ground=False,up=.5` (see nap in examples.py)

## What makes a good one
1. The joke comes first, and the picture tells it. Without the words you should already smile.
2. Boxy need not be the star. A thing with eyes, a will and a grudge is often funnier (a tired fridge, a lonely axe, sheep on strike). Then Boxy reacts from the side, or is not there.
3. One big thing, one small reaction, few colors: a floor, a wall, one strong color for the hero that differs from both.
4. Give the hero 40 to 60% of the picture. Real proportions are boring.
5. Look at every picture before it goes out. Usual faults: something floats, a hand is not on the thing, a thing covers the free top, two things have the same color, Boxy's face is dark.
6. Now and then a surprise in another style: `K` from kit.py in place of `N` gives soft clay with real light (see clay_coffee).
