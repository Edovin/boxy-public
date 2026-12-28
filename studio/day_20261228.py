# Dog walk with a cloud, a signpost that will not decide, the school disco problem, a statue with mail, a washing machine with a secret.
from toon import *
from examples import arcs, INK, WH
def hand(loc,yaw,size,p,foot=1.0):
    "where a hand of Boxy (point p of his pose) ends up in the picture"
    x,y,z=p[0]*size,-p[2]*size,(p[1]+foot)*size; c,s=math.cos(yaw),math.sin(yaw); return (loc[0]+x*c-y*s,loc[1]+x*s+y*c,loc[2]+z)
def cloud_dog():
    k=N('#7D93A8','#B9CCD6',cam=(0,-9.2,3.6),aim=(0,0,1.65))
    k.box((0,2.2,.08),(12,1.6,.16),'#93A7B8',.02)
    for x in(-2.6,-.9,.8,2.5): k.box((x,2.0,.165),(.04,1.2,.01),k.solid('#7D93A8'),0)
    x0=.92; R='#E5402D'
    k.lathe((x0,.1,0),[(0,0),(.42,0),(.42,.1),(.3,.12),(.29,.85),(.37,.87),(.37,.97),(.3,.99),(.22,1.17),(.08,1.26),(.08,1.36),(0,1.36)],R,sub=0)
    for q in(-1,1): k.lathe((x0+q*.27,.1,.62),[(0,.2),(.13,.2),(.13,0),(0,0)],R,rot=(0,q*math.pi/2,0),sub=0)
    k.lathe((x0,-.17,.62),[(.14,0),(.14,.08),(0,.08)],'#FFC93C',rot=(math.pi/2,0,0),sub=0)
    k.ball((x0,-.35,.012),1.15,k.solid('#4F9BD9'),(1,.55,.006)); k.ball((x0+.1,-.4,.02),.8,k.solid('#7CBEF0'),(1,.5,.006))
    r=random.Random(4)
    for i in range(34): x,y,z=x0+r.uniform(-.75,.75),r.uniform(-.5,.3),r.uniform(.2,2.0); k.line([(x,y,z),(x,y,z+.2)],.018,'#3E8FD6',smooth=False)
    C=['#FFFFFF','#F6FAFF','#C9D6E8','#AEBFD6']
    with k.group((x0,-.1,2.45),(0,0,0),1):
        for x,z,q in((.0,.0,.56),(.55,-.05,.44),(.95,-.12,.3),(-.5,.02,.5),(.3,.3,.42),(-.1,-.18,.45),(.45,-.22,.36),(-.55,-.12,.42)): k.ball((x,0,z),q,C,(1,.8,.92))
        k.tube([(1.15,0,-.05),(1.38,0,.12),(1.42,0,.42)],.13,C,taper=[1,1,.7]); k.ball((1.42,0,.45),.14,C)
        for q in(-1,1): k.ball((-.5+q*.5,-.42,.2),.2,['#D9E4F2','#C3D2E6','#9DB0CB','#8A9EBC'],(.72,.6,1.5),rot=(0,-q*.35,0))
        k.eyes(-.5,-.42,.17,.16,.2,(.35,.42),flat=.45); k.ball((-.5,-.5,-.05),.075,k.solid(INK),(1.2,.6,.8)); k.line([(-.62,-.45,-.2),(-.5,-.46,-.24),(-.36,-.45,-.17)],.024,INK)
        k.tube([(-.98,-.12,-.3),(-.75,-.4,-.42),(-.45,-.47,-.46),(-.12,-.4,-.42)],.06,R); k.ball((-.5,-.53,-.58),.09,'#FFC93C',(1,.4,1))
    L=(-1.38,-.7,0); p=(.86,.3,.3); h=hand(L,.05,1.2,p)
    k.line([(h[0]-.02,h[1],h[2]-.32),h,(-.45,-.6,1.72),(x0-.98,-.24,2.13)],.035,R)
    k.boxy(L,yaw=.05,size=1.2,face='dead',rh=p,re=(.9,-.1,.1)); return k
def signpost():
    k=N('#F4C95D','#4FB6C2',cam=(0,-9.2,1.5),aim=(0,0,1.75))
    for x,w,h,c in((-2.4,2.6,1.0,'#E0A63C'),(1.9,3.0,.8,'#E8B24A')): k.ball((x,2.95,0),1,k.solid(c),(w,.02,h))
    W='#8A5230'; k.box((.45,.1,1.6),(.2,.2,3.2),W,.03); k.ball((.45,.1,3.2),.15,W)
    for i,(t,q,z,c,tl) in enumerate((('ANYWHERE',-1,2.86,'#F7705A',.05),('YOU PICK',1,2.3,'#FFF1D6',-.04),('WHATEVER',-1,1.74,'#8FD6A0',-.05),("I'M EASY",1,1.18,'#C9A6F2',.06))):
        with k.group((.45,-.08,z),(0,tl,0),1):
            a=[(-.42,-.24),(1.6,-.24),(1.92,0),(1.6,.24),(-.42,.24)]
            k.plate([(q*x,y) for x,y in a][::q],.1,c,r=.02); k.text(t,(q*1.1,-.1,-.01),.265,k.solid('#3A1A12'),th=.004)
            k.eyes(q*-.12,-.1,.04,.12,.145,((-.3,.1),(.35,0),(0,.4),(-.35,-.1))[i],lid=(.4,.3,.45,.35)[i],lidc=c,flat=.4)
    r=random.Random(2)
    with k.group((1.95,-.7,.33),(0,0,0),1):
        for i in range(26):
            a,b=r.uniform(0,TAU),r.uniform(-1.2,1.2); u=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); v=u.orthogonal().normalized(); k.tube([tuple((u*math.cos(t)+v*math.sin(t))*.33) for t in(0,.8,1.6,2.4)],.018,'#A8692F')
    k.boxy((-1.35,-1.0,0),yaw=.08,size=.95,face='panic',pose='fall',up=0,r=(0,-.1,-.05),lf=(-.2,-.95,0),rf=(.2,-.95,0),lk=(-.2,-.7,.03),rk=(.2,-.7,.03),lh=(-.98,.2,.25),rh=(.98,.2,.25),le=(-.84,-.15,.1),re=(.84,-.15,.1)); return k
def disco():
    k=N('#123B47','#0F5563',cam=(0,-9.2,4.3),aim=(0,-.25,1.45)); T=['#F2557F','#FFC93C','#35B4E6','#FF8A5B','#9B6BE8']; r=random.Random(9)
    for i in range(-4,5):
        for j in range(3):
            k.box((i*.86,-1.48+j*.76,.02),(.8,.7,.05),k.solid(T[(i*2+j*3)%5]),.02)
    k.ball((0,-.85,.06),1.1,k.solid('#FFF6CF'),(1,.6,.006))
    for i in range(16): x,z=r.uniform(-2.7,2.7),r.uniform(.9,2.6); k.ball((x,2.98,z),.09,k.solid('#2E8794'),(1.3,.05,1))
    # disco ball, back to the wall
    with k.group((.72,.85,0),(0,0,0),1):
        R=.74; zc=1.4; n=11
        for i in range(1,n):
            b=-math.pi/2+math.pi*i/n; m=max(5,int(22*math.cos(b)))
            for j in range(m):
                a=TAU*(j+.5*(i%2))/m
                if math.sin(a)>.35: continue
                c=r.choice(['#DCE6F5','#B9C9E6','#F4F8FF','#9DB2D8','#F7A9C4','#A6E3EE']); u=(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))
                k.box((u[0]*R,u[1]*R,zc+u[2]*R),(.19,.19,.05),c,.012,rot=(0,math.pi/2-b,a),seg=1)
        k.ball((0,0,zc),R-.02,'#6E83B0'); k.lathe((0,0,zc+R-.03),[(.16,0),(.16,.12),(0,.12)],'#FFC93C',sub=0)
        k.eyes(0,-.78,zc+.16,.2,.25,(-.42,-.1),flat=.45); k.line([(-.12,-.84,zc-.25),(0,-.85,zc-.22),(.12,-.84,zc-.25)],.028,INK)
        for q in(-1,1):
            k.tube([(q*.25,0,.75),(q*.25,-.02,.1)],.055,'#B9C9E6'); k.ball((q*.25,-.1,.08),.13,'#F2557F',(1,1.5,.65)); k.tube([(q*.7,0,1.2),(q*.95,-.15,.95),(q*.3,-.8,.86)],.05,'#B9C9E6'); k.ball((q*.2,-.82,.85),.09,'#FFFFFF')
    # bottle
    with k.group((1.95,.75,0),(0,.04,0),1):
        k.lathe((0,0,.12),[(0,0),(.34,0),(.36,.1),(.36,1.05),(.3,1.3),(.15,1.5),(.13,1.55)],'#2F8F5B'); k.lathe((0,0,1.6),[(.15,0),(.15,.45),(.17,.47),(.17,.55),(0,.55)],'#FFC93C',sub=0); k.lathe((0,0,.35),[(.367,0),(.367,.42)],'#FFF1D6',sub=0)
        k.eyes(0,-.36,1.12,.13,.15,(-.42,0),flat=.45); k.line([(-.06,-.39,.62),(.07,-.39,.62)],.022,INK)
        for q in(-1,1): k.ball((q*.18,-.08,.08),.12,'#1E5C3B',(1,1.5,.65))
    # balloon
    k.line([(-.72,.8,1.55),(-.66,.75,1.0),(-.74,.7,.35)],.016,'#FFFFFF'); k.ball((-.72,.8,2.1),.5,'#F2557F',(.92,.92,1.1)); k.lathe((-.72,.8,1.48),[(.1,0),(.02,.09)],'#F2557F',sub=0); k.eyes(-.72,.35,2.15,.14,.17,(.42,-.1),flat=.45); k.line([(-.8,.33,1.85),(-.66,.33,1.86)],.024,INK); k.box((-.74,.7,.17),(.3,.26,.24),'#9B6BE8',.03)
    def hat(s): s.lathe((0,0,-.02),[(.3,0),(.0,.62)],'#FFC93C',sub=0); s.ball((0,0,.62),.09,'#F2557F'); s.lathe((0,0,.14),[(.236,0),(.19,.1)],'#F2557F',sub=0)
    k.boxy((-1.85,.3,0),yaw=.05,size=.95,face='stare',lh=(-.2,-.62,.45),rh=(.2,-.62,.45),le=(-.9,-.3,.1),re=(.9,-.3,.1),hat=hat); return k
def pigeon(k,loc,s=1,q=1,mail=True,look=0):
    with k.group(loc,(0,0,0),s):
        G=['#B9C3D8','#9AA7C2','#7382A3','#5D6B8C']; 
        k.ball((-q*.1,0,.3),.27,G,(1.25,.85,.88),rot=(0,q*.35,0)); k.plate([(-q*.25,.36),(-q*.78,.12),(-q*.74,.02),(-q*.2,.12)][::q],.12,'#5D6B8C',r=.03)
        k.ball((-q*.14,-.2,.32),.19,'#7382A3',(1.35,.4,.72),rot=(0,q*.4,0))
        k.tube([(q*.1,0,.38),(q*.2,-.02,.58),(q*.2,-.02,.7)],.14,'#3FA38C',taper=[1.3,1,1]); k.ball((q*.21,-.03,.76),.18,G)
        k.ball((q*.24,-.18,.8),.075,k.solid('#FF8A2B'),(1,.5,1)); k.ball((q*(.24+look),-.22,.8),.038,k.solid(INK),(1,.5,1))
        k.lathe((q*.36,-.05,.74),[(.06,0),(0,.17)],'#F2A93B',rot=(0,q*math.pi/2,0),sub=0)
        for a in(-.1,.06): k.tube([(a,-.05,.1),(a,-.07,.0),(a+q*.08,-.12,.0)],.022,'#F0705A')
        if mail:
            with k.group((q*.6,-.1,.66),(0,q*.12,0),1): k.box((0,0,0),(.46,.05,.32),WH,.015); k.line([(-.21,-.035,.14),(0,-.04,-.02),(.21,-.035,.14)],.016,'#D8453F',smooth=False)
def statue():
    k=N('#8CC084','#D9C8F2',cam=(0,-9.2,1.9),aim=(0,0,1.9),lens=56)
    for x,z,s,c in((-2.5,.7,1.0,'#A993D6'),(-1.3,.5,.8,'#B7A3E0'),(2.4,.7,1.1,'#A993D6'),(1.2,.45,.75,'#B7A3E0')): k.ball((x,2.8,z),s,k.solid(c),(1,.05,1))
    S=['#E9E4F0','#D3CCDF','#A9A0BF','#8D84A6']; k.box((0,0,.1),(2.7,1.7,.2),S,.03); k.box((0,0,.5),(2.1,1.3,.65),S,.03); k.box((0,0,.88),(2.35,1.5,.14),S,.03)
    k.box((0,-.67,.5),(1.25,.05,.38),'#C99A3B',.02); k.text('INBOX',(0,-.71,.49),.28,k.solid('#3A2410'),th=.004)
    L=(0,-.05,.95); s=1.22; a=(-1.0,.0,.12); b=(1.0,.0,.12); ha,hb=hand(L,0,s,a),hand(L,0,s,b)
    k.boxy(L,yaw=0,size=s,face='dead',lh=a,rh=b,le=(-.76,-.06,.08),re=(.76,-.06,.08))
    pigeon(k,(ha[0]+.12,ha[1],ha[2]+.09),.92,-1,True); pigeon(k,(hb[0]-.12,hb[1],hb[2]+.09),.92,1,True)
    pigeon(k,(-.08,-.35,2.74),1.0,1,True)
    pigeon(k,(-1.8,-1.0,0),.95,1,True)
    r=random.Random(3)
    for i,(x,y,q) in enumerate(((1.45,-1.0,.4),(1.9,-.75,-.3),(1.7,-1.3,.1))):
        with k.group((x,y,.05+i*.07),(0,0,q),1): k.box((0,0,0),(.62,.42,.05),WH,.015); k.line([(-.29,.19,.03),(0,-.02,.035),(.29,.19,.03)],.016,'#D8453F',smooth=False)
    return k
def sock(k,pts,r=.24,n=11,c=('#FFC93C','#F05D4E')):
    "a striped sock along a path: cuff first, toe last"
    P=[Vector(p) for p in pts]; m=len(P)-1
    def at(t):
        t=min(t*m,m-1e-6); i=int(t); f=t-i; a,b,cc,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,m)]; return .5*((2*b)+(cc-a)*f+(2*a-5*b+4*cc-d)*f*f+(3*b-a-3*cc+d)*f**3)
    for i in range(n): k.tube([tuple(at((i+j/4)/n)) for j in range(5)],r,c[i%2],smooth=False)
    k.ball(tuple(P[-1]),r*1.02,c[1])
    d=(P[1]-P[0]).normalized(); k.tube([tuple(P[0]-d*.02),tuple(P[0]+d*.16)],r*1.16,c[1],smooth=False)
def washer():
    k=N('#D9657C','#FFD3DC',cam=(-.6,-9.2,2.5),aim=(0,0,1.7))
    for i in range(-5,6): k.box((i*.8,2.99,3),(.025,.02,8),k.solid('#F7BBC9'),0)
    for j in range(8): k.box((0,2.99,.6+j*.8),(12,.02,.025),k.solid('#F7BBC9'),0)
    M='#3DB3A6'; x=.55; y=-.72
    k.box((x,.05,1.5),(2.75,1.5,2.75),M,.12)
    for q in(-1,1): k.box((x+q*1.05,-.4,.08),(.3,.3,.16),'#1F5F5A',.02); k.box((x+q*1.05,.5,.08),(.3,.3,.16),'#1F5F5A',.02)
    k.eyes(x,y-.02,2.38,.27,.36,(.4,.38),flat=.42); k.brow(x,y-.06,2.79,.36,.15,.0,'#1F5F5A',.035)
    k.lathe((x+1.12,y+.02,2.6),[(.13,0),(.12,.1),(0,.1)],'#FFF1D6',rot=(math.pi/2,0,0),sub=0); k.box((x-1.08,y,2.62),(.3,.06,.12),k.solid('#FFF1D6'),.01)
    with k.group((x,y,1.18),(math.pi/2,0,0),1):
        k.lathe((0,0,0),[(.62,.0),(.66,.14),(.8,.17),(.9,.12),(.92,0)],'#F4F1E6',sub=1); k.lathe((0,0,.03),[(.68,0),(0,0)],k.solid('#1B3440'),sub=0)
    sock(k,[(x-.05,-.55,1.05),(x-.03,-.98,.92),(x-.02,-1.14,.62),(x+.02,-1.18,.32),(x+.42,-1.25,.25)],.26,9)
    for q in(-1,1): k.ball((x+q*1.05,y-.02,1.75),.17,k.solid('#F58FA0'),(1.2,.12,.7))
    with k.group((-1.62,-1.2,0),(0,0,.0),1.05):
        sock(k,[(0,0,1.45),(0,0,1.0),(.0,0,.55),(.06,-.05,.28),(.42,-.12,.24)],.27,10)
        k.eyes(.02,-.29,1.05,.135,.15,(.4,.15),flat=.5); k.brow(.02,-.35,1.27,.155,.08,.05,INK,.024); k.line([(-.08,-.3,.72),(.03,-.31,.77),(.14,-.3,.72)],.026,INK)
        k.tube([(-.22,0,.8),(-.55,-.1,.72),(-.26,-.24,.5)],.045,'#F05D4E'); k.tube([(.22,0,.8),(.5,-.2,.95),(.82,-.25,1.12)],.045,'#F05D4E'); k.ball((.84,-.25,1.14),.085,'#F05D4E'); k.tube([(.84,-.25,1.14),(1.02,-.26,1.22)],.035,'#F05D4E')
    return k
