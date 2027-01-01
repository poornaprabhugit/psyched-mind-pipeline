# speed test: two stand-in cartoon heads with skin shading + ~24k hair strands, 1080x860, CPU only
import bpy,time,math,random,json,os
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;random.seed(1)
def mat(n,c,sss=0,r=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Scale'].default_value=.1
    return m
skin=mat('skin',(.75,.42,.28),.3);hair=mat('hair',(.02,.012,.01),0,.35);white=mat('w',(.9,.9,.9),0,.1);dark=mat('d',(.05,.02,.01),0,.1);cloth=mat('c',(.05,.16,.07),0,.9);bg=mat('b',(.01,.03,.16),0,1)
def ball(l,s,m,lv=5):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=l);o=bpy.context.object;o.scale=s;o.data.materials.append(m);bpy.ops.object.shade_smooth()
    d=o.modifiers.new('s','SUBSURF');d.render_levels=2;return o
for x in (-1.25,1.25):
    ball((x,0,0),(.85,.78,.95),skin);ball((x,-.05,-1.5),(.8,.5,.8),cloth)
    for e in (-.3,.3):ball((x+e,-.66,.1),(.2,.14,.23),white);ball((x+e,-.79,.1),(.1,.05,.12),dark)
    ball((x,-.8,-.18),(.1,.1,.08),skin);ball((x,-.68,-.45),(.25,.1,.08),dark)
    cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.006;cu.bevel_resolution=0;cu.materials.append(hair)
    for _ in range(12000):
        a=random.uniform(0,2*math.pi);p=random.uniform(0,1.45)
        if math.sin(a)<-.2 and p>.75:p*=.5
        s=cu.splines.new('POLY');s.points.add(5)
        for k in range(6):
            q=p+k*.07;r=1.0+.05*k*random.uniform(.6,1.2);s.points[k].co=(x+.87*r*math.sin(q)*math.cos(a),.8*r*math.sin(q)*math.sin(a),.97*r*math.cos(q),1)
    S.collection.objects.link(bpy.data.objects.new('h',cu))
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,4,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(bg)
for l,e,s in (((-3,-5,4),500,3),((4,-4,1),200,4),((0,3,4),400,2)):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=s;o=bpy.data.objects.new('l',d);o.location=l;o.rotation_euler=(__import__('mathutils').Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.lens=60;o=bpy.data.objects.new('c',c);o.location=(0,-9.5,-.35);o.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(o);S.camera=o
S.render.resolution_x=1080;S.render.resolution_y=860;S.render.engine='CYCLES';S.cycles.device='CPU';S.render.use_persistent_data=True;S.render.image_settings.file_format='JPEG'
S.cycles.use_denoising=True;S.cycles.max_bounces=4
out=dict(version=bpy.app.version_string,cores=os.cpu_count());os.makedirs('out',exist_ok=True)
S.render.filepath=os.path.abspath('out/warm.jpg');S.cycles.samples=1;bpy.ops.render.render(write_still=True)
for n in (16,48):
    S.cycles.samples=n;t=time.time()
    for k in range(3):
        o.location.x=.01*k;S.render.filepath=os.path.abspath(f'out/s{n}.jpg');bpy.ops.render.render(write_still=True)
    out[f'sec_per_frame_{n}']=round((time.time()-t)/3,1)
json.dump(out,open('out/speed.json','w'));print(out)
