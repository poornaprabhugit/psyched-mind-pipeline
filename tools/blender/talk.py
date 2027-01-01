"""Rough code-built Arjun + Maya in Blender with voice-driven mouths.
blender -b -P talk.py -- still f1,f2 out_dir | frames a b out_dir      (needs scene.json: lines with cues)"""
import bpy,sys,math,random,json,os
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
HERE=os.path.dirname(os.path.abspath(__file__));A_=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;FPS=24
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
G=lambda x,s:math.exp(-(x/s)**2)
def mat(n,c,r=.5,sss=0,spec=.5,vc=False,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=spec;b.inputs['Coat Weight'].default_value=coat
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.06
    if vc:a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='col';nt.links.new(a.outputs['Color'],b.inputs['Base Color'])
    return m
def obj(n,d,m=None,par=None):
    o=bpy.data.objects.new(n,d);S.collection.objects.link(o)
    if m:d.materials.append(m)
    if par:o.parent=par
    return o
def mesh(n,v,f,m,par=None,sub=0):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);d.update()
    for p in d.polygons:p.use_smooth=True
    o=obj(n,d,m,par)
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    return o
def sph(nu=32,nv=20):
    v=[(math.sin(math.pi*j/nv)*math.sin(2*math.pi*i/nu),-math.sin(math.pi*j/nv)*math.cos(2*math.pi*i/nu),math.cos(math.pi*j/nv)) for j in range(nv+1) for i in range(nu)]
    f=[(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu) for j in range(nv) for i in range(nu)];return v,f
def ball(n,l,s,m,par,nu=32,nv=20):
    v,f=sph(nu,nv);o=mesh(n,v,f,m,par);o.location=l;o.scale=s;return o
def tube(n,paths,m,par,bev=1,res=3,flat=None,cyc=False):   # paths: list of [(x,y,z,radius)]
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=bev;c.bevel_resolution=res;c.resolution_u=4;c.use_fill_caps=True
    for p in paths:
        s=c.splines.new('NURBS');s.points.add(len(p)-1)
        for q,(x,y,z,r) in zip(s.points,p):q.co=(x,y,z,1);q.radius=r
        s.use_endpoint_u=not cyc;s.use_cyclic_u=cyc;s.order_u=4
    return obj(n,c,m,par)
def torus(n,l,R,r,m,par,rot=(0,0,0),sc=(1,1,1),seg=64):
    o=tube(n,[[(R*math.cos(2*math.pi*i/seg),R*math.sin(2*math.pi*i/seg),0,1) for i in range(seg)]],m,par,r,4,cyc=True);o.location=l;o.rotation_euler=rot;o.scale=sc;return o
def eyemat(col):
    m=mat('eye',(1,1,1),.08,0,.6,coat=1);nt=m.node_tree;L=nt.links.new;N=nt.nodes.new
    t=N('ShaderNodeTexCoord');n=N('ShaderNodeVectorMath');n.operation='NORMALIZE';d=N('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';d.inputs[1].default_value=(0,-1,0)
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.86,.84,.82,1);e[1].position=1;e[1].color=(.003,.002,.002,1)
    for p,c in ((.795,(.9,.88,.86)),(.805,tuple(x*.18 for x in col)),(.83,tuple(x*.55 for x in col)),(.90,tuple(min(1,x*1.5) for x in col)),(.957,tuple(x*.7 for x in col)),(.962,(.003,.002,.002))):q=e.new(p);q.color=(*c,1)
    L(t.outputs['Object'],n.inputs[0]);L(n.outputs[0],d.inputs[0]);L(d.outputs['Value'],r.inputs[0]);L(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);return m
# viseme -> half width, opening, lip push, tongue, smile lift
VS=dict(X=(.215,0,0,0,.05),A=(.185,0,0,0,.02),B=(.215,.075,0,0,.03),C=(.205,.16,0,.2,.03),D=(.215,.27,0,.4,.03),E=(.145,.17,.3,.2,0),F=(.085,.08,1,0,0),G=(.19,.045,0,0,.02),H=(.19,.16,0,1,.02))
EX,EZ=.335,.09
def character(k,x,turn):
    M=k=='M';rg=random.Random(7 if M else 3);root=obj(k,None);root.location=(x,0,0);root.rotation_euler=(0,0,turn*.5)
    H=obj(k+'H',None,par=root);H.location=(0,.05,-.95)          # head pivot = neck
    HC=obj(k+'HC',None,par=H);HC.location=(0,-.05,.95)
    wj=.10 if M else -.02
    def P(n,g=1,feat=True):
        a,b,c=n;X=.93*a;Y=.84*b;Z=.97*c;t=sst(.05,-1,c);X*=1-wj*t;X*=1+.07*G(c+.35,.3);X*=g;Y*=g;Z*=g
        if feat and b<0:
            Y-=(.12 if M else .18)*G(X,.075 if M else .10)*G(Z+(.19 if M else .17),.075 if M else .095)+(.025 if M else .05)*G(X,.07)*G(Z+.0,.16)
            Y+=.09*G(abs(X)-EX,.2)*G(Z-EZ,.19);Y-=.035*G(abs(X)-.42,.2)*G(Z+.3,.17);Y-=.045*G(X,.16)*G(Z+.84,.12)
        return X,Y,Z
    v,f=sph(220,150);hv=[P(n) for n in v]
    base=(.80,.33,.165) if M else (.62,.235,.105)
    skin=mat('skin'+k,base,.42,.25,.35,vc=True);lid=mat('lid'+k,tuple(c*(.80 if M else .93) for c in base),.45,.2,.3);plain=mat('sk'+k,base,.45,.25,.3)
    hd=mesh(k+'head',hv,f,skin,HC)
    col=hd.data.color_attributes.new('col','FLOAT_COLOR','POINT')
    for i,(X,Y,Z) in enumerate(hv):
        c=Vector(base);fr=Y<0
        if fr:
            bl=G(abs(X)-.50,.17)*G(Z+.27,.14)*(.6 if M else .28);c=c.lerp(Vector((.82,.16,.12)),bl);c=c.lerp(Vector((.8,.25,.16)),.3*G(X,.1)*G(Z+.17,.1))
        if not M:
            lo=-.43+.30*sst(.34,.72,abs(X));bd=sst(lo+.05,lo-.10,Z)*(1-sst(.25,.5,Y));mu=G(Z+.385-.10*abs(X)*-1+.0,.035)*sst(.27,.2,abs(X))*fr
            hole=G(X,.25)*G(Z+.49,.055);bd=max(bd*(1-.75*hole),mu*.85);c=c.lerp(Vector((.045,.022,.014)),.72*bd*(.82+.3*rg.random()))
        col.data[i].color=(*c,1)
    hd.shape_key_add(name='Basis');jw=hd.shape_key_add(name='jaw')
    for i,(X,Y,Z) in enumerate(hv):
        t=sst(-.45,-.75,Z)*sst(.35,-.2,Y);jw.data[i].co=(X,Y+.02*t,Z-.12*t)
    bvh=BVHTree.FromPolygons(hv,f)
    def sy(X,Z,off=0):
        h=bvh.ray_cast(Vector((X,-3,Z)),Vector((0,1,0)))[0];return (h.y if h else 0)-off
    # ears
    for s in (-1,1):
        ball('ear',(s*.95,.02,-.08),(.13,.16,.22),plain,HC).rotation_euler=(0,0,s*.35);ball('earin',(s*1.0,-.10,-.08),(.06,.07,.13),lid,HC)
    # eyes
    em=eyemat((.10,.036,.012));EY=[];LD=[];sc=(.255,.175,.265) if M else (.235,.165,.24);hl=mat('hl',(1,1,1));hl.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1);hl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2
    lash=mat('lash',(.012,.007,.006),.5)
    for s in (-1,1):
        E=obj('eye',None,par=HC);E.location=(s*EX,sy(EX,EZ)+.075,EZ);E.scale=sc;E.rotation_euler=(0,0,s*.16)
        e=ball('ball',(0,0,0),(1,1,1),em,E,48,32);EY.append(e);ball('hl',(-.22,-.93,.30),(.085,.05,.085),hl,E,12,8)
        def shell(up):
            vv=[];ff=[];nu,nv=36,12
            for j in range(nv+1):
                for i in range(nu):
                    t=math.pi/2*(1-j/nv);a=2*math.pi*i/nu;r=1.075+(.035 if j==0 else 0);vv.append((r*math.sin(t)*math.sin(a),-r*math.sin(t)*math.cos(a),(r*math.cos(t)-.02*(j==0))*(1 if up else -1)))
            for j in range(nv):
                for i in range(nu):ff.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
            return mesh('lid',vv,ff,lid,E)
        U=shell(True);U.rotation_euler=(math.radians(-29 if M else -25),0,0);LD.append(U);D=shell(False);D.rotation_euler=(math.radians(44),0,0)
        rim=[(1.09*math.sin(a),-1.09*math.cos(a),0,(.055 if M else .025)*(1.15-.5*abs(a)/1.4)) for a in [-1.35+2.7*i/16 for i in range(17)]]
        L=[rim]
        if M:
            for j in range(6):
                a=s*(.45+.16*j);L.append([(1.09*math.sin(a),-1.09*math.cos(a),0,.045),(1.22*math.sin(a+s*.03),-1.2*math.cos(a),.08,.032),(1.34*math.sin(a+s*.06),-1.28*math.cos(a),.22,.004)])
        tube('lash',L,lash,U)
    # brows
    BR=[]
    for s in (-1,1):
        pts=[]
        for i in range(8):
            q=i/7;X=s*((.15 if M else .13)+(.38 if M else .43)*q);Z=(.40 if M else .385)+.085*math.sin(math.pi*min(1,q*.95+.08))-.05*q;r=(.021 if M else .046)*(.55+1.0*math.sin(math.pi*(.12+.80*q)));pts.append((X,sy(X,Z,.012),Z,r))
        b=tube('brow',[pts],mat('brow',(.016,.009,.006),.7),HC,1,3);BR.append(b)
    # mouth
    zc=-.50 if M else -.52;N=20;lr=.030 if M else .020
    def curves(vs):
        w,o,p,tn,sm=VS[vs];w*=(1.18 if M else 1.28);o*=1.12;sm*=1.35;up=[];lo=[]
        for i in range(N+1):
            q=-1+2*i/N;X=w*q;b=max(0,1-q*q)**.6;l=sm*q*q;cup=-.010*G(q,.16) if M else 0
            up.append((X,zc+l+.34*o*b+cup));lo.append((X,zc+l-.66*o*b-.002*b))
        return up,lo,p
    def lips(vs):
        up,lo,p=curves(vs);out=[];C=8
        for cv,sg,rr in ((up,1,lr),(lo,-1,lr*1.35)):
            for i,(X,Z) in enumerate(cv):
                q=-1+2*i/N;r=rr*(.38+.62*max(0,1-abs(q)**3))*(1+.35*p);c=(X,sy(X,Z,.006+.07*p*(1-q*q)),Z+sg*r*.75)
                for j in range(C):
                    a=2*math.pi*j/C;out.append((c[0],c[1]-r*.95*math.cos(a),c[2]+r*math.sin(a)))
        return out
    def strip(vs,a,b,wd,off):   # patch between curves: a,b -> (upper z, lower z) fn(gap)
        up,lo,p=curves(vs);out=[];R=5
        for j in range(R):
            for i in range(N+1):
                X=up[i][0]*wd;k2=(X/(abs(up[0][0])+1e-6)+1)/2*N;i0=min(N-1,int(k2));t=k2-i0;u=up[i0][1]*(1-t)+up[i0+1][1]*t;l=lo[i0][1]*(1-t)+lo[i0+1][1]*t
                za=a(u,l);zb=b(u,l) if b else u-min(.066*(1-abs(X/(abs(up[0][0])*.86))**3) if abs(X)<abs(up[0][0])*.86 else 0,(u-l)*.7);Z=za+(zb-za)*j/(R-1);out.append((X,sy(X,Z,off+.05*p),Z))
        return out
    fl=[];C=8
    for h in range(2):
        for i in range(N):
            for j in range(C):o0=h*(N+1)*C;fl.append((o0+i*C+j,o0+(i+1)*C+j,o0+(i+1)*C+(j+1)%C,o0+i*C+(j+1)%C))
    fs=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(4) for i in range(N)]
    MO=[]
    tg=lambda vs:.035+.10*VS[vs][3]
    parts=[('lips',lips,fl,mat('lips'+k,(.68,.12,.13) if M else (.42,.155,.10),.33 if M else .5,.2,.5)),
      ('in',lambda s:strip(s,lambda u,l:u,lambda u,l:l,1,.003),fs,mat('in',(.045,.006,.006),.9,0,.1)),
      ('teeth',lambda s:strip(s,lambda u,l:u,None,.80,.009),fs,mat('teeth',(.88,.85,.80),.2)),
      ('tongue',lambda s:strip(s,lambda u,l:l+min((u-l)*.55,tg(s)),lambda u,l:l,.68,.007),fs,mat('tongue',(.62,.13,.13),.35))]
    for n,fn,fc,m in parts:
        o=mesh(k+n,fn('X'),fc,m,HC);o.shape_key_add(name='Basis')
        for vs in VS:
            if vs!='X':
                kb=o.shape_key_add(name=vs)
                for d,c in zip(kb.data,fn(vs)):d.co=c
        MO.append(o)
    # hair
    hc=(.050,.021,.013) if M else (.014,.010,.010);hm=mat('hair'+k,hc,.42,0,.5);hv2=[P(n,1.045,False) for n in v]
    def cap(n):
        a,b,c=n
        if M:return c>.86-.62*abs(a)**1.2 or (b>-.50+.0*c and c>-.75 and b>-.15-.55*sst(0,.75,c))
        return c>.60 or (b>.02-.55*sst(.15,.65,c) and c>-.45)
    keep=[all(cap(v[i]) for i in q) for q in f];mesh(k+'cap',hv2,[q for q,z in zip(f,keep) if z],hm,HC)
    L=[]
    dirv=lambda th,az:(math.sin(th)*math.sin(az),-math.sin(th)*math.cos(az),math.cos(th))
    if M:
        for i in range(330):
            s=rg.choice((-1,1));A=math.radians(rg.uniform(66,180));g=rg.uniform(1.045,1.15);ph=rg.uniform(0,6.28);am=rg.uniform(.05,.11);ln=rg.uniform(-2.15,-1.45);r0=rg.uniform(.045,.075);p=[];st=rg.uniform(0,.35)
            for j in range(9):
                th=math.radians(4+st*40+(100-st*40)*j/8);az=s*A*(.42+.58*(j/8)**.8);X,Y,Z=P(dirv(th,az),g+.05*G(math.degrees(th)-25,25),False);p.append((X,Y,Z,r0*(.5+.5*min(1,j/2))))
            X0,Y0,Z0,_=p[-1];n=9
            for j in range(1,n+1):
                q=j/n;Z=Z0+(ln-Z0)*q;w=am*(1.2*q+.3);a=ph+q*9;yy=Y0+ (.02+(.12 if Y0<0 else 0))*q;p.append((X0*(1-.10*q)+s*.26*math.sin(q*2.6)+w*math.sin(a),yy+w*math.cos(a),Z,r0*(1-.15*q) if j<n-1 else r0*(.55 if j<n else .05)))
            L.append(p)
    else:
        for i in range(520):
            while 1:
                th=math.acos(rg.uniform(-.45,1));az=rg.uniform(-math.pi,math.pi);n=dirv(th,az)
                if cap(n) and (n[2]>.1 or rg.random()<.5):break
            X,Y,Z=P(n,1.03,False);nn=Vector(n);top=sst(.15,.65,n[2])
            fw=Vector((.75,-.25-.35*(n[1]<0),.25)) if n[2]>.25 else Vector((n[0]*.2,.45,-.55));fw=(fw-nn*fw.dot(nn));fw.normalize();sd=nn.cross(fw)
            ln=(.34+.24*top)*rg.uniform(.75,1.2);lift=(.12+.30*top)*rg.uniform(.6,1.25);cu=rg.uniform(-1,1)*.16;r0=rg.uniform(.05,.085)*(.7+.3*top);p=[]
            for j in range(8):
                q=j/7;c=Vector((X,Y,Z))+fw*ln*q*(1-.15*q)+nn*lift*math.sin(q*2.5)*(.9)+sd*cu*math.sin(q*3.4)+nn*.02;p.append((*c,r0*(1-.1*q) if j<5 else r0*(.8 if j==5 else .45 if j==6 else .03)))
            L.append(p)
    LL=[]
    for p in L:
        LL.append([(x_,y_,z_,r_*.55) for x_,y_,z_,r_ in p]);rr=max(q[3] for q in p)
        for _ in range(16 if M else 15):
            a=rg.uniform(0,6.28);d=rr*rg.uniform(.45,1.15);w=rg.uniform(.75,1.3);n_=len(p);tp=rg.uniform(.9,1.06);o=[]
            for j,(x_,y_,z_,_r) in enumerate(p):
                q=j/(n_-1);e=d*(1-.72*q**1.6)+.012*rg.uniform(-1,1);b_=a+q*1.6*w
                o.append((x_*(1+.01*w)+e*math.cos(b_),y_+e*math.sin(b_),z_+e*.6*math.sin(b_+1.2),(.0135 if M else .0125)*(1-.85*q**3)))
            LL.append(o)
    tube(k+'hair',LL,hm,HC,1,1)
    # body
    def torso(n,g,m,cut=None):
        pr=[(-.98,.26,.24),(-1.12,.33,.29),(-1.22,.52,.35),(-1.36,.68,.42),(-1.6,.76,.47),(-2.0,.74,.47),(-2.9,.72,.46)]
        if M:pr=[(z,w*.86,d*.92) for z,w,d in pr]
        vv=[];ff=[];nu=72
        for z,w,d in pr:
            for i in range(nu):a=2*math.pi*(i+.5)/nu;vv.append((w*g*math.sin(a),.06-d*g*math.cos(a),z+(.0 if g==1 else -.02)))
        for j in range(len(pr)-1):
            for i in range(nu):
                if cut and min(i,nu-1-i)<cut-(1 if j>3 else 0)+(1 if j<2 else 0):continue
                ff.append((j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu))
        return mesh(n,vv,ff,m,root,2)
    navy=mat('navy',(.016,.02,.105),.85,0,.2);green=mat('green',(.045,.115,.05),.75,0,.25);gold=mat('gold',(.85,.50,.05),.4);ball('neck',(0,.06,-1.0),(.25,.24,.34),plain,root)
    T=torso('torso',1,navy);dep=.47*(.92 if M else 1)
    fy=lambda X,g=1:.06-dep*g*math.sqrt(max(.01,1-(X/(.76*(.86 if M else 1)*g))**2))
    if not M:
        J=torso('jacket',1.09,green,7);so=J.modifiers.new('k','SOLIDIFY');so.thickness=.05
        for s in (-1,1):
            tube('collar',[[(s*.20,-.36,-1.52,.05),(s*.27,-.36,-1.34,.13),(s*.33,-.20,-1.16,.12),(s*.27,.10,-1.02,.11),(0,.32,-1.0,.10)]],green,root,1,4)
            tube('zip',[[(s*.42*(1-.0*i),fy(s*.40,1.09)-.03,-1.55-.35*i,.014) for i in range(5)]],mat('zip',(.45,.38,.2),.3),root,1,2)
    slv=navy if M else green
    for s in (-1,1):
        w=.60 if M else .68;ar=[(s*w*.70,.06,-1.33,.15),(s*(w+.02),.04,-1.50,.20),(s*(w+.13),-.02,-1.9,.185),(s*(w+.14),-.10,-2.3,.17),(s*(w+.0),-.35,-2.65,.16)];tube('arm',[ar],slv,root,1,6)
        if M:tube('stripe',[[(x+s*r*.93,y-.06,z+.03,.022) for x,y,z,r in ar]],gold,root,1,3)
    zz=-1.95;cx=0
    cir=[(cx+.15*math.sin(a),zz+.02+.15*math.cos(a)) for a in [math.radians(-150+300*i/24) for i in range(25)]]
    lg=[cir,[(cx-.07,zz-.17),(cx+.07,zz-.17)],[(cx-.05,zz-.22),(cx+.05,zz-.22)],[(cx-.07,zz+.04),(cx-.05,zz+.10),(cx-.025,zz+.0),(cx,zz+.09),(cx+.025,zz+.0),(cx+.05,zz+.10),(cx+.07,zz+.04)],[(cx-.03,zz-.12),(cx-.03,zz-.02)],[(cx+.03,zz-.12),(cx+.03,zz-.02)]]
    tube('logo',[[(x_,fy(x_)-.012,z_,.011) for x_,z_ in l] for l in lg],gold,root,1,2)
    if M:
        pk=mat('scarf',(.78,.20,.30),.9,.1,.2)
        for j,(z,R,r) in enumerate(((-1.03,.33,.085),(-1.13,.39,.095),(-1.24,.44,.10))):torus('scarf',(0,.03,z),R,r,pk,root,(.10*(j-1)+.12,.07*(1-j),0),(1,.88,1.1))
        for dx in (-.07,.0,.07):tube('tail',[[(.20+dx,-.34,-1.22,.06),(.23+dx,-.47,-1.45,.062),(.24+dx*1.1,-.51,-1.9,.066),(.26+dx*1.2,-.50,-2.7,.07)]],pk,root,1,4)
        for s in (-1,1):torus('ring',(s*.90,-.05,-.37),.095,.022,mat('au',(.9,.55,.12),.18,0,1),HC,(math.pi/2,0,s*.5));bpy.data.materials['au'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    else:
        fm=mat('frame',(.012,.011,.012),.25,0,.6);yy=sy(EX,EZ)-.17
        for s in (-1,1):
            torus('glass',(s*.335,yy+.02,EZ-.01),.265,.021,fm,HC,(math.pi/2,0,s*.13),(1,.95,1));tube('temple',[[(s*.60,yy+.05,EZ+.03,1),(s*.80,yy+.30,EZ+.04,1),(s*.93,-.05,EZ+.03,1),(s*.95,.1,EZ,1)]],fm,HC,.02,3)
        tube('bridge',[[(-.085,yy,EZ+.03,1),(-.03,yy-.03,EZ+.065,1),(.03,yy-.03,EZ+.065,1),(.085,yy,EZ+.03,1)]],fm,HC,.019,3)
    return dict(k=k,H=H,root=root,head=hd,mouth=MO,eyes=EY,lids=LD,brows=BR,turn=turn,rest=math.radians(-29 if M else -25))
C={'A':character('A',-1.22,.30),'M':character('M',1.22,-.30)}
# ---- animation from scene.json
SC=json.load(open(HERE+'/scene.json'));END=SC['end'];NF=int(END*FPS)
def key(o,a,f,**k):o.keyframe_insert(a,frame=f,**k)
for k,c in C.items():
    cu=[];  # merged mouth cues on the global clock
    for l in SC['lines']:
        if l['who']==k:cu+=[(l['t']+q['start'],q['value']) for q in l['cues']]+[(l['t']+l['cues'][-1]['end'],'X')]
    cu=[(0,'X')]+cu;cu.sort()
    def vis(t):return [v for s,v in cu if s<=t+1e-6][-1]
    W={v:0. for v in VS}
    talk=lambda t:any(l['who']==k and l['t']-.1<=t<l['t']+l['dur'] for l in SC['lines'])
    rg=random.Random(5 if k=='A' else 9);bl=[];t=rg.uniform(.6,1.4)
    while t<END:bl.append(t);t+=rg.uniform(1.8,3.4)
    em=[l['t']+x for l in SC['lines'] if l['who']==k for x in l.get('hits',[])]
    tr=ln=0
    for f in range(NF+1):
        t=f/FPS;now=vis(t+.045)            # mouth leads the sound a little
        for v in W:W[v]+=((1. if v==now else 0.)-W[v])*.62
        for o in c['mouth']:
            for v in VS:
                if v!='X':b=o.data.shape_keys.key_blocks[v];b.value=W[v];key(b,'value',f)
        j=c['head'].data.shape_keys.key_blocks['jaw'];j.value=min(1,sum(W[v]*VS[v][1] for v in W)/.24);key(j,'value',f)
        tk=talk(t);e=sum(G(t-h-.08,.13) for h in em);s=1 if k=='A' else -1
        other=any(l['who']!=k and l['t']-.1<=t<l['t']+l['dur'] for l in SC['lines'])
        want=(.25 if tk else 1. if other else .6);tr+=(want-tr)*.13;ln+=((1. if tk else 0.)-ln)*.15
        c['H'].rotation_euler=(.10*e-.02+.018*math.sin(t*2.1+s)+.025*ln*math.sin(t*5.3),s*(.035*math.sin(t*1.3+1)+.06*ln*math.sin(t*1.9+s)),s*(.05+.30*tr)+.03*math.sin(t*1.1));key(c['H'],'rotation_euler',f)
        c['root'].location.z=.012*math.sin(t*2.4+s);c['root'].rotation_euler.y=.012*math.sin(t*1.2+s);key(c['root'],'location',f);key(c['root'],'rotation_euler',f)
        bk=max([0]+[max(0,1-abs(t-b-.06)/.085) for b in bl])
        for o in c['eyes']:o.rotation_euler=(.04,0,s*(.02+.26*tr));key(o,'rotation_euler',f)
        for o in c['lids']:o.rotation_euler.x=c['rest']-.10*e+(math.radians(44)-c['rest'])*min(1,bk*1.2);key(o,'rotation_euler',f)
        for o in c['brows']:o.location.z=.06*e+.02*ln;key(o,'location',f)
# ---- set, light, camera
bg=mat('bg',(.008,.022,.13),1,0,0);mesh('bg',[(-20,3,-12),(20,3,-12),(20,3,12),(-20,3,12)],[(0,1,2,3)],bg)
for x,z,r,c in ((-3.1,-1.9,1.3,(.01,.07,.16)),(3.2,.4,1.15,(.015,.09,.17)),(.1,-2.6,1.0,(.008,.045,.17))):o=ball('disc',(x,2.7,z),(r,.02,r),mat('disc',c,1,0,0),None,64,32)
def light(l,e,s,c=(1,1,1),tgt=(0,0,-.5)):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=s;d.color=c;o=obj('l',d);o.location=l;o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler()
light((-3.2,-5.5,3.6),520,2.6,(1,.93,.84));light((4.5,-5,1.2),170,3.5,(.85,.92,1));light((-3.6,2.2,3.4),330,1.5,(.55,.75,1));light((3.6,2.2,3.4),330,1.5,(.6,.78,1));light((0,-3,7),120,3)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.14,.28,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cd=bpy.data.cameras.new('c');cd.lens=70;cam=obj('c',cd);S.camera=cam;cam.rotation_euler=(math.pi/2-.02,0,0)
cam.location=(0,-10.6,-.28);key(cam,'location',0);cam.location=(0,-10.1,-.28);key(cam,'location',NF)
R=S.render;R.fps=FPS;R.resolution_x=1080;R.resolution_y=860;R.engine='CYCLES';S.cycles.device='CPU';S.cycles.max_bounces=5;R.use_persistent_data=True;R.image_settings.file_format='JPEG';R.image_settings.quality=94
S.cycles.samples=int(os.environ.get('SPP','32'));S.cycles.use_adaptive_sampling=True
try:S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE'
except Exception as e:print('no denoiser',e);S.cycles.use_denoising=False
S.view_settings.view_transform='AgX';S.view_settings.exposure=.5
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
if os.environ.get('SCALE'):R.resolution_percentage=int(os.environ['SCALE'])
out=A_[-1];os.makedirs(out,exist_ok=True)
fr=[int(x) for x in A_[1].split(',')] if A_[0]=='still' else range(int(A_[1]),int(A_[2]))
for f in fr:
    if f>=NF:continue
    S.frame_set(f);R.filepath=os.path.abspath(f'{out}/f{f:04d}.jpg');bpy.ops.render.render(write_still=True)
