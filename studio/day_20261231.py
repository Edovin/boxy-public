# A calendar with one page left to wear, a door that says push, a globe afraid of darts, a shoe that wants out, an onion who comforts a knife.
from toon import *
from examples import arcs, INK, WH
from day_20261228 import hand
def body(loc,yaw,size,up,r,t):
    "the point of Boxy's pose (for ground=False) that ends up at t in the picture"
    a=[(t[i]-loc[i])/size for i in range(3)]; c,s=math.cos(yaw),math.sin(yaw); a=(a[0]*c+a[1]*s,-a[0]*s+a[1]*c,a[2]-up); q=(a[0],a[2],-a[1])
    R=rotE(r); M=[R(e) for e in((1,0,0),(0,1,0),(0,0,1))]; return tuple(sum(M[i][j]*q[j] for j in range(3)) for i in range(3))
def drop(k,x,y,z,s=.07,c='#7FD4FF',t=0): k.ball((x,y,z),s,k.solid(c),(.8,.5,1.4),rot=(0,t,0))
def calendar():
    k=N('#F2B632','#2F55C8',cam=(0,-9.2,2.7),aim=(0,0,1.5)); x=.65; P=['#FFFFFF','#FFFFFF','#DCE0F2','#BFC5E0']; C=['#FFE3CB','#FFD6B8','#E8AF92','#C98B74']
    # the bare calendar
    for q in(-1,1): k.tube([(x+q*.42,0,.8),(x+q*.2,-.1,.42),(x+q*.34,-.1,.08)],.1,C); k.ball((x+q*.36,-.2,.09),.16,C,(1,1.45,.6))
    k.box((x,0,1.75),(2.15,.34,2.1),C,.12); k.box((x,-.01,2.68),(2.2,.4,.4),'#E8383B',.08)
    r=random.Random(3); n=22; z=2.5; J=[(x-1.0,-.19,z)]+[(x-1.0+2.0*i/n,-.19,z-.07-r.random()*.1) for i in range(n+1)]+[(x+1.0,-.19,z)]; k.mesh(J,[tuple(range(len(J)))],k.solid('#FFFFFF'))
    for i in range(7): a=x-.84+i*.28; k.tube([(a,-.22,2.72),(a,-.26,2.92),(a,-.02,3.0),(a,.2,2.85)],.035,'#C9D3E6')
    k.eyes(x,-.18,2.08,.23,.3,(-.42,-.05)); k.brow(x,-.27,2.42,.3,.12,-.07,INK,.03)
    for q in(-1,1): k.ball((x+q*.72,-.17,1.8),.17,k.solid('#FF8C86'),(1.1,.2,.7))
    k.line([(x-.2,-.2,1.71),(x-.1,-.21,1.77),(x,-.21,1.71),(x+.1,-.21,1.77),(x+.2,-.2,1.71)],.027,INK)
    # the last page, worn as a towel
    with k.group((x-.02,-.42,.98),(.08,.05,0),1): k.box((0,0,0),(1.62,.04,1.16),P,.01); k.text('31',(0,-.035,-.04),1.05,k.solid('#E8383B'),th=.004)
    for q in(-1,1): k.tube([(x+q*1.04,0,1.75),(x+q*1.42,-.25,1.3),(x+q*.72,-.55,1.42)],.095,C); k.ball((x+q*.7,-.56,1.44),.15,C)
    for a,b,t in((x-1.2,2.75,.5),(x+1.3,2.6,-.5),(x+1.42,2.2,-.7)): drop(k,a,-.2,b,.075,t=t)
    # what it wore before
    for t,a,b,w in(('30',-.5,-1.0,.25),('29',1.85,-1.0,-.3),('28',-.6,.9,-.5),('27',2.15,.5,.5)):
        with k.group((a,b,.02),(0,0,w),1): k.box((0,0,0),(.85,.75,.02),P,0); k.text(t,(0,0,.015),.5,k.solid('#E8383B'),rot=(0,0,0),th=.002)
    k.boxy((-1.6,-.35,0),yaw=.08,size=.98,face='shock',le=(-.8,-.42,.45),lh=(-.24,.08,.5),re=(.8,-.42,.45),rh=(.32,-.02,.52))
    return k
def push():
    k=N('#38406F','#8FDCC6',cam=(0,-9.2,2.3),aim=(0,0,1.62),hz=.9); x=.85; D='#E8473F'
    for i in range(-6,7):
        for j in range(-6,2):
            if (i+j)%2==0: k.quad([(i*.8,j*.8,.003),(i*.8+.8,j*.8,.003),(i*.8+.8,j*.8+.8,.003),(i*.8,j*.8+.8,.003)],k.solid('#465089'))
    k.box((x,.85,1.6),(2.5,.24,3.2),'#FFF3DC',.05); k.box((x,.7,1.5),(2.05,.2,2.94),D,.05); k.box((x,.6,.55),(1.55,.04,.62),'#C9352F',.03); k.box((x,.6,2.32),(1.6,.04,.98),'#F2635A',.04)
    k.eyes(x,.53,2.4,.25,.34,(-.42,-.35),lid=.42,lidc='#F2635A'); k.line([(x-.2,.52,1.98),(x,.51,2.0),(x+.22,.52,1.94)],.03,INK); k.brow(x,.45,2.74,.34,.13,.02,INK,.032)
    k.box((x+.1,.56,1.4),(1.35,.05,.5),'#FFD23F',.04); k.text('PUSH',(x+.1,.525,1.39),.44,k.solid('#2B1A12'),th=.004)
    # the handle and the one who pulls
    hx_=x-.86; 
    for z in(1.0,1.75): k.tube([(hx_,.6,z),(hx_,.2,z)],.05,'#F4C542',smooth=False)
    k.tube([(hx_,.2,.88),(hx_,.2,1.87)],.075,'#F4C542',smooth=False)
    L=(-1.35,-.35,0); s=1.12; r=(0,0,.42); up=.86; q=lambda *t: body(L,0,s,up,r,t)
    k.boxy(L,yaw=0,size=s,face='angry',ground=False,up=up,r=r,rh=q(hx_,.08,1.6),re=(.8,-.05,.05),lh=q(hx_-.02,.05,1.2),le=(-.5,-.62,.95),lf=q(-1.0,-.35,.07),lk=(-.25,-.72,.12),rf=q(-.18,.42,.42),rk=(.3,-.66,.1))
    for a,b,t in((-2.25,2.25,.7),(-1.95,2.62,.5),(-1.0,2.62,-.4)): drop(k,a,-.5,b,.08,'#2F7FD6',t)
    return k
def dart(k,p,d,L=.62,c='#FF6B35'):
    "a toy arrow with a rubber foot, foot at p, pointing away along d"
    e=Vector(d).to_track_quat('Z','Y').to_euler()
    with k.group(p,tuple(e),1):
        k.lathe((0,0,0),[(0,0),(.17,0),(.13,.07),(.05,.13),(.04,.2)],'#F2C230',sub=0); k.tube([(0,0,.1),(0,0,L)],.032,'#FFF1DC',smooth=False)
        for a in(0,TAU/3,2*TAU/3): v=(math.cos(a),math.sin(a)); k.mesh([(v[0]*.03,v[1]*.03,L-.2),(v[0]*.13,v[1]*.13,L-.1),(v[0]*.13,v[1]*.13,L+.08),(v[0]*.03,v[1]*.03,L)],[(0,1,2,3)],k.solid(c))
def globe():
    k=N('#7A3245','#14594A',cam=(0,-9.0,3.0),aim=(0,0,1.62)); x=.95; O=Vector((x,0,1.85)); R=1.05; S='#4FC3F0'; G='#FFF3DC'
    k.box((0,2.95,.8),(14,.1,.08),k.solid('#0F473B'),0)
    k.lathe((x,0,0),[(0,0),(.72,0),(.7,.12),(.2,.24),(.12,.75),(0,.75)],'#E0A030',sub=0); k.ball(O,R,S)
    tl=.38; k.tube([(x+math.sin(t+tl)*1.2,.05,1.85+math.cos(t+tl)*1.2) for t in[math.pi*(i/20) for i in range(21)]],.06,'#E0A030')
    for q in(0,math.pi): k.ball((x+math.sin(q+tl)*1.16,.03,1.85+math.cos(q+tl)*1.16),.12,'#E0A030')
    def land(a,b,s,seed,c='#8BD45A'):
        r=random.Random(seed); n=36; ph=[r.uniform(0,TAU) for _ in range(4)]; f=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); u=f.cross(Vector((0,0,1))).normalized(); w=u.cross(f); v=[tuple(O+f*(R+.012))]; F=[]
        for j in range(1,9):
            for i in range(n):
                t=i/n*TAU; d=s*j/8*(1+.22*math.sin(2*t+ph[0])+.16*math.sin(3*t+ph[1])+.08*math.sin(5*t+ph[2])); e=(f+(u*math.cos(t)+w*math.sin(t))*math.tan(d)).normalized(); v.append(tuple(O+e*(R+.012)))
        for i in range(n): F.append((0,1+i,1+(i+1)%n))
        for j in range(7):
            for i in range(n): p=1+j*n; F.append((p+i,p+n+i,p+n+(i+1)%n,p+(i+1)%n))
        k.mesh(v,F,c)
    land(-.95,.35,.36,1); land(.95,.1,.42,2); land(-.45,-.62,.3,5); land(.35,-.95,.22,7); land(.35,.95,.28,9); land(-1.15,-.35,.2,4)
    k.eyes(x,-1.0,2.0,.25,.3,(-.4,.1),flat=.5); k.brow(x,-1.03,2.4,.3,.12,-.08,INK,.03)
    k.ball((x,-1.02,1.5),.15,k.solid('#0F3A5A'),(1.25,.35,1.1)); k.line([(x-.1,-1.08,1.44),(x,-1.1,1.4),(x+.1,-1.08,1.44)],.035,'#FF7B8A')
    for q in(-1,1): k.tube([(x+q*.98,-.2,1.65),(x+q*1.24,-.4,1.75),(x+q*1.18,-.5,2.3)],.075,S); k.ball((x+q*1.18,-.5,2.36),.14,S)
    d=Vector((.42,-.62,.66)).normalized(); dart(k,tuple(O+d*R),(.5,-.35,.55),.62)
    for p,c in(((-1.05,2.98,3.0),(-.9,-.7,.35)),((-2.5,2.98,2.3),(.9,-.7,.5))): dart(k,p,c,.7)
    for a,b,t in((x-.85,2.95,.6),(x+1.15,2.8,-.6)): drop(k,a,-.5,b,.075,'#BFEFFF',t)
    # the marksman
    L=(-1.2,-.8,0); s=1.0; p=(.8,.62,.2); h=hand(L,.05,s,p); k.boxy(L,yaw=.05,size=s,face='happy',rh=p,re=(.98,.05,.1),le=(-1,-.12,.08),lh=(-.55,-.34,.24))
    with k.group(L,(0,0,.05),s):
        k.box((0,0,1.115),(1.05,.85,.33),'#3454D1',.03)
        for a,b in((-.95,1.28),(-.9,.95)): k.tube([(-.52,-.1,1.13),(-.72,-.15,(1.13+b)/2+.04),(a,-.18,b)],.06,'#3454D1',taper=[.7,1,1.2])
    dart(k,(h[0]+.3,h[1]-.12,h[2]+.12),(-1,0,-.25),.68)
    return k
def shoe():
    k=N('#6C4BB6','#CDBBF5',cam=(0,-9.2,2.9),aim=(0,0,1.5),hz=2.2)
    # the way out
    k.box((1.75,2.1,1.55),(1.75,.12,3.1),'#FFFFFF',.03); k.box((1.75,2.03,1.48),(1.45,.04,2.94),k.solid('#FFE27A'),0); k.lathe((1.75,2.0,2.3),[(.36,0),(0,0)],k.solid('#FFF7D6'),rot=(math.pi/2,0,0),sub=0); k.ball((1.6,2.0,.1),1,k.solid('#7CC56A'),(.62,.01,.62)); k.ball((2.1,1.99,.1),1,k.solid('#5FAE52'),(.36,.01,.45))
    k.quad([(1.04,2.0,.006),(2.46,2.0,.006),(3.3,-2.6,.006),(.2,-2.6,.006)],k.solid('#8E6BD6'))
    k.lathe((-.25,-.35,0),[(2.0,.02),(0,.02)],k.solid('#F7A83B'),sub=0,scale=(1,.6,1)); k.lathe((-.25,-.35,0),[(1.75,.026),(0,.026)],k.solid('#FFC163'),sub=0,scale=(1,.58,1))
    C='#FF4F5E'; W=['#FFFFFF','#FFFFFF','#E3DDF5','#C6BCE6']; x0,y0=-.15,-.2; a=.5; f=1.12
    def g(x,y,z): c,s=math.cos(a),math.sin(a); return (x0+(x*c-y*s)*f,y0+(x*s+y*c)*f,z*f)
    with k.group((x0,y0,0),(0,0,a),f):
        k.plate([(-1.55,.12),(-1.0,.06),(1.3,.06),(1.42,.2),(1.36,.42),(.2,.4),(-.9,.36),(-1.45,.3)],.62,W,r=.12)
        k.plate([(-1.42,.38),(-.5,.42),(-.5,.8),(-1.42,.8)],.56,k.solid('#6B1230'),r=.08)
        k.plate([(-1.6,.98),(-1.0,.9),(-.5,.68),(.0,.56),(1.2,.56),(1.36,1.0),(1.34,1.95),(1.1,2.0),(.7,1.8),(.3,1.95),(.05,1.72),(-.45,1.45),(-1.05,1.34),(-1.52,1.15)],.5,C,r=.2,smooth=True)
        k.plate([(-1.6,1.0),(-1.4,.92),(-1.12,.92),(-.98,1.05),(-1.0,1.24),(-1.2,1.28),(-1.45,1.2),(-1.58,1.1)],.62,W,r=.2,smooth=True)
        with k.group((.55,-.47,1.0),(0,-.45,0),1):
            k.box((0,0,0),(.5,.04,.12),k.solid('#FFFFFF'),0); [k.ball((q*.25,0,w*.08),.105,k.solid('#FFFFFF'),(1,.2,1)) for q in(-1,1) for w in(-1,1)]
        k.plate([(.05,1.6),(.5,1.75),(.42,2.45),(.1,2.5),(-.12,2.3)],.44,'#FF8791',r=.12,smooth=True)
        k.tube([(1.4,0,1.75),(1.72,0,1.95),(1.7,0,2.4),(1.92,0,2.62)],.095,W,taper=[1,1,.9,.8])
    # wagging
    t=g(1.8,0,2.45); 
    for q in(0,1): k.nosh.append(k.line([(t[0]-.1+math.cos(.1+i*.1)*(.5+.17*q),t[1],t[2]-.3+math.sin(.1+i*.1)*(.5+.17*q)) for i in range(9)],.028,'#6C4BB6'))
    # tongue
    m=g(-1.5,0,.62); k.tube([(m[0]+.12,m[1]+.1,m[2]+.02),(m[0]-.02,m[1]-.2,m[2]-.02),(m[0]-.05,m[1]-.34,m[2]-.36)],.2,'#FF9DB5',taper=[1,1,1.15]); k.line([(m[0]-.02,m[1]-.42,m[2]+.0),(m[0]-.06,m[1]-.57,m[2]-.3)],.018,'#E0607F')
    # nose, eyes, ears of lace
    n=g(-1.82,-.12,1.02); k.ball(n,.17,'#2B1A2E',(1.15,.8,.85)); k.ball((n[0]-.05,n[1]-.13,n[2]+.06),.035,k.solid('#FFFFFF'))
    e=g(-.5,-.45,1.72); k.eyes(e[0],e[1],e[2],.28,.31,(-.05,.22),flat=.55); k.brow(e[0],e[1]-.1,e[2]+.46,.31,.1,-.07,INK,.03)
    for q,b in((-1,.3),(1,.35)): k.tube([(e[0]+q*.12,e[1]+.2,e[2]+.62),(e[0]+q*.62,e[1]+.12,e[2]+.72),(e[0]+q*1.06,e[1]+.0,e[2]+.2),(e[0]+q*.98,e[1]-.08,e[2]-.28),(e[0]+q*.74,e[1]-.05,e[2]-.12),(e[0]+q*.55,e[1]+.1,e[2]+.42)],.08,W,cyc=True)
    for a_,b_ in((-1.95,.75),(-2.1,.4)): drop(k,a_,-1.3,b_,.06,'#9FE3FF',.2)
    return k
def onion():
    k=N('#23708F','#FFD648',cam=(0,-9.0,2.5),aim=(0,0,1.5),hz=1.6)
    k.box((0,1.55,.2),(14,.1,.4),k.solid('#F5BD27'),0); k.box((.1,-.15,.09),(4.3,2.2,.18),'#F0B27A',.07); k.box((.1,-1.0,.185),(3.9,.05,.01),k.solid('#D9935A'),0)
    M=['#F4F8FC','#DCE5EE','#AEBBCB','#8291A6']; x=.85; z=.18
    # the knife, bent with grief
    k.plate([(x+.16,z),(x+.62,z),(x+.62,z+.95),(x+.1,z+.95)],.2,'#2B2F4A',r=.07); 
    for q in(.25,.7): k.ball((x+.39,-.17,z+q),.06,'#DCE5EE',(1,.4,1))
    k.box((x+.32,0,z+1.0),(.72,.3,.13),'#9AA8BA',.04)
    k.plate([(x-.42,z+1.06),(x+.68,z+1.06),(x+.68,z+2.05),(x+.6,z+2.55),(x+.4,z+2.98),(x+.32,z+3.0),(x-.05,z+2.65),(x-.3,z+2.2),(x-.42,z+1.7)],.1,M,r=.03)
    k.plate([(x-.45,z+1.06),(x-.35,z+1.06),(x-.35,z+1.7),(x-.23,z+2.17),(x+.0,z+2.58),(x+.32,z+2.95),(x+.3,z+3.02),(x-.08,z+2.67),(x-.33,z+2.21),(x-.45,z+1.7)],.24,k.solid('#FFFFFF'),r=.0)
    ex,ez=x+.17,z+1.9; k.eyes(ex,-.12,ez,.21,.25,(-.3,-.35),lid=.3,lidc=M,sad=.45,flat=.4); k.brow(ex,-.2,ez+.32,.25,.12,-.09,INK,.03)
    k.plate([(-.17,-.1),(0,.09),(.17,-.1),(.1,-.13),(0,-.09),(-.1,-.13)],.02,k.solid('#3A1530'),loc=(ex,-.14,ez-.48),r=.008,smooth=True)
    T='#4FC1F5'
    for q in(-1,1): k.tube([(ex+q*.29,-.24,ez-.12),(ex+q*.33,-.25,ez-.5),(ex+q*.36,-.26,ez-.86)],.055,k.solid(T),taper=[.8,1,1.2]); drop(k,ex+q*.38,-.3,ez-1.1,.08,T); 
    for q in(-1,1): drop(k,ex+q*.42,-.35,ez-1.42,.065,T)
    k.lathe((x+.25,-.55,.185),[(.85,.004),(0,.004)],k.solid(T),sub=0,scale=(1,.4,1)); k.lathe((x+.1,-.6,.185),[(.35,.007),(0,.007)],k.solid('#A6E3FC'),sub=0,scale=(1,.35,1))
    # the onion, used to it
    X=-.85; Q=['#C65BA0','#A93A84','#7E2468','#56164C']; H=[(0,0),(.35,.02),(.85,.35),(.98,.8),(.82,1.25),(.42,1.6),(.17,1.9),(.13,2.25),(0,2.25)]
    zz=.3; k.lathe((X,0,zz),H,Q)
    def rad(h):
        for (r1,h1),(r2,h2) in zip(H,H[1:]):
            if h1<=h<=h2 and h2>h1: return r1+(r2-r1)*(h-h1)/(h2-h1)
        return .1
    for t in(-2.75,-2.3,-.85,-.4): k.line([(X+math.cos(t)*(rad(h)*.985),math.sin(t)*(rad(h)*.985),zz+h) for h in(.12,.35,.6,.8,1.0,1.25,1.45,1.6,1.9)],.02,'#E79BCB')
    for i,a in enumerate((-.35,.0,.38)): k.tube([(X,0,zz+2.1),(X+a*.4,0,zz+2.35),(X+a,0,zz+2.55+.08*(i==1))],.07,'#7FB84A',taper=[1.2,1,.4])
    r=random.Random(2); [k.tube([(X+math.cos(i)*.15,math.sin(i)*.15,zz+.05),(X+math.cos(i)*.35,math.sin(i)*.35-.05,.2)],.025,'#F2E3C0') for i in range(9)]
    k.eyes(X+.08,-.9,1.28,.19,.24,(.45,.18),lid=.25,lidc=Q,flat=.4); k.brow(X+.08,-.97,1.6,.24,.1,-.05,INK,.028); k.line([(X-.1,-.98,.93),(X+.08,-1.0,.86),(X+.28,-.96,.95)],.028,INK)
    k.tube([(X+.8,-.25,1.35),(X+1.2,-.32,1.5),(x-.2,-.3,1.38)],.085,Q); k.ball((x-.18,-.3,1.38),.145,Q)
    k.tube([(X-.88,-.25,1.1),(X-1.2,-.7,.8),(X-.75,-1.15,.72)],.085,Q); k.ball((X-.7,-1.18,.74),.14,Q)
    k.plate([(-.24,-.08),(-.1,.26),(.05,.14),(.22,.28),(.26,-.02),(.08,-.16)],.03,k.solid('#FFFFFF'),loc=(X-.66,-1.25,.93),r=.01)
    for a,b,s in((-.35,-1.55,.17),(.35,-1.35,.14),(1.75,-.75,.18),(2.05,-1.35,.15)):
        for i in range(6): k.ball((a+math.cos(i*1.1)*s*.45,b+math.sin(i*1.1)*s*.4,.2+s*.55+(i%2)*s*.25 if b>-1.24 else .02+s*.55+(i%2)*s*.25),s*.62,['#FFFFFF','#FFFFFF','#DDE6F2','#B9C8DB'])
    return k
