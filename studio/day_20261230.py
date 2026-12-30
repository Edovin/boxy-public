# A class photo of teeth, a rocket without a plan, a snail who overtakes, a suitcase who is a lamp, vegetables in a spa.
from toon import *
from examples import arcs, INK, WH
from day_20261228 import hand
def shut_eye(k,x,y,z,r,up=1,c=INK,th=.028): k.line([(x-r,y,z),(x,y-.02,z-r*.6*up),(x+r,y,z)],th,c)
class again:
    "go back into a group made before"
    def __init__(s,k,g): s.k=k; s.g=g
    def __enter__(s): s.old=s.k.par; s.k.par=s.g
    def __exit__(s,*a): s.k.par=s.old
def teeth():
    k=N('#E8627E','#2E5BC7',cam=(0,-9.9,2.2),aim=(0,0,1.5)); T=['#FFFFFF','#FFFBEF','#DCD6E8','#B9B0D0']; G='#F58CA0'
    for i in range(9): k.box((-4+i,2.8,2.6),(.5,.2,5.4),'#3A6BDB',.09)
    k.box((0,.05,.38),(7,1.3,.95),G,.4,seg=6)
    for i in range(7): k.ball((-2.88+i*.96,-.25,.72),.46,G,(1,.75,.62))
    def tooth(x,tilt=0,h=1.35,look=(0,0),lid=.0,brow=-.03,smug=0,dz=0,w=.86):
        with k.group((x,-.05,.72+dz),(0,tilt,0),1) as g:
            k.box((0,0,h/2),(w,.7,h),T,.24,seg=8)
            for q in(-1,1): k.ball((q*w*.24,0,h-.1),w*.27,T,(1,1.15,.8))
            k.eyes(0,-.36,h*.64,.135,.19,look,lid=lid,lidc=T,flat=.45)
            if not smug: k.brow(0,-.41,h*.64+.23,.19,.09,brow,INK,.024); k.line([(-.1,-.37,h*.38),(0,-.375,h*.38+.02),(.1,-.37,h*.38)],.02,INK)
        return g
    tooth(-2.1,0,1.35,(.42,0),.3,.035); g=tooth(-1.15,0,1.45,(.42,0),.38,.05)
    with again(k,g): k.mesh([(-.2,-.4,.44),(-.2,-.4,.22),(0,-.42,.33),(.2,-.4,.44),(.2,-.4,.22)],[(0,1,2),(2,4,3)],k.solid('#E8383B')); k.ball((0,-.42,.33),.05,k.solid('#B3202A'))
    # the crooked one
    g=tooth(0,.3,1.6,(0,0),0,smug=1,dz=.05,w=.92)
    with again(k,g):
        k.plate([(-.25,.72),(0,.62),(.25,.72),(.16,.45),(0,.4),(-.16,.45)],.03,k.solid('#7A1230'),loc=(0,-.37,0),r=.01,smooth=True); k.ball((.05,-.42,.42),.12,k.solid('#FF6F8F'),(.85,.4,1.2))
    k.tube([(-.15,-.1,1.6),(-.62,.42,1.95),(-1.08,.45,2.35)],.075,T); k.ball((-1.08,.4,2.4),.12,T)
    for a in(-.13,.13): k.tube([(-1.08+a*.4,.38,2.42),(-1.08+a*1.2,.38,2.78)],.05,T)
    g=tooth(1.36,0,1.4,(-.45,.1),.25,.05)
    with again(k,g):
        for q in(-1,1): k.tube([(q*.19+math.cos(i/16*TAU)*.17,-.5,.9+math.sin(i/16*TAU)*.17) for i in range(16)],.022,k.solid('#E8383B'),cyc=True)
        k.line([(-.03,-.5,.92),(.03,-.5,.92)],.022,'#E8383B')
    g=tooth(2.27,0,1.3,(-.45,0),.35,.035)
    with again(k,g):
        for q in(-1,1): k.ball((.12+q*.17,-.2,1.42),.16,'#FFC93C',(1.15,.6,.85),rot=(0,q*.4,0))
        k.ball((.12,-.28,1.42),.08,'#F59E1B')
    # the slate
    with k.group((-.3,-1.15,.42),(-.12,0,.04),1): k.box((0,0,0),(1.7,.1,.62),'#A8693C',.03); k.box((0,-.055,0),(1.54,.02,.46),k.solid('#24443A'),0); k.text('CLASS OF 32',(0,-.075,0),.22,k.solid('#FFFFFF'),th=.003)
    return k
def star(k,x,y,z,r,c,n=9,s=.5): k.plate([(math.cos(i*math.pi/n)*r*(1 if i%2==0 else s),math.sin(i*math.pi/n)*r*(1 if i%2==0 else s)) for i in range(2*n)],.02,k.solid(c),loc=(x,y,z),r=0)
def rocket():
    k=N('#DCE6FF','#7A2F7C',cam=(0,-9.2,2.1),aim=(0,0,1.6),hz=3.4); r=random.Random(4)
    for i,(x,w,h) in enumerate(((-3.1,1,1.3),(-2.1,.9,.95),(-1.15,.9,1.5),(-.1,1.0,1.0),(.95,.9,1.35),(2.0,1.0,.9),(3.0,.9,1.4))):
        k.box((x,3.2,h/2),(w,.3,h),k.solid('#5C2266'),0); k.mesh([(x-w*.6,3.0,h),(x+w*.6,3.0,h),(x,3.0,h+.45)],[(0,1,2)],k.solid('#F1EDFF'))
        for a in(-.22,.2):
            for b in(.35,.7): 
                if b<h-.15 and r.random()<.75: k.box((x+a,3.0,h-b+.05),(.16,.04,.2),k.solid('#FFD166'),0)
    for i in range(60): k.ball((r.uniform(-3.2,3.2),2.7,r.uniform(.8,2.95)),r.uniform(.018,.04),k.solid('#FFFFFF'))
    for x,y,s in((-2.4,.9,1.0),(2.4,1.0,1.2)): k.ball((x,y,0),s,'#FFFFFF',(1.2,.6,.22))
    x=.55; R='#FF5A3C'; z=.62
    with k.group((x,0,z),(0,.05,0),1):
        k.lathe((0,0,0),[(0,0),(.62,0),(.62,1.62),(0,1.62)],R,sub=0)
        for a in(.12,1.42): k.lathe((0,0,a),[(.635,0),(.635,.16)],'#FFD23F',sub=0)
        k.lathe((0,0,1.58),[(.82,0),(.8,.06),(0,.95)],'#3FC1C9',sub=0); star(k,0,-.62,1.93,.15,'#FFD23F',5)
        k.tube([(.45,.5,1.3),(.5,.5,-.6)],.05,'#D9A066',smooth=False)
        k.eyes(0,-.6,1.02,.22,.26,(.45,-.32),flat=.45); k.brow(0,-.68,1.36,.26,.12,-.07,INK,.03); k.ball((0,-.64,.56),.13,k.solid('#5A1020'),(1,.3,1.25))
        for q in(-1,1): k.tube([(q*.25,0,.05),(q*.25,-.05,-.5)],.07,'#8A2430'); k.ball((q*.25,-.12,-.52),.13,'#8A2430',(1,1.4,.65))
        k.tube([(-.58,-.1,.8),(-.98,-.3,.95),(-.8,-.4,1.35)],.07,R); k.ball((-.78,-.42,1.4),.12,R)
        k.tube([(.58,-.1,.8),(.95,-.3,.7),(1.02,-.45,1.1)],.07,R); k.ball((1.02,-.46,1.15),.12,R)
        for px,pz in((-.72,1.8),(.95,1.9)): k.ball((px,-.5,pz),.07,k.solid('#8FE3FF'),(.8,.5,1.4),rot=(0,.5 if px<0 else -.5,0))
        F=[(.3,-.35,.02),(.6,-.6,-.35),(1.0,-.7,-.4),(1.3,-.7,-.1),(1.42,-.7,.18)]; k.tube(F,.045,'#F4E7C8')
        star(k,1.44,-.76,.26,.36,'#FF9F1C',9); star(k,1.44,-.8,.26,.24,'#FFE66D',8); k.ball((1.44,-.84,.26),.08,k.solid('#FFFFFF'),(1,.3,1))
        for a,d in((.3,.5),(1.2,.55),(2.4,.5),(-.4,.48)): k.ball((1.44+math.cos(a)*d,-.8,.26+math.sin(a)*d),.03,k.solid('#FFE66D'))
    L=(-1.5,-.6,0); s=.95; p=(.86,.12,.35); h=hand(L,.05,s,p)
    k.boxy(L,yaw=.05,size=s,face='happy',rh=p,re=(.9,-.25,.15),le=(-1,-.12,.08),lh=(-.55,-.34,.24),neck='#3FC1C9')
    k.tube([(h[0],h[1]-.05,h[2]-.1),(h[0]+.12,h[1]-.05,h[2]+.42)],.03,'#F4E7C8',smooth=False)
    k.ball((h[0]+.13,h[1]-.06,h[2]+.5),.11,k.solid('#FF9F1C'),(.8,.5,1.5)); k.ball((h[0]+.13,h[1]-.12,h[2]+.47),.06,k.solid('#FFF1B0'),(.8,.5,1.4))
    return k
def snail():
    k=N('#D4553A','#BFE8F7',cam=(0,-9.0,3.2),aim=(0,0,1.45),hz=3.2)
    k.box((0,3.1,.18),(12,.12,.36),k.solid('#5FB25A'),0)
    for i,(a,b,c) in enumerate(((-2.3,1.5,.7),(.1,1.8,.55),(2.4,1.4,.8))): k.ball((a,3.15,.25),1,k.solid('#86CC78'),(b,.02,c))
    for y in(2.1,.95,-.95,-2.6): k.box((0,y,.004),(14,.07,.006),k.solid('#FFF3E6'),0)
    k.box((0,-.72,.012),(12,.34,.012),k.solid('#F08F72'),0); 
    S='#F6C453'; x=.55; Y=-.55
    k.tube([(x-1.35,Y,.08),(x-.7,Y,.2),(x+.3,Y,.24),(x+.95,Y,.36),(x+1.22,Y-.05,.85),(x+1.25,Y-.08,1.3)],.27,S,taper=[.25,.9,1.05,1.1,1.0,1.1])
    k.ball((x+1.25,Y-.1,1.42),.42,S,(1.0,.9,.95))
    P=['#A67BEB','#8656D6','#6238B0','#472589']
    k.lathe((x-.12,Y+.42,1.18),[(0,0),(.7,.02),(.98,.2),(1.0,.45),(.9,.7),(0,.84)],P,rot=(math.pi/2,0,0))
    sp=[(x-.12+math.cos(t)*rr,Y-.4-.02*(1-rr),1.18+math.sin(t)*rr) for t,rr in ((-.6+i*.33,.8-.0245*i) for i in range(31))]; k.tube(sp,.05,k.solid('#E4CFFF'))
    # race number
    with k.group((x-.5,Y-.5,.72),(0,.06,0),1): k.box((0,0,0),(.62,.04,.46),k.solid('#FFFFFF'),0); k.text('7',(0,-.03,0),.42,k.solid('#D8352A'),th=.004)
    # headband, stalks, face
    k.lathe((x+1.25,Y-.1,1.58),[(.4,0),(.405,.14)],'#E8383B',sub=0); k.lathe((x+1.25,Y-.1,1.62),[(.412,0),(.415,.05)],k.solid('#FFFFFF'),sub=0)
    for q in(-1,1): k.tube([(x+1.25+q*.14,Y-.08,1.7),(x+1.25+q*.22,Y-.08,2.15)],.065,S)
    k.eyes(x+1.25,Y-.12,2.28,.2,.23,(-.42,-.12),lid=.35,lidc=S,flat=.7)
    k.line([(x+1.0,Y-.46,1.33),(x+1.15,Y-.49,1.26),(x+1.38,Y-.46,1.42)],.028,INK); k.ball((x+1.5,Y-.38,1.36),.07,k.solid('#F58A5B'),(1,.4,.7))
    for z,l in((1.95,.5),(2.2,.8),(2.45,.55)): k.nosh.append(k.line([(x-1.05-l,Y,z),(x-1.0,Y,z)],.025,'#FFFFFF',smooth=False))
    k.boxy((-1.5,.15,0),yaw=.0,size=1.05,face='dead',pose='sit')
    for a,b in((-2.2,1.62),(-.95,1.75)): k.ball((a,-.3,b),.07,k.solid('#4FB6EE'),(.8,.5,1.4),rot=(0,.4 if a<-1.5 else -.4,0))
    return k
def suitcase():
    k=N('#9A4B3C','#F7DFA6',cam=(0,-9.2,2.2),aim=(0,0,1.62))
    for i in range(12): k.box((-4+i*.75,2.98,3),(.2,.02,6),k.solid('#F2D28C'),0)
    k.box((0,2.95,.14),(12,.1,.28),k.solid('#FFF4DA'),0)
    k.lathe((.1,-.3,0),[(2.35,.01),(0,.01)],k.solid('#C96F55'),sub=0,scale=(1,.62,1)); k.lathe((.1,-.3,0),[(2.05,.016),(0,.016)],k.solid('#E08D6C'),sub=0,scale=(1,.62,1))
    H=['#FF9F7A','#F27F5C','#D9603F','#B04528']; Q='#FFE9A0'
    # the real lamp
    x=-1.4; k.lathe((x,0,0),[(.48,0),(.46,.08),(.07,.13),(.055,2.0),(0,2.0)],'#4B3F72',sub=0); k.lathe((x,0,1.85),[(.72,0),(.46,.95)],H,sub=0); k.lathe((x,0,1.85),[(.725,0),(.7,.09)],k.solid(Q),sub=0)
    k.eyes(x+.04,-.66,2.32,.16,.2,(.45,-.05),lid=.3,lidc=H,sad=-.3,flat=.45); k.brow(x+.04,-.72,2.55,.2,.11,.07,INK,.03); k.line([(x-.1,-.73,2.03),(x+.04,-.74,2.09),(x+.18,-.73,2.03)],.025,INK)
    for q in(-1,1): k.tube([(x,0,1.3),(x+q*.52,-.1,1.15),(x+q*.1,-.15,.82)],.05,'#4B3F72'); k.ball((x+q*.1,-.16,.82),.085,'#4B3F72')
    # the suitcase, who is also a lamp
    x=.75; C='#1F9E9A'; z=1.12
    k.box((x,0,z),(1.65,.75,1.75),C,.2,seg=6)
    for i in(-.62,.62): k.box((x+i,0,z),(.1,.8,1.79),'#17807D',.03)
    for q in(-1,1): k.box((x+q*.55,0,.2),(.16,.3,.16),'#3A3458',.03); k.lathe((x+q*.55-.07,0,.12),[(0,0),(.13,0),(.13,.14),(0,.14)],'#3A3458',rot=(0,math.pi/2,0),sub=0)
    for q in(-1,1): k.tube([(x+q*.22,.1,z+.72),(x+q*.22,.1,z+1.2)],.035,'#D5DBE8',smooth=False)
    k.box((x,.1,z+1.2),(.55,.1,.1),'#3A3458',.04)
    k.lathe((x,.0,2.22),[(.76,0),(.48,.95)],H,sub=0); k.lathe((x,.0,2.22),[(.765,0),(.74,.09)],k.solid(Q),sub=0)
    k.tube([(x+.52,-.55,2.25),(x+.52,-.55,1.85)],.013,k.solid('#4B3F72'),smooth=False); k.ball((x+.52,-.55,1.82),.05,'#FFC93C')
    k.eyes(x-.02,-.4,1.5,.2,.26,(.35,.42),flat=.45); k.brow(x-.02,-.46,1.8,.26,.11,-.06,INK,.028) 
    k.ball((x-.02,-.42,1.08),.075,k.solid('#0C3B3A'),(1,.4,1.1)); arcs(k,x-.02,-.43,1.08,.13,'#0C6B69',0,TAU,.018)
    for px,pz in((x-1.0,1.85),(x+1.02,1.6),(x-.98,1.4)): k.ball((px,-.3,pz),.07,k.solid('#3FA9E8'),(.8,.5,1.4),rot=(0,.4 if px<x else -.4,0))
    with k.group((x-.32,-.4,.62),(0,.2,0),1): k.lathe((0,0,0),[(.21,0),(0,.0)],k.solid('#FFF4DA'),rot=(math.pi/2,0,0),sub=0); k.lathe((0,-.01,0),[(.16,0),(0,.0)],k.solid('#FF7A5C'),rot=(math.pi/2,0,0),sub=0); k.box((0,-.02,-.05),(.32,.01,.05),k.solid('#FFF4DA'),0)
    k.box((x+.28,-.385,.62),(.46,.02,.3),k.solid('#FFC93C'),0,rot=(0,-.14,0)); k.plate([(-.14,-.08),(.14,-.08),(.03,.09)],.005,k.solid('#2E5BC7'),loc=(x+.28,-.4,.62),rot=(0,-.14,0),r=0)
    # it whistles
    for a,b in((x+1.08,2.25),(x+1.3,2.72)): k.ball((a,-.3,b),.085,k.solid('#4B3F72'),(1.2,.4,.9)); k.line([(a+.09,-.3,b),(a+.09,-.3,b+.32),(a+.23,-.3,b+.24)],.02,'#4B3F72',smooth=False)
    return k
def chef(k):
    W=['#FFFFFF','#FFFFFF','#DDE3F0','#C2CBE0']; k.lathe((0,0,-.05),[(.33,0),(.33,.32),(0,.32)],W,sub=0)
    for i in range(6): a=i/6*TAU; k.ball((math.cos(a)*.24,math.sin(a)*.2,.42),.22,W)
    k.ball((0,0,.55),.27,W)
def soup():
    k=N('#2F7D5B','#B9E08A',cam=(0,-8.8,4.3),aim=(0,.0,1.25),hz=2.4); x=.55; 
    for i in range(12): k.box((-4+i*.8,2.38,3),(.03,.02,6),k.solid('#A6D073'),0)
    for j in range(6): k.box((0,2.38,.5+j*.7),(12,.02,.03),k.solid('#A6D073'),0)
    # stove and flames
    k.box((x,0,.1),(3.5,2.5,.2),'#3A3F55',.06); r=random.Random(2)
    for i in range(11): a=math.pi+i/10*math.pi; k.lathe((x+math.cos(a)*1.25,math.sin(a)*1.16,.2),[(0,0),(.13,.04),(.17,.13),(.11,.28),(.04,.42),(0,.52)],k.solid('#FF9F1C'),sub=0); k.lathe((x+math.cos(a)*1.4,math.sin(a)*1.32,.2),[(0,0),(.07,.03),(.085,.08),(.04,.2),(0,.28)],k.solid('#FFE66D'),sub=0)
    k.lathe((x,0,.2),[(1.0,0),(1.0,.4),(.9,.4)],'#22253A',sub=0)
    z=.62; R='#E23B3F'
    k.lathe((x,0,z),[(0,0),(1.32,0),(1.42,.12),(1.45,1.0),(1.52,1.02),(1.52,1.1),(1.36,1.1),(1.34,.7)],R,sub=0)
    for q in(-1,1): k.tube([(x+q*1.42,-.25,z+.72),(x+q*1.8,-.22,z+.77),(x+q*1.8,.22,z+.77),(x+q*1.42,.25,z+.72)],.09,'#8A1F2B')
    k.lathe((x,0,z+.92),[(1.37,0),(0,0)],k.solid('#FFC15A'),sub=0); T=z+.92
    for a,b,s in((-.9,-.75,.12),(.1,-1.0,.09),(.95,-.7,.11),(.5,-.95,.06),(-.4,-1.05,.06),(1.1,.0,.08)): k.lathe((x+a,b,T+.005),[(s,0),(s*.72,0)],k.solid('#FFE3A8'),sub=0)
    # carrot with sunglasses
    c='#FF8A2B'; X=x-.72
    k.lathe((X,.1,T-.5),[(0,0),(.3,.1),(.38,.8),(.4,1.25),(.3,1.45),(0,1.5)],c); 
    for a in(-.4,0,.4): k.tube([(X,.1,T+.95),(X+a*.5,.1,T+1.12),(X+a*.9,.1,T+1.26)],.07,'#4CAF50',taper=[1,1.3,.6])
    for q in(-1,1): k.box((X+q*.17,-.32,T+.56),(.28,.06,.19),k.solid('#2B1A2E'),.02); k.line([(X+q*.17-.07,-.36,T+.53),(X+q*.17,-.36,T+.61)],.014,'#FFFFFF')
    k.line([(X-.3,-.31,T+.63),(X+.3,-.31,T+.63)],.025,'#2B1A2E'); k.line([(X-.1,-.32,T+.34),(X,-.34,T+.27),(X+.12,-.32,T+.36)],.026,INK)
    # potato with cucumber slices
    X=x+.12; c='#D9A566'; k.ball((X,-.1,T+.22),.44,c,(1.02,.85,1.05)); W='#FFFFFF'
    for q in(-1,1): k.ball((X+q*.18,-.45,T+.36),.135,k.solid('#3F9B4B'),(1,.3,1)); k.ball((X+q*.18,-.48,T+.36),.108,k.solid('#CDEFA6'),(1,.3,1)); [k.ball((X+q*.18+math.cos(i*2.1)*.045,-.515,T+.36+math.sin(i*2.1)*.045),.013,k.solid('#7FBF5A')) for i in range(3)]
    k.line([(X-.13,-.48,T+.13),(X,-.49,T+.06),(X+.13,-.48,T+.13)],.026,INK)
    k.lathe((X,-.02,T+.55),[(.38,0),(.42,.1),(.33,.24),(0,.32)],'#F58BB8'); k.ball((X+.05,-.22,T+.84),.16,'#F58BB8',(1.2,.9,.8))
    # mushroom, asleep
    X=x+.9; k.lathe((X,.1,T-.2),[(0,0),(.27,0),(.25,.7),(0,.7)],'#FFF1DC'); k.lathe((X,.1,T+.42),[(0,-.05),(.44,0),(.42,.18),(.25,.4),(0,.46)],'#A8693C')
    for q in(-1,1): shut_eye(k,X+q*.1,-.2,T+.3,.055)
    k.line([(X-.05,-.2,T+.15),(X,-.21,T+.12),(X+.05,-.2,T+.15)],.02,INK)
    for a in((-.18,.72),(.14,.66)): k.ball((X+a[0],-.2,T+a[1]),.07,k.solid('#FFF1DC'),(1,.5,.8))
    # duck
    X=x+.62; k.ball((X,-.8,T+.09),.15,'#FFD23F',(1.3,.9,.8)); k.ball((X-.1,-.82,T+.27),.105,'#FFD23F'); k.ball((X-.21,-.86,T+.26),.05,'#FF7A2B',(1.3,.8,.6)); k.ball((X-.13,-.92,T+.3),.018,k.solid(INK))
    L=(-1.62,-.75,0); s=1.0; p=(.72,1.12,.3); h=hand(L,.1,s,p)
    k.boxy(L,yaw=.1,size=s,face='evil',rh=p,re=(1.0,.2,.2),le=(-1,-.12,.08),lh=(-.55,-.34,.24),hat=chef)
    with k.group((h[0]+.02,h[1]-.05,h[2]+.05),(0,1.95,0),.9): k.lathe((0,0,-.1),[(0,0),(.17,0),(.13,.42),(0,.42)],'#FFFFFF',sub=0); k.lathe((0,0,.32),[(.14,0),(.12,.12),(0,.17)],'#8FA0BF',sub=0)
    for i in range(12): k.ball((h[0]+.52+r.uniform(-.1,.12),h[1]-.02,h[2]-.2-r.uniform(0,.6)),.03,k.solid('#FFFFFF'))
    return k
