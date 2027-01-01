# A bottle the morning after, fish who watch the fishing, a beach in an hourglass, a padlock that won't eat, an umbrella who hates getting wet.
from toon import *
from examples import arcs, INK, WH
from day_20261228 import hand
from day_20261231 import drop
def bottle():
    k=N('#C9573F','#F6E7C8',cam=(0,-9.2,2.5),aim=(0,0,1.5)); x=-.75; G=['#4FB078','#2E9660','#1D6B4B','#124A38']; Y=['#FFE08A','#F6C343','#CF9425','#9C6A1C']
    k.box((0,2.95,.12),(14,.1,.24),k.solid('#E8D3A8'),0)
    with k.group((x,0,0),(0,-.07,0),1):
        k.lathe((0,0,0),[(0,.04),(.74,.04),(.84,.14),(.86,.5),(.86,1.55),(.78,1.85),(.5,2.12),(.3,2.32),(.27,2.5),(0,2.5)],G)
        k.lathe((0,0,0),[(.33,2.24),(.315,2.4),(.3,2.62),(.36,2.64),(.36,2.76),(.28,2.8),(0,2.8)],Y,sub=0)
        k.lathe((0,0,0),[(.875,.34),(.875,.88)],'#FFF6E0',sub=0)
        k.plate([(math.sin(i*TAU/10)*(.2 if i%2==0 else .09),math.cos(i*TAU/10)*(.2 if i%2==0 else .09)) for i in range(10)],.02,k.solid('#F6B52E'),loc=(0,-.9,.6),r=.01)
        # the face of somebody who stayed too long
        k.eyes(.06,-.76,1.52,.25,.31,(.38,-.1),lid=.52,lidc=['#3FA56E','#35996A','#1D6B4B','#124A38'],sad=.16,flat=.5)
        for q in(-1,1): arcs(k,.06+q*.31,-.9,1.33,.2,'#14523D',math.pi*1.2,math.pi*1.8,.022)
        k.line([(-.14,-.89,1.06),(-.04,-.9,1.11),(.06,-.9,1.05),(.16,-.9,1.11),(.26,-.88,1.06)],.027,'#0E3327')
        # ice on the head
        I=['#BFEBFF','#8FD4F7','#5CA9DA','#3F82B5']
        k.ball((-.03,-.02,2.92),.46,I,(1.15,1,.52)); k.ball((-.36,-.1,2.8),.24,I); k.ball((.36,-.1,2.8),.22,I); k.lathe((-.03,-.02,3.1),[(.17,0),(.17,.14),(0,.14)],'#F4F7FB',sub=0)
        # a hand for the ice, one for the tea
        k.tube([(-.78,-.1,1.35),(-1.22,-.25,1.85),(-.58,-.3,2.72)],.085,G); k.ball((-.56,-.33,2.74),.15,G)
        k.tube([(.8,-.2,1.05),(1.08,-.6,.72),(.68,-1.05,.86)],.085,G)
        for q in(-1,1): k.tube([(q*.4,-.6,.14),(q*.48,-1.1,.14)],.1,G); k.ball((q*.5,-1.2,.2),.18,G,(.85,.7,1.15))
    k.lathe((x+.5,-1.15,.68),[(0,0),(.17,0),(.2,.05),(.22,.38),(.19,.38),(.18,.3),(0,.3)],'#F0E6FF',sub=0); k.ball((x+.68,-1.18,.86),.13,G)
    for q in(0,1): k.nosh.append(k.line([(x+.44+q*.14,-1.15,1.13),(x+.5+q*.14,-1.15,1.21),(x+.43+q*.14,-1.15,1.3),(x+.5+q*.14,-1.15,1.39)],.018,'#FFFFFF'))
    # the one who is still going
    X=1.5; P='#FF4F8B'; d=(0,-math.pi/2-.16,.25)
    with k.group((X+.35,-.45,1.02),d,1):
        pr=[(.11,-.3),(.11,0),(.2,.3),(.31,.6),(.44,.86),(.62,1.06)]
        for i in range(5): k.lathe((0,0,0),[pr[i],pr[i+1]],[P,'#FFD23F',P,'#FFD23F',P][i],sub=0)
        k.lathe((0,0,0),[(.62,1.06),(.5,.98),(0,.7)],k.solid('#8E1F55'),sub=0); k.tube([(math.cos(i*TAU/24)*.62,math.sin(i*TAU/24)*.62,1.06) for i in range(24)],.05,'#FFD23F',cyc=True)
    for q in(-1,1): k.tube([(X+.28+q*.14,-.45,.95),(X+.28+q*.2,-.5,.5),(X+.26+q*.2,-.52,.1)],.055,P); k.ball((X+.22+q*.2,-.6,.09),.12,P,(1.1,1.2,.65))
    k.eyes(X+.28,-.68,1.38,.17,.19,(-.3,.1),flat=.6); k.tube([(X+.55,-.5,1.0),(X+.85,-.6,1.25),(X+.78,-.65,1.65)],.05,P); k.ball((X+.78,-.66,1.68),.1,P)
    for r in(.28,.5,.72): k.nosh.append(k.line([(X-.72-math.cos(t*.14)*r,-.8,1.2+math.sin(t*.14)*r+.05) for t in range(-4,6)],.035,'#FF4F8B'))
    # left over
    r=random.Random(8); C=['#FFD23F','#FF7BA5','#4FC3F0','#8BD45A','#FFFFFF']
    for i in range(46):
        a,b=r.uniform(-2.9,2.9),r.uniform(-1.9,2.6); k.box((a,b,.015),(.13,.07,.012),k.solid(C[i%5]),0,rot=(0,0,r.uniform(0,3)))
    with k.group((.55,-1.35,.15),(0,math.pi/2,.5),1): k.lathe((0,0,0),[(0,-.24),(.13,-.24),(.15,-.22),(.15,.04),(.23,.1),(.24,.2),(.18,.3),(0,.33)],'#DDAA6E',sub=0); k.nosh.append(k.tube([(math.cos(i*TAU/20)*.16,math.sin(i*TAU/20)*.16,.03) for i in range(20)],.02,'#9AA8BA',cyc=True))
    return k
def fish(k,loc,c,s=1,tilt=0,look=(-.45,-.35),belly='#FFE9C9',mouth=0,lid=0):
    with k.group(loc,(0,tilt,0),s) as g:
        k.ball((0,0,.05),.6,c,(.98,.8,1.55)); k.ball((0,-.2,-.25),.48,belly,(.88,.66,1.25)); [arcs(k,q*.3,-.5,.1,.2,blend(c,'#1A1238',.25),-.9 if q>0 else math.pi-.9,.9 if q>0 else math.pi+.9,.02) for q in(-1,1)]
        k.plate([(-.12,.8),(-.02,1.1),(.3,1.3),(.24,1.05),(.3,.7)],.07,blend(c,'#1A1238',.2),loc=(0,.1,0),r=.03,smooth=True)
        k.eyes(0,-.4,.6,.2,.235,look,lid=lid,lidc=c,flat=.5)
        if mouth==0: k.line([(-.17,-.48,.24),(0,-.53,.15),(.17,-.48,.24)],.032,INK)
        elif mouth==1: k.tube([(math.cos(i*TAU/16)*.12,-.52,.2+math.sin(i*TAU/16)*.11) for i in range(16)],.05,'#F0603A',cyc=True); k.ball((0,-.5,.2),.11,k.solid('#5A1030'),(1,.3,1))
        for q in(-1,1): k.plate([(0,0),(q*.3,.12),(q*.42,-.08),(q*.25,-.2)],.05,blend(c,'#1A1238',.12),loc=(q*.44,-.12,-.0),r=.03,smooth=True)
    return g
def icefishing():
    k=N('#CBE8F7','#25306E',cam=(0,-9.3,4.4),aim=(0,0,1.28)); W=['#FFFFFF','#F1FAFF','#BBD8EE','#96BBDA']
    for i,(z,c) in enumerate(((2.35,'#2F7F92'),(1.95,'#3FAF9A'),(1.6,'#6FD9A8'))): k.line([(-5+j*.5,2.95-.01*i,z-.1+.22*math.sin(j*.7+i*.5)) for j in range(21)],.2-.03*i,c)
    for a,h in((-3.2,1.1),(-1.7,.75),(-.2,.5),(1.5,.8),(3.1,1.2)): k.ball((a,2.7,0),1,k.solid('#8FB6DE'),(1.3,.1,h))
    r=random.Random(5)
    for i in range(26): k.nosh.append(k.ball((r.uniform(-3.4,3.4),2.9,r.uniform(2.9,4.6)),.022,k.solid('#DCE6FF')))
    for a,b,c_ in((-2.4,1.5,.5),(2.1,-1.5,.35),(-2.3,-1.55,.3)): k.ball((a,b,0),c_,W,(1.3,.8,.35))
    def hole(x,y,R):
        k.lathe((x,y,0),[(R+.16,0),(R+.13,.07),(R+.02,.09),(R,.0)],W,scale=(1,.72,1)); k.lathe((x,y,.012),[(R+.03,0),(0,0)],k.solid('#1D5C96'),sub=0,scale=(1,.72,1)); k.lathe((x,y-.05,.016),[(R*.85,0),(0,0)],k.solid('#2B7CBD'),sub=0,scale=(1,.68,1))
    hole(-.28,-1.1,.48); hole(1.3,.5,1.42)
    fish(k,(1.32,.75,.95),'#FFC93C',1.08,0,(-.42,-.45),'#FFF3CF',mouth=1)
    fish(k,(.6,.2,.45),'#FF7A3D',.98,-.1,(-.35,-.5),mouth=0)
    fish(k,(2.02,.15,.4),'#F25C9A',.98,.1,(-.48,-.4),'#FFDCEB',mouth=0,lid=.25)
    # the one who is waiting
    L=(-1.55,-.35,.5); s=1.08
    k.lathe((-1.55,-.2,0),[(0,0),(.42,0),(.52,.56),(0,.56)],'#E5483F',sub=0)
    def cap(q): q.ball((0,0,.06),.36,'#E5483F',(1,1,.8)); q.tube([(math.cos(i*TAU/20)*.35,math.sin(i*TAU/20)*.35,.07) for i in range(20)],.075,'#FFFFFF',cyc=True); q.ball((0,0,.4),.12,'#FFFFFF')
    p=(.66,-.14,.5); k.boxy(L,yaw=.1,size=s,face='sleepy',pose='sit',rh=p,re=(.8,-.24,.25),lh=(.34,-.3,.56),le=(-.5,-.42,.5),neck='#E5483F',hat=cap)
    h=hand(L,.1,s,p,.51); k.tube([(h[0]-.42,h[1]+.05,h[2]-.2),h,(h[0]+.3,h[1]-.1,h[2]+.62),(-.28,-1.1,1.78)],.035,'#7A4A2B',taper=[1.5,1.3,1,.6]); k.nosh.append(k.line([(-.28,-1.1,1.78),(-.28,-1.1,.2)],.012,'#FFFFFF'))
    k.ball((-.28,-1.1,.13),.13,'#FFFFFF'); k.ball((-.28,-1.11,.19),.115,'#E5483F',(1.06,1.06,.8))
    return k
def hourglass():
    k=N('#B23A48','#FF9466',cam=(0,-9.2,2.2),aim=(0,0,1.62)); F=['#8A5BD6','#6B3FB8','#4A2788','#351A66']; S=['#FFE29A','#FFD06A','#E8A945','#C98A32']; zn=2.16
    prof=[(1.5,.34),(1.62,.7),(1.5,1.2),(1.0,1.7),(.3,2.02),(.1,zn),(.28,2.32),(.85,2.55),(1.3,2.8),(1.38,3.02)]
    def cr(p0,p1,p2,p3,t): return tuple(.5*(2*p1[i]+(p2[i]-p0[i])*t+(2*p0[i]-5*p1[i]+4*p2[i]-p3[i])*t*t+(3*p1[i]-p0[i]-3*p2[i]+p3[i])*t**3) for i in(0,1))
    e=[prof[0]]+prof+[prof[-1]]; prof=[cr(*e[i:i+4],t/8) for i in range(len(e)-3) for t in range(8)]+[prof[-1]]
    g=1.072; out=[(q*a*g,2.2+(b-2.2)*g) for q,u in((-1,prof),(1,prof[::-1])) for a,b in u]; up=[(a*.96,b) for a,b in prof if zn<=b<=2.66]
    k.nosh.append(k.plate(out,.02,k.solid('#8FE0F2'),loc=(0,.62,0),r=0,smooth=False))
    k.nosh.append(k.ball((-.95,.55,1.28),.17,k.solid('#FFFFFF'),(1.5,.05,.6))); k.nosh.append(k.ball((-.75,.55,1.35),.17,k.solid('#FFFFFF'),(1,.05,.8)))
    k.box((0,.1,.16),(3.9,1.5,.32),F,.12)
    t=k.box((0,.1,3.14),(3.5,1.3,.24),F,.1); k.nosh.append(t)
    for q in(-1,1): k.nosh.append(k.lathe((q*1.72,.45,.3),[(.12,0),(.07,.25),(.1,.9),(.13,1.35),(.1,1.8),(.07,2.45),(.12,2.75)],F))
    # sand above and below
    k.nosh.append(k.plate([(-a,b) for a,b in up[::-1]]+up+[(.5,2.7),(.2,2.62),(0,2.55),(-.2,2.62),(-.5,2.7)],.1,k.solid('#FFD06A'),loc=(0,.1,0),r=0))
    k.lathe((0,.1,.3),[(1.52,0),(1.5,.14),(1.1,.28),(.5,.34),(0,.36)],S,scale=(1,.55,1))
    k.nosh.append(k.tube([(0,.05,zn+.05),(0,.05,1.9)],.045,k.solid('#FFD06A'),smooth=False))
    # the sunshade and its heap
    ux,uy,uz=0,.05,1.5; n=10; R=.98; C=['#F0435A','#FFFFFF']
    for i in range(n):
        v=[];f=[]
        for j in range(7):
            e=j/6*1.35; 
            for m in range(5): a=(i+m/4)/n*TAU; v.append((ux+math.cos(a)*math.sin(e)*R,uy+math.sin(a)*math.sin(e)*R*.8,uz+math.cos(e)*.36))
        for j in range(6):
            for m in range(4): f.append((j*5+m,j*5+m+1,j*5+m+6,j*5+m+5))
        k.nosh.append(k.mesh(v,f,C[i%2]))
    k.tube([(.0,.2,.5),(.0,.1,1.8)],.035,'#FFFFFF',smooth=False)
    k.nosh.append(k.lathe((ux,uy-.02,uz+.24),[(.52,-.02),(.3,.12),(.12,.24),(0,.3)],S,scale=(1,.8,1)))
    for a,b in((-.8,.0),(.84,-.03)): 
        for j in range(4): k.nosh.append(k.ball((a*(1+.03*j),-.35,1.38-j*.14),.032-.003*j,k.solid('#FFD06A')))
    # holidays
    k.box((-.1,-.42,.63),(1.5,.5,.03),'#3FB6A8',.01,rot=(.12,0,0))
    k.boxy((-.05,-.2,.56),yaw=.0,size=.76,face='cool',pose='sit',rh=(.82,.1,.35),re=(.86,-.25,.1),lh=(-.52,-.4,.3),le=(-.9,-.2,.05))
    hx_=hand((-.05,-.2,.56),0,.76,(.82,.1,.35),.51); k.lathe((hx_[0]+.04,hx_[1]-.08,hx_[2]-.06),[(0,0),(.1,0),(.13,.26),(0,.26)],'#FF8A3D',sub=0); k.tube([(hx_[0]+.05,hx_[1]-.08,hx_[2]+.15),(hx_[0]+.13,hx_[1]-.08,hx_[2]+.4)],.016,k.solid('#FFFFFF'),smooth=False)
    # one who has looked up
    X,Y,Z=1.1,-.5,.66; R_=['#FF7A5C','#F0533A','#B9332B','#8A2026']
    k.ball((X,Y,Z),.19,R_,(1.25,.8,.8)); k.eyes(X,Y-.1,Z+.24,.085,.1,(-.25,.45),flat=.7)
    for q in(-1,1): k.tube([(X+q*.2,Y,Z),(X+q*.34,Y-.03,Z+.12),(X+q*.3,Y-.03,Z+.28)],.03,R_); k.ball((X+q*.3,Y-.03,Z+.33),.08,R_)
    # the glass in front
    for q in(-1,1): k.nosh.append(k.line([(q*a,-.05,b) for a,b in prof],.035,'#E9FBFF',smooth=False))
    k.nosh.append(k.line([(-1.4,-.5,1.05),(-1.25,-.5,1.32),(-1.02,-.5,1.53)],.035,'#FFFFFF')); k.nosh.append(k.line([(-1.12,-.5,2.85),(-.95,-.5,2.72)],.03,'#FFFFFF'))
    return k
def key(k,loc,rot,c,s=1,teeth=1):
    "a key along x, its bow at 0 and its teeth at the right end"
    with k.group(loc,rot,s):
        k.tube([(-.22+math.cos(i*TAU/20)*.22,0,math.sin(i*TAU/20)*.22) for i in range(20)],.075,c,cyc=True); k.tube([(0,0,0),(.95,0,0)],.075,c,smooth=False)
        k.box((.86,0,-.17),(.13,.1,.26),c,.02); k.box((.64,0,-.13),(.11,.1,.2),c,.02)
def padlock():
    k=N('#D8688F','#FFD3DD',cam=(0,-9.2,2.6),aim=(0,0,1.58)); x=1.0; G=['#FFDD7A','#F9BE3A','#CF8C22','#9A611B']; M=['#F7FAFF','#CFD9E8','#98A7BF','#6F7E99']; H=['#FFFFFF','#F5FBFF','#B9D3E6','#93B3CC']
    for i in range(-5,6): k.box((i*.62,2.96,4),(.3,.02,8),k.solid('#FFC6D3'),0)
    # the high chair
    for q in(-1,1):
        for b in(-.55,.55): k.tube([(x+q*.62,b*.7,1.1),(x+q*.92,b*1.2,.05)],.07,H,smooth=False)
        k.box((x+q*.9,.0,1.38),(.1,1.0,.1),H,.03)
    k.box((x,-.62,.5),(1.6,.1,.1),H,.03); k.box((x,.05,1.02),(1.7,1.1,.14),H,.05); k.box((x,.52,1.75),(1.75,.12,1.5),H,.12)
    # the one who is not hungry
    k.tube([(x-.45,.05,2.3),(x-.45,.05,2.78),(x-.3,.05,3.02),(x,.05,3.12),(x+.3,.05,3.02),(x+.45,.05,2.78),(x+.45,.05,2.3)],.125,M)
    k.box((x,0,1.78),(1.5,.72,1.36),G,.2,seg=8)
    k.eyes(x+.04,-.37,2.13,.21,.26,(.45,.12),lid=.34,lidc=G,flat=.45); k.brow(x+.04,-.47,2.43,.27,.13,.055,INK,.032)
    k.ball((x,-.37,1.76),.1,k.solid('#4A2208'),(1,.2,1)); k.plate([(-.05,0),(.05,0),(.1,-.24),(-.1,-.24)],.02,k.solid('#4A2208'),loc=(x,-.375,1.74),r=.005)
    for q in(-1,1): k.ball((x+q*.52,-.35,1.78),.13,k.solid('#FF9A6B'),(1.1,.15,.75))
    # bib, tray, what happened before
    k.plate([(-.46,.02),(.46,.02),(.5,-.3),(.25,-.5),(-.25,-.5),(-.5,-.3)],.05,'#2FA89C',loc=(x,-.42,1.5),r=.03)
    k.box((x,-.72,1.3),(2.05,.72,.12),H,.05)
    V='#8CCB4E'
    for a,b,c_,r in((x-.62,-.85,1.37,.2),(x+.5,-.95,1.37,.16)): k.ball((a,b,c_),r,V,(1.3,.9,.25))
    for a,b,r in((-.25,1.36,.07),(.2,1.42,.05),(.12,1.4,.07)): k.ball((x+a,-.47,b),r,V,(1,.4,1.1))
    # a clear no
    k.tube([(x-.72,-.15,1.7),(x-.98,-.45,1.5),(x-.98,-.8,1.82)],.075,G); k.ball((x-.98,-.82,1.88),.15,G)
    for i in range(3): k.ball((x-1.07+i*.09,-.86,2.03-.02*abs(i-1)),.05,G,(.8,.8,1.8))
    k.tube([(x+.72,-.15,1.7),(x+1.05,-.45,1.55),(x+.62,-.72,1.48)],.075,G); k.ball((x+.6,-.74,1.46),.14,G)
    # here comes the plane
    L=(-1.6,-.55,0); s=1.02; p=(.7,.62,.3); h=hand(L,.08,s,p); k.boxy(L,yaw=.08,size=s,face='happy',rh=p,re=(.9,-.05,.15),le=(-.78,-.12,.05),lh=(-.66,-.42,.12))
    a=-.12; kx,ky,kz=h[0]+.06,h[1]-.06,h[2]+.2; key(k,(kx,ky,kz),(0,-a,0),M,.86)
    with k.group((kx+.3,ky,kz+.07),(0,-a,0),1):
        W='#F0435A'
        k.plate([(-.1,0),(.24,0),(.0,-.52),(-.2,-.52)],.03,W,loc=(0,-.09,-.05),rot=(.5,0,0),r=.012); k.plate([(-.1,0),(.24,0),(.02,.5),(-.18,.5)],.03,W,loc=(0,.07,-.02),rot=(.3,0,0),r=.012); k.plate([(-.5,0),(-.28,0),(-.42,.24),(-.56,.24)],.03,W,loc=(-.08,0,.12),r=.012)
    P=[(-2.5,2.42),(-2.1,2.36),(-1.72,2.48),(-1.6,2.76),(-1.84,2.98),(-2.06,2.78),(-1.94,2.5),(-1.68,2.38),(-1.42,2.33)]; T=[]
    for i in range(1,len(P)-2):
        for u in range(8): t=u/8; T.append(tuple(.5*(2*P[i][q]+(P[i+1][q]-P[i-1][q])*t+(2*P[i-1][q]-5*P[i][q]+4*P[i+1][q]-P[i+2][q])*t*t+(3*P[i][q]-P[i-1][q]-3*P[i+1][q]+P[i+2][q])*t**3) for q in(0,1)))
    for i in range(0,len(T)-3,5): k.nosh.append(k.line([(a,-.5,b) for a,b in T[i:i+4]],.03,'#FFFFFF'))
    # keys already refused
    for a_,b_,r_,c_ in((-.35,-1.45,.4,'#7FB0E8'),(1.75,-1.45,2.7,'#8CCB4E'),(.62,-1.5,-.35,M)): key(k,(a_,b_,.08),(math.pi/2,0,r_),c_,.62)
    return k
def dome(k,cols,R,H,n=8,cut=1.42,sc=.1):
    "the cloth of an umbrella round the z axis, its rim near z=0"
    for i in range(n):
        v=[];f=[]; M=8
        for j in range(10):
            e=j/9*cut
            for m in range(M+1):
                u=m/M; a=(i+u)/n*TAU+TAU/n/2*0; w=1-sc*.55*math.sin(u*math.pi)*(j/9); v.append((math.cos(a)*math.sin(e)*R*w,math.sin(a)*math.sin(e)*R*w,math.cos(e)*H+sc*math.sin(u*math.pi)*(j/9)**2))
        for j in range(9):
            for m in range(M): q=j*(M+1)+m; f.append((q,q+M+1,q+M+2,q+1))
        k.mesh(v,f,cols[i%len(cols)])
def umbrella():
    k=N('#2F5566','#5E93A3',cam=(0,-9.2,2.1),aim=(0,0,1.6)); x=.6; Y='#FFC93C'; Q=['#FFD95E','#FFC42E','#D9942B','#A8691F']
    for a,w,h,c in((-2.3,1.3,2.3,'#548696'),(-.9,1.2,1.7,'#4F8090'),(.6,1.5,2.5,'#548696'),(2.3,1.4,1.9,'#4F8090')): k.box((a,2.9,h/2),(w,.1,h),k.solid(c),0)
    for a,b,r,c in((x,-.35,1.3,'#3C6C80'),(-1.5,-.7,.85,'#3C6C80'),(1.9,-1.35,.5,'#3C6C80')): k.ball((a,b,.004),r,k.solid(c),(1,.5,.006)); k.ball((a+.06,b-.04,.012),r*.72,k.solid('#4F8AA0'),(1,.48,.006))
    # the one who should be used to it
    with k.group((x,0,1.45),(0,.05,0),1):
        dome(k,[Q,['#FFF1B8','#FFE58A','#E0B04A','#B07F30']],1.42,1.08,8); k.ball((0,0,1.1),.09,'#F0435A')
        k.lathe((0,0,.0),[(1.36,.17),(0,.34)],k.solid('#8A5A1E'),sub=0)
    k.tube([(x,0,1.7),(x,0,.75)],.085,'#F0435A',smooth=False); k.ball((x,0,.74),.16,'#F0435A')
    for q in(-1,1): k.tube([(x,0,.72),(x+q*.22,-.05,.55),(x+q*.25,-.08,.3)],.07,'#F0435A'); k.lathe((x+q*.25,-.08,.06),[(.14,0),(.15,.34),(.17,.38),(.13,.38),(0,.3)],'#3A4FC0',sub=0); k.ball((x+q*.27,-.2,.1),.16,'#3A4FC0',(.95,1.3,.62))
    k.eyes(x-.06,-1.06,2.03,.25,.31,(.12,.42),flat=.5); k.brow(x-.06,-1.08,2.42,.31,.12,-.09,INK,.033)
    k.line([(x-.26,-1.36,1.71),(x-.16,-1.38,1.77),(x-.06,-1.39,1.71),(x+.04,-1.38,1.77),(x+.14,-1.36,1.71)],.03,INK)
    # the umbrella's umbrella
    a=Vector((x+1.32,-.75,2.12)); b=Vector((x+.62,-.62,3.02)); e=(b-a).to_track_quat('Z','Y').to_euler()
    k.tube([(x+1.1,-.35,1.72),(x+1.5,-.6,1.7),tuple(a)],.075,'#F0435A'); k.ball(tuple(a),.14,'#F0435A')
    k.tube([tuple(a-(b-a)*.28+Vector((.1,0,.03))),tuple(a-(b-a)*.3),tuple(a),tuple(b)],.03,'#FFFFFF')
    with k.group(tuple(a+(b-a)*.8),tuple(e),1): dome(k,['#F25C9A','#FFFFFF'],.72,.5,8,sc=.06); k.ball((0,0,.52),.05,'#FFFFFF')
    # no umbrella for him
    L=(-1.5,-.65,0); k.boxy(L,yaw=.06,size=1.08,face='stare',le=(-.7,-.2,.1),lh=(-.62,-.5,.1),re=(.7,-.2,.1),rh=(.62,-.5,.1))
    for p in((-2.13,-1.05,.5),(-.86,-1.05,.52),(-1.75,-1.14,.5),(-1.25,-1.14,.42),(-2.22,-.9,1.2),(-.78,-.9,1.12)): drop(k,*p,.055,'#8FDFFF')
    r=random.Random(7)
    for i in range(95):
        a,b,c=r.uniform(-3.2,3.2),r.uniform(-.9,2.3),r.uniform(.3,4.6)
        if abs(a-x)<1.45 and c<2.3 and b<1.4: continue
        k.nosh.append(k.line([(a,b,c),(a-.05,b,c+.26)],.011,'#BFE8F5'))
    for a,b in((-2.0,1.95),(-1.72,2.05),(-1.3,2.02),(-1.02,1.92)): drop(k,a,-.9,b,.04,'#DDF6FF',(a+1.5)*.8)
    return k
