import os
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__))
INK='#2B1A12'
import numpy as np
from mathutils import Matrix, Euler
LV=Vector((-.42,-.62,.74)).normalized()
def hx(h): return [int(h[i:i+2],16) for i in(1,3,5)]
def blend(a,b,t): return '#'+''.join('%02x'%round(x+(y-x)*t) for x,y in zip(hx(a),hx(b)))
def tones(h): return [blend(h,'#FFFFFF',.16),h,blend(h,'#1A1238',.2),blend(h,'#1A1238',.38)]
B=dict(k=["#FBCB8B","#F2AE5C","#D98D3E","#B06A2B"],inn="#8E5222",inl="#B5743A",limb=["#CF8440","#CF8440","#A05D22","#A05D22"])
DEMON=dict(k=["#F0545A","#CF2E36","#96161F","#650C14"],inn="#3E070C",inl="#7A121B",limb=["#B3202A","#B3202A","#6E0E17","#6E0E17"])
def V3(e): return (e[0],-e[2],e[1])      # his own space (y up, z out of the face) to Blender's
def rotE(r):
    ya,p,ro=r; ca,sa,cb,sb,cc,sc=math.cos(ya),math.sin(ya),math.cos(p),math.sin(p),math.cos(ro),math.sin(ro)
    def f(q):
        x,y,z=q; x,y=x*cc-y*sc,x*sc+y*cc; y,z=y*cb-z*sb,y*sb+z*cb; x,z=x*ca+z*sa,-x*sa+z*ca; return (x,y,z)
    return f
POSE=dict(stand=dict(le=(-.78,-.12,.05),lh=(-.66,-.42,.12),re=(.78,-.12,.05),rh=(.66,-.42,.12)),wave=dict(le=(-.8,-.14,.05),lh=(-.64,-.42,.14),re=(.92,.02,.1),rh=(.86,.56,.2),r=(0,0,.05)),hips=dict(le=(-1,-.12,.08),lh=(-.55,-.34,.24),re=(1,-.12,.08),rh=(.55,-.34,.24)),
 jump=dict(le=(-.88,.1,.05),lh=(-.86,.68,.1),re=(.88,.1,.05),rh=(.86,.68,.1),lk=(-.36,-.66,.2),lf=(-.34,-.7,-.22),rk=(.36,-.7,.26),rf=(.3,-.92,0),up=.42,r=(0,-.12,.08)),sit=dict(le=(-.76,-.2,-.05),lh=(-.68,-.46,-.2),re=(.76,-.2,-.05),rh=(.68,-.46,-.2),lk=(-.24,-.4,.62),lf=(-.28,-.42,.86),rk=(.24,-.4,.62),rf=(.28,-.42,.86),r=(0,-.08,0)),
 run=dict(le=(-.72,-.12,.34),lh=(-.62,.12,.62),re=(.74,-.1,-.36),rh=(.68,-.34,-.56),lk=(-.22,-.72,-.12),lf=(-.22,-.7,-.62),rk=(.22,-.6,.42),rf=(.22,-.98,.42),up=.06,r=(0,.2,0)),think=dict(le=(-.78,-.3,.2),lh=(-.2,-.36,.52),re=(.78,-.34,.22),rh=(.2,-.24,.54),r=(0,.04,-.07)),
 sneak=dict(le=(-.74,-.06,.4),lh=(-.5,0,.72),re=(.74,-.06,.4),rh=(.5,.1,.78),lk=(-.24,-.66,.24),lf=(-.24,-.9,.1),rk=(.24,-.62,.34),rf=(.24,-.84,.5),r=(0,.26,0)),fall=dict(le=(-.84,.16,.1),lh=(-1.02,.46,.3),re=(.84,.16,.1),rh=(1.04,.4,.3),lk=(-.36,-.62,.3),lf=(-.56,-.8,.5),rk=(.36,-.66,.2),rf=(.5,-.9,.42),up=.5,r=(0,.35,.5)))
class N(K):
    def __init__(s,ground='#F6C6A8',wall=None,cam=(0,-9.2,2.9),aim=(0,0,1.45),lens=62,hz=3.0):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S=bpy.context.scene; s.col=s.S.collection; s.mats={}; s.par=None; s.nosh=[]
        w=bpy.data.worlds.new('w'); s.S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=lin(wall or ground); s.w=w
        c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); s.col.objects.link(o); o.location=cam; o.rotation_euler=(Vector(aim)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.S.camera=o
        l=bpy.data.lights.new('s','SUN'); l.energy=3; l.angle=.004; o=bpy.data.objects.new('s',l); s.col.objects.link(o); o.rotation_euler=(-LV).to_track_quat('-Z','Y').to_euler()
        s.mesh([(-30,-14,0),(30,-14,0),(30,hz,0),(-30,hz,0)],[(0,1,2,3)],s.solid(ground))
        if wall: s.mesh([(-30,hz,0),(30,hz,0),(30,hz,20),(-30,hz,20)],[(0,1,2,3)],s.solid(wall))
    def area(s,*a,**k): pass
    def point(s,*a,**k): pass
    def _emit(s,key,build):
        if key in s.mats: return s.mats[key]
        m=bpy.data.materials.new('t'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); n.links.new(e.outputs[0],o.inputs[0]); build(n,e); s.mats[key]=m; return m
    def solid(s,c):
        def b(n,e): e.inputs[0].default_value=lin(c)
        return s._emit(('solid',c),b)
    def ramp(s,n,cols,th=(.72,.25,-.2)):
        g=n.nodes.new('ShaderNodeNewGeometry'); d=n.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=LV; n.links.new(g.outputs['Normal'],d.inputs[0])
        a=n.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; n.links.new(d.outputs['Value'],a.inputs[0])
        r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; E=r.color_ramp.elements; E[0].position=0; E[0].color=lin(cols[3]); E[1].position=th[2]*.5+.5; E[1].color=lin(cols[2])
        for t,c in((th[1],cols[1]),(th[0],cols[0])): q=E.new(t*.5+.5); q.color=lin(c)
        n.links.new(a.outputs[0],r.inputs[0]); return r
    def mat(s,c,*a,emit=0,**k):
        if isinstance(c,(list,tuple)): cols=list(c)
        else:
            if emit: return s.solid(c)
            cols=tones(c)
        def b(n,e): n.links.new(s.ramp(n,cols).outputs[0],e.inputs[0])
        return s._emit(('t',)+tuple(cols),b)
    def _m(s,m): return s.mat(m) if isinstance(m,(str,list,tuple)) else m
    def quad(s,pts,m,uv=None):
        o=s.mesh(pts,[(0,1,2,3)],m)
        if uv:
            l=o.data.uv_layers.new(); 
            for i,a in enumerate(((0,0),(1,0),(1,1),(0,1))): l.data[i].uv=a
        return o
    def pic(s,path):
        def b(n,e):
            t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); r=s.ramp(n,['#FFFFFF','#FFFFFF','#C8C2CC','#A8A0B0'],(.72,.3,-.15)); m=n.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; n.links.new(t.outputs[0],m.inputs[6]); n.links.new(r.outputs[0],m.inputs[7]); n.links.new(m.outputs[2],e.inputs[0])
        return s._emit(('pic',path),b)
    # props' eyes in his drawing style: white, dark pupil, one white dot
    def eyes(s,x,y,z,r,gap,look=(0,0),lid=0,lidc='#FFFFFF',sad=0,dark=False,flat=.4):
        W=s.mat(['#FFFFFF','#FFFFFF','#DCD8EA','#DCD8EA']); I=s.solid('#2B1A12')
        for k in(-1,1):
            ex=x+k*gap; s.ball((ex,y,z),r,W,(1,flat,1.08)); s.ball((ex+look[0]*r,y-r*flat*.75,z+look[1]*r),r*.52,I,(1,.4,1.05)); s.ball((ex+look[0]*r-r*.15,y-r*flat*1.12,z+look[1]*r+r*.2),r*.16,s.solid('#FFFFFF'),(1,.3,1))
            if lid:
                import bmesh; d=bpy.data.meshes.new('b'); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,1-2*lid),plane_no=(0,0,1),clear_inner=True); b.to_mesh(d); b.free()
                s.obj(bpy.data.objects.new('l',d),lidc,loc=(ex,y,z),rot=(0,k*sad,0),scale=(r*1.12,r*flat*1.75,r*1.2))
    def line(s,pts,r,c,**k): return s.tube(pts,r,s.solid(c),**k)
    # Boxy, with the measures, colors, poses and faces of the widget
    def boxy(s,loc=(0,0,0),yaw=-.3,size=1,face='happy',pose='stand',wear=None,neck=None,hat=None,pal=B,ground=True,rx=None,shut=False,**over):
        P=dict(lk=(-.2,-.7,.03),lf=(-.2,-.95,0),rk=(.2,-.7,.03),rf=(.2,-.95,0),up=0,r=(0,0,0)); P.update(POSE[pose]); P.update(over)
        W,H,D=.5,.46,.4; R=rotE(rx or P['r']); C=s.mat(pal['k']); inn=s.solid(pal['inn']); L=s.mat(pal['limb'])
        pts=[(a*W,b*H,c*D) for a in(-1,1) for b in(-1,1) for c in(-1,1)]+[P['lf'],P['rf'],P['lk'],P['rk']]; foot=min(R(p)[1] for p in pts)-.05
        T=lambda p:V3(R(p)); mt=Matrix([Vector(T((1,0,0))),Vector(T((0,0,-1))),Vector(T((0,1,0)))]).transposed()
        with s.group((loc[0],loc[1],loc[2]),(0,0,yaw),size):
            with s.group((0,0,(-foot if ground else 0)+P['up']),mt.to_euler()):
                t=.03
                for a,b in(((0,-D+t/2,0),(2*W,t,2*H)),((0,D-t/2,0),(2*W,t,2*H)),((-W+t/2,0,0),(t,2*D,2*H)),((W-t/2,0,0),(t,2*D,2*H)),((0,0,-H+t/2),(2*W,2*D,t))): s.box(a,b,C,.014,seg=2)
                s.quad([(-W+t,-D+t,H-.16),(W-t,-D+t,H-.16),(W-t,D-t,H-.16),(-W+t,D-t,H-.16)],inn); s.quad([(-W+t+.002,-D+t,H-.02),(-W+t+.002,D-t,H-.02),(-W+t+.002,D-t,H-.2),(-W+t+.002,-D+t,H-.2)],inn); s.quad([(W-t-.002,-D+t,H-.02),(W-t-.002,D-t,H-.02),(W-t-.002,D-t,H-.2),(W-t-.002,-D+t,H-.2)],s.solid(pal['inl'])); s.quad([(-W+t,D-t-.002,H-.02),(W-t,D-t-.002,H-.02),(W-t,D-t-.002,H-.2),(-W+t,D-t-.002,H-.2)],inn)
                f=f'{HERE}/face/{face}{1 if wear or neck else 0}.png'
                if pal is B: s.quad([(-W+.012,-D-.003,-H+.012),(W-.012,-D-.003,-H+.012),(W-.012,-D-.003,H-.012),(-W+.012,-D-.003,H-.012)],s.pic(f),uv=1)
                if shut: s.box((0,-D/2,H+.0),(2*W,D-.01,.035),C,.012,seg=2); s.box((0,D/2,H+.0),(2*W,D-.01,.035),C,.012,seg=2); s.box((0,0,H+.022),(.2,2*D+.01,.012),'#E9D9B8',0); s.box((0,-D-.004,H-.1),(.2,.012,.24),s.solid('#E9D9B8'),0)
                fl=.3; ca,sa=math.cos(.5)*fl,math.sin(.5)*fl
                for q in([(-W,H,D),(-W,H,-D),(-W-ca,H-sa,-D*.86),(-W-ca,H-sa,D*.86)],[(W,H,-D),(W,H,D),(W+ca,H-sa,D*.86),(W+ca,H-sa,-D*.86)],[(W,H,-D),(-W,H,-D),(-W*.9,H+fl*.42,-D-fl*.8),(W*.9,H+fl*.42,-D-fl*.8)]) if not shut else ():
                    o=s.quad([V3(p) for p in q],C); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.025; m.offset=0
                N_=16
                def limb(a,e,h,toe=None):
                    o=[]
                    for i in range(N_+1): t=i/N_; u=1-t; k=2*u*t; o.append(tuple(u*u*a[j]+k*(e[j]*1.32-(a[j]+h[j])*.16)+t*t*h[j] for j in range(3)))
                    if toe: o+=[tuple(h[j]+toe[j]*i/4 for j in range(3)) for i in range(1,5)]
                    return [V3(p) for p in o]
                def toe(k):
                    a,b=Vector(P[k+'f']),Vector(P[k+'k']); d=(a-b).normalized(); return (0,.15,.02) if abs(d[2])>.75 else (0,.01,.15)
                Ls=[(limb((-W+.02,-.08,.04),P['le'],P['lh']),.0575,.087),(limb((W-.02,-.08,.04),P['re'],P['rh']),.0575,.087),(limb((-.2,-H+.02,0),P['lk'],P['lf'],toe('l')),.065,.078),(limb((.2,-H+.02,0),P['rk'],P['rf'],toe('r')),.065,.078)]
                for i,(p,r,e) in enumerate(Ls):
                    s.tube(p,r,L,smooth=False); s.ball(p[-1],e,L)
                    if wear:
                        c=dict(pajamas='#8FB8F5',suit='#2F3650',sweater='#D9463F')[wear]
                        if i<2 or wear!='sweater': s.tube(p[:12 if i<2 else 15],r*1.24,c,smooth=False)
                if wear:
                    c=dict(pajamas='#8FB8F5',suit='#2F3650',sweater='#D9463F')[wear]; e=.012; s.box((0,0,(-.215-H)/2-.004),(2*W+2*e,2*D+2*e,H-.215+.012),c,.012,seg=2)
                    if wear=='pajamas':
                        for u in(-.85,-.5,-.15,.2,.55,.9):
                            for du,yy in((0,-.265),(.17,-.34),(0,-.415)):
                                if abs(u+du)<.97: s.ball(((u+du)*W,-D-e,yy),.016,s.solid('#FFFFFF'),(1,.2,1)); s.ball((W+e,(u+du)*D,yy),.016,s.solid('#D3DBF2'),(.2,1,1))
                    if wear=='suit': s.mesh([(-.18,-D-e-.004,-.215),(.18,-D-e-.004,-.215),(0,-D-e-.004,-H)],[(0,2,1)],s.solid('#FFFFFF'))
                if neck:
                    c=neck if neck!='tie' else '#3F86E0'; y=-D-.03; s.mesh([(-.05,y,-.27),(.05,y,-.27),(.09,y,-.52),(0,y,-.6),(-.09,y,-.52)],[(4,3,2,1,0)],s.solid(c)); s.mesh([(-.065,y-.004,-.23),(.065,y-.004,-.23),(.04,y-.004,-.29),(-.04,y-.004,-.29)],[(3,2,1,0)],s.solid(blend(c,'#1A1238',.2)))
                if hat: 
                    with s.group((0,0,H+.01),(0,0,0),1.15): hat(s)
    def render(s,out,samples=20,w=684,h=716,tint='#1A1238',dark=.26):
        S=s.S; S.render.engine='CYCLES'; S.cycles.samples=samples; S.cycles.use_denoising=False; S.cycles.use_adaptive_sampling=False; S.cycles.max_bounces=0; S.cycles.pixel_filter_type='BLACKMAN_HARRIS'; S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.file_format='PNG'
        for o in bpy.data.objects:
            if o.type=='LIGHT': o.hide_render=True
        S.render.filepath='/tmp/a.png'; bpy.ops.render.render(write_still=True)
        for o in bpy.data.objects:
            if o.type=='LIGHT': o.hide_render=False
        for o in s.nosh: o.hide_render=True
        m=bpy.data.materials.new('o'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); O=n.nodes.new('ShaderNodeOutputMaterial'); A=n.nodes.new('ShaderNodeAddShader'); D=n.nodes.new('ShaderNodeBsdfDiffuse'); D.inputs[0].default_value=(1,0,0,1); E=n.nodes.new('ShaderNodeEmission'); g=n.nodes.new('ShaderNodeNewGeometry'); d=n.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=LV; t=n.nodes.new('ShaderNodeMath'); t.operation='GREATER_THAN'; t.inputs[1].default_value=.12; c=n.nodes.new('ShaderNodeCombineColor')
        n.links.new(g.outputs['Normal'],d.inputs[0]); n.links.new(d.outputs['Value'],t.inputs[0]); n.links.new(t.outputs[0],c.inputs[2]); n.links.new(c.outputs[0],E.inputs[0]); n.links.new(D.outputs[0],A.inputs[0]); n.links.new(E.outputs[0],A.inputs[1]); n.links.new(A.outputs[0],O.inputs[0])
        S.view_layers[0].material_override=m; s.w.node_tree.nodes['Background'].inputs[1].default_value=0; S.view_settings.view_transform='Raw'; S.cycles.samples=samples*2; S.render.filepath='/tmp/b.png'; bpy.ops.render.render(write_still=True)
        from PIL import Image
        a=np.asarray(Image.open('/tmp/a.png').convert('RGB')).astype(float); b=np.asarray(Image.open('/tmp/b.png').convert('RGB')).astype(float)/255
        sh=np.clip(b[...,2]-np.clip(b[...,0]*9,0,1),0,1)[...,None]*dark; Image.fromarray((a*(1-sh)+np.array(hx(tint))*sh).clip(0,255).astype('uint8')).save(out,quality=92,subsampling=0)
