# A day in old space posters: a planet with a hoop, a sun on its day off, Mount Laundry, a passenger for the saucer, one single letter.
from toon import *
from examples import arcs, INK, WH
from day_20261228 import hand
from day_20261231 import drop
def spark(k,x,z,s,c,y=2.8):
    "a poster star with four points"
    k.nosh.append(k.plate([(math.sin(i*TAU/8)*(s if i%2==0 else s*.2),math.cos(i*TAU/8)*(s*1.25 if i%4==0 else s if i%2==0 else s*.2)) for i in range(8)],.01,k.solid(c),loc=(x,y,z),r=0))
def halo(k,x,z,rings,y=2.95):
    "flat discs behind one another, the biggest first: (radius, color)"
    for i,(r,c) in enumerate(rings): k.nosh.append(k.lathe((x,y-.012*i,z),[(r,0),(0,0)],k.solid(c),rot=(math.pi/2,0,0),sub=0,n=96))
def sky(k,seed,n,c,lo=.6,hi=5):
    r=random.Random(seed)
    for i in range(n): k.nosh.append(k.ball((r.uniform(-3.6,3.6),2.86,r.uniform(lo,hi)),r.uniform(.012,.03),k.solid(c)))
def planet(k,top,R,c,y=.2): return k.ball((0,y,top-R),R,c)
def hoop():
    k=N('#1E2560','#1E2560',cam=(0,-9.2,2.6),aim=(0,0,1.55)); x=.55
    halo(k,x,1.9,[(3.0,'#2A3480'),(2.3,'#3A479E'),(1.65,'#4F60BD')]); sky(k,3,60,'#DCE6FF')
    for a,b,s in((-2.5,3.0,.2),(2.85,3.3,.16),(-2.9,1.5,.13)): spark(k,a,b,s,'#FFE08A')
    planet(k,.42,6,['#3FB6A8','#2F9C92','#227A78','#1A5F64'])
    for a,b,r in((-2.1,-1.2,.3),(-.5,-1.5,.2),(2.2,-1.1,.26)): k.ball((a,b,.42-(6-math.sqrt(36-a*a-(b-.2)**2))),r,k.solid('#227A78'),(1.3,.8,.05))
    # the one who does her exercises
    C=['#FFB14A','#F58F2E','#FFCB7A','#F58F2E','#FFB14A','#E97A2B','#FFB14A']; zc=1.98; R=.98
    with k.group((x,0,zc),(0,.13,0),1):
        for i in range(7):
            a0,a1=-math.pi/2+math.pi*i/7,-math.pi/2+math.pi*(i+1)/7
            k.lathe((0,0,0),[(math.cos(a0+(a1-a0)*j/6)*R,math.sin(a0+(a1-a0)*j/6)*R) for j in range(7)],C[i],sub=0)
        k.lathe((0,0,0),[(R*.84,.56),(R*.9,.58),(R*.75,.8),(R*.66,.78)],'#FFFFFF',sub=0)
        k.eyes(0,-.93,.3,.2,.25,(-.2,.1),lid=.18,lidc='#F58F2E',flat=.5); k.brow(0,-1.02,.55,.25,.11,-.07,INK,.03)
        k.plate([(-.17,.05),(0,.02),(.17,.05),(.12,-.13),(0,-.18),(-.12,-.13)],.02,k.solid('#6B2217'),loc=(0,-1.0,.0),r=.01,smooth=True); k.box((0,-1.03,.015),(.26,.02,.06),k.solid('#FFFFFF'),.01)
        # arms up, out of the way
        for q in(-1,1): k.tube([(q*.85,-.1,.3),(q*1.28,-.15,.42),(q*1.18,-.2,.98)],.085,'#E97A2B'); k.ball((q*1.17,-.2,1.03),.16,'#E97A2B'); k.tube([(q*1.19,-.2,.82),(q*1.18,-.2,.9)],.115,'#FFFFFF',smooth=False)
    for q in(-1,1):
        k.tube([(x+q*.34,0,1.2),(x+q*(.46 if q>0 else .34),-.05,.8),(x+q*.38,-.1,.55)],.1,'#E97A2B'); k.ball((x+q*.4,-.25,.52),.19,'#F0435A',(.9,1.4,.62)); k.box((x+q*.4,-.25,.43),(.34,.5,.07),'#FFFFFF',.03)
    with k.group((x,0,zc-.34),(.3,.2,0),1):
        for a,b,c in((1.34,1.5,'#8FE3DA'),(1.5,1.74,'#FFF3CF'),(1.74,1.9,'#F25C7A')): k.lathe((0,0,0),[(a,-.045),(b,-.045),(b,.045),(a,.045),(a,-.045)],c,sub=0,n=90)
    for r,a0,a1 in((2.1,math.pi+.15,math.pi+.5),(2.32,math.pi+.22,math.pi+.44)): k.nosh.append(k.line([(x+math.cos(a0+(a1-a0)*i/8)*r,-.9,zc-.35+math.sin(a0+(a1-a0)*i/8)*r*.55) for i in range(9)],.03,'#FFFFFF'))
    for a,b,t in((-.95,3.0,-.5),(1.0,3.02,.5),(-1.2,2.62,-.9)): drop(k,x+a,-.5,b,.065,'#8FE3FF',t)
    # her trainer
    X=-1.6; M=['#F3F1FF','#D9D6EE','#A9A5CC','#8480AE']
    k.ball((X,-.6,1.12),.52,M); [k.ball((X+a,-.6-math.sqrt(max(0,.27-a*a-b*b)),1.12+b),r,k.solid('#B5B0D6'),(1,.25,1)) for a,b,r in((-.33,-.18,.09),(.28,.32,.07),(.1,-.38,.06))]
    k.eyes(X+.06,-1.08,1.22,.13,.16,(.35,.2),lid=.3,lidc='#A9A5CC'); k.brow(X+.06,-1.15,1.4,.16,.08,.05,INK,.024)
    k.lathe((X,-.6,1.48),[(.42,0),(.4,.14),(.25,.27),(0,.3)],'#F0435A'); k.ball((X+.1,-.98,1.52),.3,'#F0435A',(1,.8,.16))
    k.ball((X+.1,-1.16,.95),.1,'#FFD23F'); k.box((X+.22,-1.2,.98),(.2,.1,.09),'#FFD23F',.02)
    for q in(0,1,2): k.nosh.append(k.line([(X+.45,-1.2,.98+(q-1)*.07),(X+.62,-1.2,.98+(q-1)*.17)],.02,'#FFFFFF'))
    k.tube([(X+.46,-.7,1.05),(X+.7,-.85,1.25),(X+.62,-.95,1.5)],.05,M); k.ball((X+.62,-.97,1.53),.09,M); k.tube([(X-.46,-.7,1.05),(X-.7,-.8,.85),(X-.45,-.95,.78)],.05,M); k.ball((X-.44,-.96,.78),.09,M)
    for q in(-1,1): k.tube([(X+q*.18,-.6,.68),(X+q*.2,-.62,.35)],.055,M); k.ball((X+q*.2,-.72,.3),.11,M,(1,1.4,.65))
    return k
def puffs(k,L,c,rnd=0):
    for a,b,z,r in L: k.ball((a,b,z),r,c)
def lazy_sun():
    k=N('#5B5FA8','#F7B7A0',cam=(0,-9.2,2.3),aim=(0,0,1.55)); x=.25; W=['#FFFFFF','#F4F2FF','#CBC9EA','#A9A7D6']
    k.nosh.append(k.box((0,2.96,.6),(14,.02,2.4),k.solid('#8E7FC0'),0)); k.nosh.append(k.box((0,2.97,2.0),(14,.02,1.2),k.solid('#C79AC0'),0))
    halo(k,x,2.1,[(2.75,'#FBC6A0'),(2.2,'#FFD69A')],y=2.92)
    # a pillow
    puffs(k,[(x-1.25,.7,2.25,.5),(x-.7,.8,2.62,.5),(x+.1,.85,2.75,.5),(x+.8,.8,2.6,.5),(x+1.3,.7,2.2,.48)],['#E4E0FF','#D2CDF5','#ABA5DC','#8D87C6'])
    # the boss of the weather
    Y=['#FFE06A','#FFC72E','#F0A21E','#CC7D18']
    for i in range(14):
        a=i/14*TAU; k.plate([(-.19,0),(.19,0),(.05,.42),(-.05,.42)],.14,'#F58F2E',loc=(x+math.sin(a)*1.02,.25,1.85+math.cos(a)*.98),rot=(0,0,0) if 0 else (0,a,0),r=.04)
    k.ball((x,.1,1.85),1.06,Y)
    k.eyes(x-.02,-.88,1.86,.23,.34,(.3,.05),lid=.0,flat=.45)
    k.nosh and None
    for q in(-1,):
        k.ball((x-.36,-.92,1.86),.27,Y,(1,.5,1)); k.line([(x-.56,-1.06,1.84),(x-.36,-1.1,1.78),(x-.17,-1.07,1.84)],.032,INK)
    k.brow(x-.02,-1.0,2.17,.34,.13,-.03,'#B5651D',.032)
    k.line([(x-.2,-1.03,1.43),(x-.02,-1.06,1.47),(x+.16,-1.03,1.43)],.032,INK)
    for q in(-1,1): k.ball((x+q*.66,-.72,1.55),.17,k.solid('#FF9A5C'),(1,.3,.7))
    # sleeping mask pushed up
    with k.group((x-.02,-.74,2.5),(-.55,.1,0),1):
        k.plate([(-.62,.12),(-.3,.2),(0,.13),(.3,.2),(.62,.12),(.6,-.1),(.3,-.2),(0,-.06),(-.3,-.2),(-.6,-.1)],.1,'#5B3FB0',r=.04,smooth=True)
        for q in(-1,1): k.line([(q*.32-.14,-.11,.03),(q*.32,-.12,-.05),(q*.32+.14,-.11,.03)],.022,'#FFFFFF')
    k.tube([(x-.6,-.72,2.52),(x-.9,-.2,2.48),(x-1.0,.3,2.42)],.04,'#5B3FB0'); k.tube([(x+.58,-.72,2.45),(x+.86,-.2,2.4),(x+.95,.3,2.36)],.04,'#5B3FB0')
    # the blanket, and it drips
    r=random.Random(4)
    puffs(k,[(x-2.0,-.3,1.0,.4),(x-1.45,-.55,1.05,.52),(x-.8,-.8,.95,.5),(x-.15,-.9,.92,.5),(x+.5,-.85,.95,.52),(x+1.15,-.65,1.02,.54),(x+1.75,-.35,.98,.42),(x-1.0,-.2,.75,.5),(x,-.2,.7,.5),(x+1,-.2,.75,.5)],W)
    for q in(-1,1): 
        k.tube([(x+q*1.0,-.3,1.5),(x+q*.95,-.9,1.62),(x+q*.55,-1.25,1.45)],.08,Y)
        k.ball((x+q*.52,-1.3,1.38),.15,Y); [k.ball((x+q*(.44+.08*j),-1.4,1.3),.05,Y,(.9,.8,1.5)) for j in range(3)]
    for i in range(24):
        a=-1.95+i*.17; z=.1+.34*((i*7)%5)/4
        for j in(0,1): k.nosh.append(k.line([(x+a+j*.05,-.95,z+j*.3-.1),(x+a+j*.05+.03,-.95,z+j*.3+.1)],.02,'#DDF6FF',smooth=False))
    for a,b,s in((-.9,-.6,.75),(.9,-.5,.85)): k.nosh.append(k.ball((x+a,b,.004),s,k.solid('#7C86CC'),(1,.4,.005)))
    # somebody who has been waiting since seven
    X,Y_=-1.78,-.75; P=['#4FA3E0','#3585C6','#25649C','#1C4C7C']; z=1.66
    k.ball((X,Y_,z),.33,P,(1,.95,1.1)); k.ball((X,Y_-.16,z-.08),.25,'#F4F2FF',(.9,.75,.95)); k.eyes(X+.03,Y_-.3,z+.14,.105,.12,(.4,.1),lid=.42,lidc=P,flat=.6)
    k.lathe((X+.05,Y_-.38,z+.02),[(.075,0),(0,.2)],'#F58F2E',rot=(math.pi/2,0,.3),sub=0)
    for a in(-.07,.02,.1): k.tube([(X+a*.5,Y_,z+.33),(X+a*1.5,Y_,z+.42),(X+a*2+.05,Y_-.03,z+.36)],.025,P)
    k.tube([(X+.28,Y_-.1,z+.02),(X+.46,Y_-.3,z-.16),(X+.3,Y_-.45,z-.2)],.055,P); k.lathe((X+.28,Y_-.5,z-.2),[(0,0),(.12,0),(.12,.05),(0,.05)],'#FFFFFF',rot=(math.pi/2,0,0),sub=0); k.line([(X+.28,Y_-.57,z-.13),(X+.28,Y_-.57,z-.2),(X+.34,Y_-.57,z-.2)],.012,INK)
    return k
def shirt(k,loc,rot,c,s=1,stripes=None):
    with k.group(loc,rot,s):
        k.plate([(-.16,.42),(-.3,.44),(-.62,.2),(-.48,.0),(-.32,.12),(-.32,-.5),(.32,-.5),(.32,.12),(.48,.0),(.62,.2),(.3,.44),(.16,.42),(0,.32)],.09,c,r=.04)
        for z in(stripes and(-.02,-.2,-.38) or ()): k.box((0,-.1,z),(.64,.02,.08),k.solid(stripes),0)
def sock(k,loc,rot,c,t,s=1):
    with k.group(loc,rot,s): k.tube([(0,0,.42),(0,0,.1),(.06,0,-.06),(.34,0,-.12)],.12,c); k.tube([(0,0,.38),(0,0,.5)],.145,t,smooth=False); k.ball((.34,0,-.12),.125,t)
def laundry():
    k=N('#0F3B40','#0F3B40',cam=(0,-9.2,2.2),aim=(0,0,1.6)); sky(k,12,70,'#FFF3CF')
    for a,b,s in((-2.6,3.2,.17),(.2,3.0,.12),(2.9,1.7,.15)): spark(k,a,b,s,'#FFFFFF')
    halo(k,2.15,3.0,[(1.05,'#1B5358'),(.82,'#27696B')]); k.nosh.append(k.ball((2.05,2.5,2.9),.6,'#3F86E0')) 
    for a,b,p,q in((-.15,.15,.26,.2),(.22,-.15,.2,.26),(-.28,-.25,.14,.1)): k.nosh.append(k.ball((2.05+a,2.5-math.sqrt(.34-a*a-b*b),2.9+b),1,k.solid('#8BD45A'),(p,.05,q)))
    # the mountain
    C=['#F0435A','#FFC93C','#F7F1E1','#5DA9E9','#F58F2E','#FF9CC2','#8BD45A','#A18FF2']; r=random.Random(21)
    k.ball((.1,.5,0),1,'#C9BFA6',(2.5,1.0,1.28))
    n=0
    for j in range(5):
        m=[13,11,8,6,3][j]
        for i in range(m):
            a=math.pi*(1.04+(i+.5*(j%2))/m*.94); e=j/5*1.42; q=math.cos(e); X=.1+math.cos(a)*2.42*q; Y=.5+math.sin(a)*1.15*q; Z=1.22*math.sin(e)+.08; n+=1
            k.ball((X,Y,Z),.42,C[(i*3+j*5)%8],(1.15,.75,.62),rot=(r.uniform(-.3,.3),r.uniform(-.7,.7),r.uniform(-.4,.4)))
    shirt(k,(-1.35,-.95,.62),(-.55,-.5,.1),'#5DA9E9',.95,'#FFFFFF'); shirt(k,(1.55,-.85,.66),(-.55,.55,-.1),'#F0435A',.95)
    sock(k,(-.3,-1.1,.66),(-.35,.25,0),'#FFFFFF','#8BD45A',1.0); sock(k,(.6,-1.12,.62),(-.35,-.35,0),'#3A2A78','#FFC93C',.95)
    # the brave one
    L=(-.45,-.1,1.24); s=.86; p=(.82,.3,.2); k.boxy(L,yaw=.02,size=s,face='star',rh=p,re=(.86,-.2,.2),lh=(-.55,-.34,.24),le=(-1,-.12,.08))
    hx_=hand(L,.02,s,p); bx,bz=L[0],L[2]+.98*s
    k.nosh.append(k.tube([(bx+math.cos(i*TAU/48)*.73,-.1,bz+.03+math.sin(i*TAU/48)*.73) for i in range(48)],.028,k.solid('#E9FBFF'),cyc=True))
    k.nosh.append(k.ball((bx,.55,bz+.03),.76,k.solid('#2E7B82'),(1,.02,1)))
    for a0,a1,R in((2.2,2.75,.6),(2.9,3.02,.6)): k.nosh.append(k.line([(bx+math.cos(a0+(a1-a0)*i/8)*R,-.75,bz+.03+math.sin(a0+(a1-a0)*i/8)*R) for i in range(9)],.032,'#FFFFFF'))
    k.box((bx,.36,L[2]+.62),(.7,.3,.75),'#F7F1E1',.08)
    # the flag
    fx,fy=hx_[0]+.02,hx_[1]-.02; k.tube([(fx,fy,.95),(fx,fy,3.02)],.04,'#FFFFFF',smooth=False); k.ball((fx,fy,3.05),.075,'#FFC93C'); k.ball(hx_,.1,B['limb'])
    with k.group((fx+.66,fy,2.62),(0,.05,0),1.12):
        k.plate([(-.55,.3),(.55,.3),(.58,-.02),(.2,-.34),(.1,-.36),(0,-.16),(-.1,-.36),(-.2,-.34),(-.58,-.02)],.05,'#FFFFFF',r=.03); k.box((0,-.045,.26),(1.1,.04,.1),'#F0435A',.01)
        for a,b in((-.34,.06),(0,.07),(.34,.06),(-.17,-.14),(.17,-.14)): k.ball((a-.035,-.06,b),.05,k.solid('#F0435A'),(1,.2,1)); k.ball((a+.035,-.06,b),.05,k.solid('#F0435A'),(1,.2,1)); k.plate([(-.08,0),(.08,0),(0,-.1)],.01,k.solid('#F0435A'),loc=(a,-.06,b-.01),r=0)
    return k
def cow():
    k=N('#4E9B54','#3B2A78',cam=(0,-9.2,2.0),aim=(0,0,1.62)); x=.35; W=['#FFFFFF','#FBF6EE','#D6CFE2','#B3AACB']; D='#3A2A33'
    sky(k,9,55,'#FFE9F6',1.2); [spark(k,a,b,s,'#FFD0E6') for a,b,s in((-2.7,2.7,.17),(2.95,2.0,.15))]
    for a,r,c in((-2.4,1.9,'#2E6B58'),(2.6,2.1,'#2E6B58'),(.2,2.0,'#37805A')): k.nosh.append(k.ball((a,2.7,-.7),r,k.solid(c),(1.6,.05,.75)))
    # the taxi
    z=3.02; S=['#E8EEF8','#B9C6DC','#8595B5','#66759A']
    k.nosh.append(k.plate([(-.62,z-.2),(.62,z-.2),(1.45,.02),(-1.45,.02)],.01,k.solid('#F6EE8A'),loc=(x,1.5,0),r=0)); k.nosh.append(k.plate([(-.4,z-.2),(.4,z-.2),(.95,.02),(-.95,.02)],.01,k.solid('#FFF9C2'),loc=(x,1.45,0),r=0))
    k.nosh.append(k.ball((x,.6,.012),1.35,k.solid('#CFE07A'),(1,.5,.006)))
    for o in(k.lathe((x,.5,z),[(.55,-.2),(.95,-.12),(1.55,.0),(1.5,.06),(.8,.2),(.55,.24),(0,.24)],S),k.ball((x,.5,z+.2),.5,['#BFF3EE','#9BE6E0','#69BDC4','#4C98A8'],(1,1,.66))): k.nosh.append(o)
    for i in range(7): a=math.pi*(1.08+i*.14); k.nosh.append(k.ball((x+math.cos(a)*1.25,.5+math.sin(a)*1.25,z-.02),.085,k.solid(['#FFC93C','#F25C9A'][i%2])))
    # the passenger, sitting on her suitcase
    y=-.35; T=['#F58F2E','#E97A2B','#B9551F','#8E3D1B']
    with k.group((x*.12,y*.12,.36),(0,0,0),.88):
        with k.group((x,y,.62),(0,-.05,0),1):
            k.box((0,.05,.0),(1.35,.62,.72),T,.12); [k.box((q*.42,-.27,0),(.1,.03,.72),'#FFE08A',.01) for q in(-1,1)]; k.tube([(.68,0,.14),(.84,0,.12),(.84,0,-.12),(.68,0,-.14)],.045,'#5A2410')
            k.plate([(-.15,.1),(.15,.1),(.15,-.1),(-.15,-.1)],.01,k.solid('#8FE3DA'),loc=(.05,-.28,-.1),rot=(0,.2,0),r=0)
        zb=1.42
        k.ball((x,y,zb),.52,W,(1,.85,1.02)); k.ball((x,y-.28,zb-.16),.34,'#FFC2CC',(1,.6,.85))
        k.ball((x+.33,y-.24,zb+.15),.2,D,(.85,.7,1.1)); k.ball((x-.4,y-.15,zb-.1),.18,D,(.6,.8,1.2))
        for q in(-1,1): k.tube([(x+q*.28,y-.25,1.12),(x+q*.34,y-.55,1.0),(x+q*.34,y-.6,.66)],.12,W); k.lathe((x+q*.34,y-.6,.45),[(.15,0),(.13,.2),(0,.2)],D,sub=0)
        k.tube([(x+math.cos(i*TAU/20)*.34,y-.05+math.sin(i*TAU/20)*.3,zb+.5) for i in range(20)],.17,'#35B4C6',cyc=True)
        hz_=2.3
        with k.group((x,y-.05,hz_),(0,.1,0),1):
            k.ball((0,0,0),.4,W,(.95,.85,1.0)); k.ball((.2,-.16,.14),.24,D,(.85,.8,1)); k.ball((0,-.3,-.2),.3,'#FFB3BF',(1.1,.7,.68))
            for q in(-1,1):
                k.ball((q*.11,-.5,-.17),.035,k.solid('#A8485E'),(1,.5,1.2)); k.ball((q*.5,0,.14),.2,W if q<0 else D,(1,.4,.5),rot=(0,q*.3,0)); k.tube([(q*.2,0,.34),(q*.3,0,.46),(q*.27,-.02,.56)],.055,'#FFE08A',taper=[1.2,1,.4])
            k.eyes(0,-.34,.13,.135,.165,(-.3,-.05),lid=.48,lidc='#E6DDF0',flat=.6); k.line([(-.1,-.5,-.3),(0,-.52,-.33),(.12,-.5,-.28)],.018,'#A8485E')
        # her ticket
        k.tube([(x-.45,y-.1,1.62),(x-.85,y-.25,1.4),(x-.92,y-.4,1.78)],.1,W); k.lathe((x-.93,y-.42,1.74),[(.13,0),(.12,.18),(0,.18)],D,sub=0)
        with k.group((x-.97,y-.45,2.15),(0,-.18,0),1): k.box((0,0,0),(.66,.03,.38),'#FFFFFF',.01); k.box((-.24,-.02,0),(.14,.02,.38),k.solid('#F0435A'),0); [k.box((.1,-.02,.09-j*.1),(.36-.1*(j==2),.01,.035),k.solid('#8A86B8'),0) for j in range(3)]
        k.tube([(x+.45,y-.1,1.62),(x+.72,y-.25,1.35),(x+.5,y-.55,1.18)],.1,W); k.ball((x+.48,y-.57,1.16),.13,D)
    # left behind
    k.boxy((-1.62,-.75,0),yaw=.1,size=.92,face='awe',pose='stand',rh=(.5,.1,.5),re=(.85,-.25,.2),lh=(-.5,.1,.5),le=(-.85,-.25,.2))
    r=random.Random(3)
    for i in range(20):
        a,b=r.uniform(-2.7,2.7),r.uniform(-1.9,1.2)
        for q in(-1,0,1): k.tube([(a,b,0),(a+q*.06,b,.14)],.015,'#6FBF62',taper=[1,.3])
    for a,b in((2.05,-1.0),(2.35,-.6),(-2.5,-1.5)): k.tube([(a,b,0),(a,b,.22)],.02,'#6FBF62'); [k.ball((a+math.cos(t)*.06,b-.01,.26+math.sin(t)*.06),.045,k.solid('#FFFFFF')) for t in(0,1.26,2.5,3.77,5)]; k.ball((a,b-.05,.26),.04,k.solid('#FFC93C'))
    return k
def dino(k,loc,yaw,s,c,belly,look,mouth,arms,lid=0):
    with k.group(loc,(0,0,yaw),s):
        k.tube([(0,.35,.85),(.8,.6,.45),(1.5,.5,.22),(2.0,.3,.34)],.42,c,taper=[1.3,.9,.5,.12])
        k.ball((0,0,1.05),.72,c,(1,.95,1.12)); k.ball((0,-.24,.98),.56,belly,(.92,.9,1.12)); k.tube([(0,0,1.5),(0,-.02,2.0)],.42,c,smooth=False)
        for q in(-1,1): k.ball((q*.5,-.05,.5),.34,c,(.85,1,1.1)); k.tube([(q*.52,-.05,.35),(q*.52,-.1,.1)],.17,c); k.ball((q*.54,-.25,.11),.24,c,(1,1.35,.5)); [k.ball((q*.54+(j-1)*.14,-.55,.09),.06,k.solid('#FFF3CF')) for j in range(3)]
        with k.group((0,-.1,2.3),(0,.06,0),1):
            k.box((0,0,.1),(1.16,1.0,.72),c,.28,seg=8); k.box((0,-.42,-.06),(1.0,.75,.5),c,.22,seg=8)
            for q in(-1,1): k.ball((q*.16,-.8,.1),.04,k.solid(INK)); k.ball((q*.3,-.34,.48),.25,c)
            k.eyes(0,-.46,.52,.2,.3,look,lid=lid,lidc=c,flat=.6)
            if mouth=='calm': k.line([(-.34,-.8,-.14),(0,-.82,-.18),(.34,-.8,-.12)],.026,INK); [k.plate([(-.05,0),(.05,0),(0,-.11)],.02,k.solid('#FFFFFF'),loc=(a,-.83,-.17),r=.005) for a in(-.2,.18)]
            else: k.ball((0,-.76,-.12),.2,k.solid('#5A1220'),(1.3,.3,.8)); [k.plate([(-.05,0),(.05,0),(0,-.1)],.02,k.solid('#FFFFFF'),loc=(a,-.83,-.0),r=.005) for a in(-.12,.12)]
        for z,y in((2.78,.15),(2.35,.5),(1.85,.6)): k.ball((0,y,z),.2,'#F58F2E',(.4,.8,1))
        for i,a in enumerate(arms): k.tube(a,.09,c); k.ball(a[-1],.12,c)
def one_email():
    k=N('#8E3B2E','#F2803A',cam=(0,-9.2,2.3),aim=(0,0,1.6)); G=['#4FC0A0','#2FA084','#1F7A6C','#175C56']
    halo(k,-1.25,2.35,[(4.2,'#F58F45'),(3.2,'#F9A655'),(2.25,'#FDBE6C'),(1.4,'#FFD88C')])
    k.nosh.append(k.plate([(-1.5,0),(1.5,0),(.42,1.6),(-.42,1.6)],.01,k.solid('#B04E38'),loc=(2.7,2.8,0),r=0)); k.nosh.append(k.plate([(-.42,1.61),(.42,1.61),(.47,1.4),(.25,1.1),(.08,1.3),(-.15,.95),(-.3,1.3),(-.48,1.35)],.01,k.solid('#FFD23F'),loc=(2.7,2.78,0),r=0))
    for a,r in((-3,.9),(-1.6,.6),(.3,.7)): k.nosh.append(k.ball((a,2.85,0),r,k.solid('#B04E38'),(1.5,.02,.6)))
    dino(k,(.95,-.1,0),-.2,1.0,G,'#C9F0C2',(-.45,.08),'calm',[[(-.55,-.35,1.45),(-.85,-.7,1.3),(-.52,-.98,1.42)],[(.5,-.35,1.45),(.62,-.75,1.25),(.28,-.95,1.2)]],lid=.2)
    # a mug for the nerves
    k.lathe((.3,-1.15,1.36),[(0,0),(.17,0),(.18,.06),(.18,.36),(.15,.36),(.14,.28),(0,.28)],'#FFFFFF',sub=0); k.tube([(.13,-1.15,1.64),(-.02,-1.15,1.6),(-.02,-1.15,1.46),(.13,-1.15,1.43)],.035,'#FFFFFF')
    # it is coming
    with k.group((-1.28,-.3,2.15),(0,.5,0),1):
        for n,(s_,c) in enumerate(((1.0,'#E8442E'),(.8,'#FF8A2A'),(.6,'#FFD23F'))):
            yy=.5-.08*n; k.nosh.append(k.plate([(math.cos(t*TAU/40)*.98*s_,math.sin(t*TAU/40)*.8*s_-.12) for t in range(40)],.01,k.solid(c),loc=(0,yy,0),r=0))
            for bx,h,w in((-.68,.95,.3),(-.3,1.35,.34),(.12,1.1,.32),(.48,1.4,.32),(.76,.8,.22)):
                L=[(w*(1-t/10)**.75,t/10*h) for t in range(11)]; f=lambda q,t:(bx+q+.16*math.sin(t*2.6/h),t-.05)
                k.nosh.append(k.plate([((f(q,t))[0]*s_,(f(q,t))[1]*s_) for q,t in L]+[((f(-q,t))[0]*s_,(f(-q,t))[1]*s_) for q,t in L[-2::-1]],.01,k.solid(c),loc=(0,yy,0),r=0))
        k.box((0,0,-.1),(1.3,.14,.86),['#FFFFFF','#FFFFFF','#E6DCEB','#CFC2DB'],.05); k.line([(-.6,-.09,.28),(0,-.12,-.14),(.6,-.09,.28)],.03,'#B9A9C9',smooth=False)
        for q in(-1,1): k.line([(q*.6,-.09,-.48),(q*.2,-.1,-.05)],.018,'#CFC2DB',smooth=False)
        k.ball((.62,-.14,.3),.26,'#F0435A',(1,.5,1)); k.text('1',(.62,-.31,.3),.4,k.solid('#FFFFFF'),rot=(math.pi/2,-.5,0),th=.005)
    # two who take it badly
    Y=['#FFD75E','#F6BB2E','#C98A22','#99651A']; V=['#C79AF0','#A878DC','#7C52B0','#5C3A8A']
    up=lambda:[[(q*.5,-.3,1.4),(q*.95,-.35,1.75),(q*.85,-.4,2.3)] for q in(-1,1)]
    dino(k,(-1.72,-.9,0),.15,.42,Y,'#FFF3CF',(.35,.45),'aah',up()); dino(k,(-.6,-1.15,0),-.1,.36,V,'#F0E0FF',(-.3,.5),'aah',up())
    return k
