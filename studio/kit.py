import bpy, math, sys, random
from mathutils import Vector
TAU=math.tau
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
class K:
    def __init__(s,ground='#F6C6A8',wall=None,key=900,cam=(0,-9.2,2.6),aim=(0,0,1.45),lens=62,keycol='#FFF1DF',fill='#DDE8FF',world=.55):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S=bpy.context.scene; s.col=s.S.collection; s.mats={}; s.par=None
        w=bpy.data.worlds.new('w'); s.S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=lin(fill); b.inputs[1].default_value=world
        c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); s.col.objects.link(o); o.location=cam; o.rotation_euler=(Vector(aim)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.S.camera=o; s.cam=o
        s.area((-4,-5,7),(0,0,1),key,4,keycol); s.area((5,2.5,5),(0,0,1.2),key*.55,2.5,'#FFFFFF'); s.area((4,-6,2),(0,0,1),key*.12,4,fill)
        if ground: s.stage(ground,wall or ground)
    def area(s,loc,to,power,size,col='#FFFFFF'):
        l=bpy.data.lights.new('l','AREA'); l.energy=power; l.size=size; l.color=lin(col)[:3]; o=bpy.data.objects.new('l',l); s.col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
    def point(s,loc,power,col='#FFD9A0',r=.15):
        l=bpy.data.lights.new('p','POINT'); l.energy=power; l.shadow_soft_size=r; l.color=lin(col)[:3]; o=bpy.data.objects.new('p',l); s.col.objects.link(o); o.location=loc; return o
    def mat(s,c,rough=.55,emit=0,bump=0,glass=0,metal=0,coat=0,sss=0):
        k=(c,rough,emit,bump,glass,metal,coat,sss)
        if k in s.mats: return s.mats[k]
        m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; p=n.nodes['Principled BSDF']; I=p.inputs
        I['Base Color'].default_value=lin(c); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat
        if emit: I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=emit
        if glass: I['Transmission Weight'].default_value=glass; I['IOR'].default_value=1.3
        if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.3,.15,.1)
        if bump:
            t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=60 if bump<.5 else 14; t.inputs['Detail'].default_value=6; b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.02; n.links.new(t.outputs[0],b.inputs['Height']); n.links.new(b.outputs[0],I['Normal'])
        s.mats[k]=m; return m
    def _m(s,m): return s.mat(m) if isinstance(m,str) else m
    def obj(s,o,m,loc=(0,0,0),rot=(0,0,0),scale=None,smooth=True):
        if o.name not in s.col.objects: s.col.objects.link(o)
        o.location=loc; o.rotation_euler=rot
        if scale: o.scale=scale
        if s.par: o.parent=s.par
        o.data.materials.append(s._m(m))
        if smooth and hasattr(o.data,'polygons'):
            for p in o.data.polygons: p.use_smooth=True
        return o
    def mesh(s,v,f,m,**k):
        d=bpy.data.meshes.new('m'); d.from_pydata(v,[],f); d.update(); return s.obj(bpy.data.objects.new('m',d),m,**k)
    def box(s,loc,size,m,r=.05,rot=(0,0,0),seg=4):
        x,y,z=[a/2 for a in size]; v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
        o=s.mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,loc=loc,rot=rot)
        if r: b=o.modifiers.new('b','BEVEL'); b.width=min(r,min(size)*.49); b.segments=seg; b.harden_normals=False; o.modifiers.new('n','WEIGHTED_NORMAL')
        return o
    def ball(s,loc,r,m,scale=(1,1,1),rot=(0,0,0)):
        import bmesh; d=bpy.data.meshes.new('b'); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1); b.to_mesh(d); b.free()
        r3=[r*a for a in scale]; return s.obj(bpy.data.objects.new('b',d),m,loc=loc,rot=rot,scale=r3)
    def lathe(s,loc,prof,m,rot=(0,0,0),n=56,scale=None,sub=1):
        v=[];f=[]
        for r,z in prof:
            for i in range(n): a=i/n*TAU; v.append((r*math.cos(a),r*math.sin(a),z))
        for j in range(len(prof)-1):
            for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        o=s.mesh(v,f,m,loc=loc,rot=rot,scale=scale)
        if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1
        return o
    def tube(s,pts,r,m,loc=(0,0,0),rot=(0,0,0),smooth=True,taper=None,cyc=False):
        c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; c.resolution_u=16
        if smooth:
            p=c.splines.new('BEZIER'); p.bezier_points.add(len(pts)-1)
            for i,a in enumerate(pts): b=p.bezier_points[i]; b.co=a; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=taper[i] if taper else 1
        else:
            p=c.splines.new('POLY'); p.points.add(len(pts)-1)
            for i,a in enumerate(pts): p.points[i].co=(*a,1); p.points[i].radius=taper[i] if taper else 1
        p.use_cyclic_u=cyc; return s.obj(bpy.data.objects.new('t',c),m,loc=loc,rot=rot)
    def plate(s,pts,th,m,loc=(0,0,0),rot=(0,0,0),r=.02,smooth=False):
        "flat outline in x,z given a thickness along y"
        c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=th/2; c.bevel_depth=r; c.bevel_resolution=4; c.resolution_u=14
        if smooth:
            p=c.splines.new('BEZIER'); p.bezier_points.add(len(pts)-1)
            for i,a in enumerate(pts): b=p.bezier_points[i]; b.co=(a[0],a[1],0); b.handle_left_type=b.handle_right_type='AUTO'
        else:
            p=c.splines.new('POLY'); p.points.add(len(pts)-1)
            for i,a in enumerate(pts): p.points[i].co=(a[0],a[1],0,1)
        p.use_cyclic_u=True; return s.obj(bpy.data.objects.new('p',c),m,loc=loc,rot=(math.pi/2+rot[0],rot[1],rot[2]))
    def text(s,t,loc,size,m,rot=(math.pi/2,0,0),th=.01,font=None,align='CENTER'):
        c=bpy.data.curves.new('x','FONT'); c.body=t; c.size=size; c.extrude=th; c.align_x=align; c.align_y='CENTER'
        if font: c.font=bpy.data.fonts.load(font)
        return s.obj(bpy.data.objects.new('x',c),m,loc=loc,rot=rot)
    def group(s,loc=(0,0,0),rot=(0,0,0),scale=1):
        o=bpy.data.objects.new('g',None); s.col.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3; o.parent=s.par; old=s.par; s.par=o
        class G:
            def __enter__(_): return o
            def __exit__(_,*a): s.par=old
        return G()
    def stage(s,g,w):
        R=1.6; y=3.2; prof=[(-14,0)]+[(y-R+R*math.sin(a*math.pi/2/10),R-R*math.cos(a*math.pi/2/10)) for a in range(11)]+[(y,14)]
        v=[(x,a,b) for a,b in prof for x in(-16,16)]; f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]; s.mesh(v,f,s.mat(g,.8))
        if w!=g:
            s.mesh([(-16,y-.02,R),(16,y-.02,R),(16,y-.02,14),(-16,y-.02,14)],[(0,1,2,3)],s.mat(w,.9))
    # ---- faces ----
    def eyes(s,x,y,z,r,gap,look=(0,0),lid=0,lidc='#FFFFFF',sad=0,dark=False,flat=.55):
        for k in(-1,1):
            ex=x+k*gap
            if dark: s.ball((ex,y,z),r,s.mat('#1D1410',.12,coat=1),(.82,flat,1)); s.ball((ex-r*.28,y-r*flat*.86,z+r*.38),r*.24,s.mat('#FFFFFF',.3,emit=.6),(1,.5,1)); continue
            s.ball((ex,y,z),r,s.mat('#FFFFFF',.18,coat=.6),(1,flat,1.05))
            s.ball((ex+look[0]*r,y-r*flat*.72,z+look[1]*r),r*.5,s.mat('#1D1410',.1,coat=1),(1,.45,1)); s.ball((ex+look[0]*r-r*.14,y-r*flat*.98,z+look[1]*r+r*.2),r*.13,s.mat('#FFFFFF',.3,emit=.8),(1,.4,1))
            if lid:
                import bmesh; d=bpy.data.meshes.new('b'); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1); geom=b.verts[:]+b.edges[:]+b.faces[:]; bmesh.ops.bisect_plane(b,geom=geom,plane_co=(0,0,1-2*lid),plane_no=(0,0,1),clear_inner=True); b.to_mesh(d); b.free()
                s.obj(bpy.data.objects.new('l',d),lidc,loc=(ex,y,z),rot=(0,k*sad,0),scale=(r*1.1,r*flat*1.55,r*1.14))
    def smile(s,x,y,z,w,h,m='#5A2A16',r=.022,): s.tube([(x-w,y,z+h),(x-w*.55,y-.005,z+h*.2),(x,y-.01,z),(x+w*.55,y-.005,z+h*.2),(x+w,y,z+h)],r,s.mat(m,.5))
    def brow(s,x,y,z,gap,w,tilt,m='#4A2412',r=.026):
        for k in(-1,1): s.tube([(x+k*(gap-w),y,z-tilt),(x+k*gap,y-.01,z+.02),(x+k*(gap+w),y,z+tilt)],r,m)
    # ---- Boxy ----
    def boxy(s,loc=(0,0,0),rot=0,scale=1,face='happy',arms=None,legs=None,lift=.52,tilt=(0,0),wear=None,flaps=(1.05,1.05,.9,.9)):
        C=s.mat('#E9A04C',.78,bump=.12); C2=s.mat('#D98A38',.8,bump=.12); IN=s.mat('#A7652B',.9); L=s.mat('#CF7F33',.6)
        W,D,H=1.12,.92,1.0
        with s.group(loc,(0,0,rot),scale):
            legs=legs or [[(-.26,0,lift+.05),(-.27,-.02,.3),(-.27,-.02,.08)],[(.26,0,lift+.05),(.27,-.02,.3),(.27,-.02,.08)]]
            for g in legs: s.tube(g,.062,L); e=g[-1]; s.ball((e[0],e[1]-.06,max(e[2]-.0,.075)),.115,L,(.95,1.45,.68))
            with s.group((0,0,lift),(tilt[0],tilt[1],0)):
                t=.045
                for a,b in(((0,-D/2,H/2),(W,t,H)),((0,D/2,H/2),(W,t,H)),((-W/2,0,H/2),(t,D,H)),((W/2,0,H/2),(t,D,H)),((0,0,t/2),(W,D,t))): s.box(a,b,C,.02)
                s.box((0,0,H*.72),(W-.06,D-.06,.02),IN,0)
                f1,f2,f3,f4=flaps
                with s.group((0,-D/2,H),(f1,0,0)): s.box((0,-.17,0),(W-.04,.36,.035),C2,.015)
                with s.group((0,D/2,H),(-f2,0,0)): s.box((0,.17,0),(W-.04,.36,.035),C2,.015)
                with s.group((-W/2,0,H),(0,-f3,0)): s.box((-.18,0,0),(.38,D-.04,.035),C2,.015)
                with s.group((W/2,0,H),(0,f4,0)): s.box((.18,0,0),(.38,D-.04,.035),C2,.015)
                if wear=='pajamas':
                    P=s.mat('#8FB8F5',.85); s.box((0,0,.21),(W+.07,D+.07,.44),P,.05)
                    for i in range(26): a=random.Random(i); s.ball((a.uniform(-.52,.52),-D/2-.035,a.uniform(.05,.38)),.022,'#FFFFFF',(1,.3,1))
                y=-D/2-.02; z=.56
                if face=='sleep':
                    for k in(-1,1): s.tube([(k*.24-.1,y-.02,z+.02),(k*.24,y-.03,z-.035),(k*.24+.1,y-.02,z+.02)],.02,'#3A1D0E')
                    s.ball((0,y,z-.2),.05,'#5A2A16',(1,.4,1.1))
                elif face=='star':
                    for k in(-1,1): s.plate([(math.sin(i*TAU/10)*(.15 if i%2==0 else .068),math.cos(i*TAU/10)*(.15 if i%2==0 else .068)) for i in range(10)],.03,s.mat('#FFFFFF',.3,emit=.25),loc=(k*.24,y-.02,z+.02),r=.012)
                    s.mouth(y,z)
                elif face in('panic','sad','worry'):
                    s.eyes(0,y,z+.03,.13,.23,(0,-.1),flat=.4); s.brow(0,y-.02,z+.23,.24,.09,-.045)
                    s.tube([(-.11,y-.02,z-.24),(-.05,y-.03,z-.19),(0,y-.03,z-.23),(.05,y-.03,z-.19),(.11,y-.02,z-.24)],.02,'#5A2A16')
                elif face=='sly':
                    s.eyes(0,y,z+.02,.13,.23,(.25,0),lid=.45,lidc='#D98A38',flat=.4); s.brow(0,y-.03,z+.2,.24,.1,.04); s.smile(.03,y-.02,z-.23,.12,.05)
                elif face=='grin':
                    s.eyes(0,y,z+.05,.13,.23,(.1,0),lid=.35,lidc='#D98A38',sad=-.4,flat=.4); s.mouth(y,z,wide=1.45,teeth=1)
                else:
                    s.eyes(0,y,z+.02,.1,.23,dark=True,flat=.4)
                    if face=='happy': s.mouth(y,z)
                    else: s.smile(0,y-.02,z-.21,.1,.06)
                for k in(-1,1): s.ball((k*.42,y+.005,z-.14),.078,s.mat('#F2836B',.7),(1,.16,.72))
                if wear in('tie','suit','pajamas'):
                    T=s.mat('#2F6BE0' if wear!='suit' else '#D8352A',.5); s.plate([(-.06,.0),(.06,.0),(.045,-.09),(-.045,-.09)],.05,T,loc=(0,y-.06,.3),r=.012); s.plate([(-.04,0),(.04,0),(.085,-.26),(0,-.36),(-.085,-.26)],.04,T,loc=(0,y-.06,.21),r=.012)
                arms=arms or [[(-.56,0,.42),(-.78,-.05,.28),(-.74,-.15,.05)],[(.56,0,.42),(.78,-.05,.28),(.74,-.15,.05)]]
                sl=s.mat('#8FB8F5',.85)
                for g in arms:
                    s.tube(g,.058,L); s.ball(g[-1],.1,L)
                    if wear=='pajamas': s.tube(g[:-1]+[tuple(Vector(g[-2]).lerp(Vector(g[-1]),.65))],.085,sl)
            if wear=='pajamas':
                for g in legs: s.tube([g[0],tuple(Vector(g[1])),tuple(Vector(g[1]).lerp(Vector(g[-1]),.6))],.092,s.mat('#8FB8F5',.85))
    def mouth(s,y,z,wide=1,teeth=0):
        pts=[(-.12*wide,.0),(0,-.025),(.12*wide,.0),(.07*wide,-.12),(0,-.15),(-.07*wide,-.12)]
        s.plate(pts,.012,s.mat('#6B2217',.5),loc=(0,y-.005,z-.14),r=.012,smooth=True)
        if teeth: s.box((0,y-.03,z-.17),(.2*wide,.02,.045),s.mat('#FFFFFF',.25),.012)
        else: s.ball((0,y-.02,z-.265),.05,s.mat('#EE6C6C',.4),(1.1,.3,.5))
    def render(s,out,samples=40,w=684,h=716,exposure=0):
        S=s.S; S.render.engine='CYCLES'; S.cycles.samples=samples; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=6; S.render.resolution_x=w; S.render.resolution_y=h; S.render.resolution_percentage=100; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=exposure
        S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=90; S.render.filepath=out; bpy.ops.render.render(write_still=True)
