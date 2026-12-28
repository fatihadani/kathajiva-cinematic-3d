"""Original reusable Blender 4.x animation benchmark.
A mechanic tightens an unbranded bicycle axle. No reference footage/models used.
Fixed-length joint chains, constrained hand/tool contact, expressive face, PBR sets.
Run: blender -b -t 8 --python cinematic-shot-v2.py -- --output proof.png --frame 45 --width 720
     blender -b -t 8 --python cinematic-shot-v2.py -- --animation --output frames/ --width 540 --engine eevee
The script renders a neutral ORIGINAL benchmark, not a complete episode.
"""
import argparse, math, random, sys, json
from pathlib import Path
import bpy
from mathutils import Vector, Quaternion
from math import sin,cos,pi
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
ap=argparse.ArgumentParser()
ap.add_argument('--output',default='cinematic-v2.png')
ap.add_argument('--blend',default='')
ap.add_argument('--animation',action='store_true')
ap.add_argument('--width',type=int,default=540)
ap.add_argument('--fps',type=int,default=30)
ap.add_argument('--seconds',type=float,default=4)
ap.add_argument('--frame',type=int,default=35)
ap.add_argument('--samples',type=int,default=28)
ap.add_argument('--denoise',action='store_true',help='Requires a Blender build with OpenImageDenoise')
ap.add_argument('--engine',choices=['eevee','cycles'],default='cycles')
ap.add_argument('--start',type=int,default=1)
ap.add_argument('--end',type=int,default=0)
args=ap.parse_args(argv)
out=Path(args.output).resolve();out.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE_NEXT' if args.engine=='eevee' else 'CYCLES'
if args.engine=='cycles':
 scene.cycles.device='CPU';scene.cycles.samples=args.samples;scene.cycles.use_adaptive_sampling=True
 scene.cycles.adaptive_threshold=.12
 try: scene.cycles.use_denoising=args.denoise
 except Exception: pass
 scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=3
else:
 if hasattr(scene.eevee,'taa_render_samples'):scene.eevee.taa_render_samples=max(8,args.samples)
scene.render.resolution_x=args.width;scene.render.resolution_y=round(args.width*16/9)
scene.render.resolution_percentage=100;scene.render.fps=args.fps
F=round(args.seconds*args.fps);scene.frame_start=args.start;scene.frame_end=args.end or F
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
scene.render.image_settings.color_depth='8'
scene.world=bpy.data.worlds.new('Cool daylight ambient');scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.13,.20,.28,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.24
random.seed(27)

def rgba(s):
 s=s.lstrip('#');v=[int(s[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,hex,rough=.5,metal=0,grain=0,bump=.0,coat=0,em=None):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;links=m.node_tree.links
 b=n.get('Principled BSDF');c=rgba(hex);b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat
 if em:b.inputs['Emission Color'].default_value=rgba(em[0]);b.inputs['Emission Strength'].default_value=em[1]
 if grain or bump:
  t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=grain or 36;t.inputs['Detail'].default_value=3;t.inputs['Roughness'].default_value=.68
  coord=n.new('ShaderNodeTexCoord');links.new(coord.outputs['Generated'],t.inputs['Vector'])
  if grain:
   ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[0].color=tuple(x*.73 for x in c[:3])+(1,);ramp.color_ramp.elements[1].position=.84;ramp.color_ramp.elements[1].color=tuple(min(1,x*1.23+.009) for x in c[:3])+(1,)
   links.new(t.outputs['Fac'],ramp.inputs[0]);links.new(ramp.outputs['Color'],b.inputs['Base Color'])
  if bump:
   bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=bump;links.new(t.outputs['Fac'],bp.inputs['Height']);links.new(bp.outputs['Normal'],b.inputs['Normal'])
 return m
skin=mat('Warm clay skin','#d69d72',.49);skin.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.07
skin2=mat('Lips and inner ears','#b87358',.56);blush=mat('Cheeks warm','#d89570',.61)
hair=mat('Sculpted espresso hair','#211a1a',.56);hair2=mat('Subtle hair groove','#382726',.64)
browmat=mat('Brow and eyelid','#322320',.62)
sclera=mat('Soft porcelain sclera','#f8f2de',.25,coat=.13)
iris=mat('Hazel iris','#795238',.25,coat=.17);pupil=mat('Pupil and mouth','#241a1b',.35)
catch=mat('Small eye sparkle','#fffdf4',.17,em=('#fffbee',.35))
shirt=mat('Heavy petrol blue cotton','#27797e',.76,grain=125,bump=.011)
shirtDark=mat('Cotton folds','#1a5964',.78,grain=120,bump=.007)
stitch=mat('Clothing stitching','#92b6ab',.85)
yellow=mat('Ochre pocket piping','#ddb46b',.65,grain=75)
pants=mat('Indigo work trousers','#354454',.83,grain=115,bump=.008)
shoe=mat('Weathered boot leather','#51382d',.62,grain=74,bump=.015);sole=mat('Boot rubber sole','#252b2d',.87,grain=80)
rubber=mat('Tire rubber','#262a2b',.77,grain=85,bump=.012)
metal=mat('Polished machine steel','#a4b5bb',.28,.85,grain=85,bump=.004)
darkmetal=mat('Painted steel','#31454c',.40,.53,grain=50,bump=.008)
paint=mat('Burnished copper enamel','#d76a27',.22,.38,coat=.50)
boltmat=mat('Dark forged steel','#626e75',.36,.82)
wood=mat('Warm bench timber','#a27b51',.66,grain=7,bump=.045);wood2=mat('Aged timber edge','#71553f',.80,grain=9,bump=.033)
wall=mat('Plaster wall','#b4a995',.92,grain=8,bump=.070);floor=mat('Concrete floor','#74756c',.90,grain=11,bump=.06)
wallblue=mat('Teal painted workshop wall','#365a62',.81,grain=15,bump=.022)
glass=mat('Sky reflected glass','#91b5bf',.25,.18)
glass.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4
cream=mat('Labels and paper','#e8d3a7',.82);red=mat('Red oil can','#9b4338',.40,.25,coat=.2)
practical=mat('Warm light panel','#ffecd1',.32,em=('#fff1ce',5))
black=mat('Dark crevice','#171c20',.88)
silver=mat('Brass badge','#d3a96d',.36,.67)

def assign(o,m):
 if m:o.data.materials.append(m)
 return o
def smooth(o):
 for p in o.data.polygons:p.use_smooth=True
 return o
def uv(name,loc,size,m,seg=40,rings=24):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,location=loc);o=bpy.context.object;o.name=name;o.scale=size
 return smooth(assign(o,m))
def cube(name,loc,size,m,bevel=.035):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=size
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);assign(o,m)
 if bevel:
  b=o.modifiers.new('Manufactured edge bevel','BEVEL');b.width=min(bevel,min(size)/3);b.segments=3
  o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
 return o
def cyl(name,loc,r,depth,m,axis=(0,0,1),verts=40,bevel=.013):
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=name;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');assign(o,m)
 if verts>10:smooth(o)
 if bevel:
  b=o.modifiers.new('Rounded machined edges','BEVEL');b.width=min(bevel,r*.35,depth*.35);b.segments=3;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def segment(name,a,b,r,m,verts=32):
 a,b=Vector(a),Vector(b);return cyl(name,(a+b)/2,r,(b-a).length,m,b-a,verts,bevel=r*.22)
def ring(name,loc,rad,minor,m,axis=(0,1,0),major=64,small=14):
 bpy.ops.mesh.primitive_torus_add(major_segments=major,minor_segments=small,location=loc,major_radius=rad,minor_radius=minor)
 o=bpy.context.object;o.name=name;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');return smooth(assign(o,m))
def line(name,coords,r,m,bezier=False,radii=None,parent=None):
 d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=12;d.bevel_depth=r;d.bevel_resolution=4
 if bezier:
  sp=d.splines.new('BEZIER');sp.bezier_points.add(len(coords)-1)
  for i,(p,co) in enumerate(zip(sp.bezier_points,coords)):
   p.co=co;p.handle_left_type='AUTO';p.handle_right_type='AUTO'
   if radii:p.radius=radii[i]
 else:
  sp=d.splines.new('POLY');sp.points.add(len(coords)-1)
  for p,co in zip(sp.points,coords):p.co=(*co,1)
 o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);d.materials.append(m)
 if parent:o.parent=parent
 return o
def empty(name,loc=(0,0,0),parent=None):
 o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.location=loc
 if parent:o.parent=parent
 return o
def parent_local(o,p):
 # Objects were authored in local coordinates, preserve local transforms.
 o.parent=p;return o
def mesh(name,vs,faces,m):
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],faces);me.update()
 o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);assign(o,m);return smooth(o)
def lathe_shape(name,levels,m,center=(0,0,0),N=64,sub=2):
 # z, horizontal radius, depth radius, forward/back center shift (not primitive balls).
 vs=[];faces=[]
 for z,rx,ry,y in levels:
  for j in range(N):
   a=2*pi*j/N;vs.append((center[0]+rx*cos(a),center[1]+y+ry*sin(a),center[2]+z))
 for i in range(len(levels)-1):
  for j in range(N):
   a=i*N+j;b=i*N+(j+1)%N;faces.append((a,b,b+N,a+N))
 faces.append(tuple(range(N-1,-1,-1)));faces.append(tuple((len(levels)-1)*N+j for j in range(N)))
 o=mesh(name,vs,faces,m)
 if sub:o.modifiers.new('Sculpted continuity','SUBSURF').levels=sub
 return o
def point_mesh(name,rad,material):
 o=cyl(name,(0,0,0),rad,1,material,verts=32,bevel=0)
 return o
def set_segment(o,a,b):
 a,b=Vector(a),Vector(b);delta=b-a;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=delta.to_track_quat('Z','Y');o.scale=(1,1,delta.length)
def key(o,f,props=('location','rotation_euler','scale')):
 for p in props:o.keyframe_insert(data_path=p,frame=f)
def area(name,loc,color,power,size,target,shape='DISK'):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.color=color;o.data.shape=shape;o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o

# --- SET, original workshop with three layers of depth -----------------------
cube('Floor slab',(0,0,-.13),(12,12,.26),floor,.02)
for k in range(-5,6):
 cube('Concrete expansion seam',(k*.91,0,.004),(.012,8,.006),black,0)
 for j in (-3.1,0,3.1):
  if k==-5:cube('Transverse expansion seam',(0,j,.004),(10,.012,.006),black,0)
cube('Back plaster wall',(0,2.6,2.0),(10,.21,4.05),wall,.008)
cube('Lower painted teal wall',(0,2.475,.67),(10,.035,1.34),wallblue,.01)
cube('Wall dado rail',(0,2.42,1.35),(10,.105,.06),darkmetal,.014)
cube('Left side wall',(-4.4,0,2.0),(.20,6,4.0),wall,.02)
# window dark frame, glass and sill visible, plausible dimensions and light
cube('Workshop industrial window',(-1.48,2.43,2.52),(2.1,.13,1.67),darkmetal,.035)
cube('Blue window panes',(-1.48,2.34,2.52),(1.90,.065,1.48),glass,.008)
for x in (-2.12,-1.48,-.84):cube('Window mullions',(x,2.278,2.52),(.065,.09,1.48),darkmetal,.012)
cube('Horizontal mullion',(-1.48,2.278,2.52),(1.9,.09,.070),darkmetal,.012)
cube('Window sill',(-1.48,2.24,1.72),(2.17,.30,.13),wood,.04)
# rear workbench and drawer controls
cube('Rear bench top',(1.12,1.64,.91),(2.6,.85,.14),wood,.035)
cube('Rear cabinet',(1.12,1.72,.48),(2.34,.66,.79),wallblue,.04)
for i in range(3):
 for j in range(2):
  x=.37+i*.75;z=.35+j*.36
  cube('Drawer front',(x,1.36,z),(.69,.066,.29),darkmetal,.024)
  segment('Drawer pull',(x-.13,1.30,z),(x+.13,1.30,z),.023,metal)
# Tool pegboard, shelves, storage, arranged actual workshop props
cube('Perforated tool board',(1.28,2.38,2.05),(2.38,.10,1.02),wood2,.015)
# pegs, fastener heads (linked mesh for efficiency)
peg=cyl('Pegboard holes',(.18,2.318,1.62),.014,.009,black,axis=(0,1,0),verts=12,bevel=0)
for i in range(17):
 for j in range(7):
  if (i,j)==(0,0):continue
  o=peg.copy();o.data=peg.data;o.location=(.18+.128*i,2.318,1.62+.126*j);bpy.context.collection.objects.link(o)
for i in range(5):
 x=.48+i*.40
 segment('Hanging service wrench',(x,2.22,1.70),(x,2.22,2.18),.028,metal)
 ring('Wrench ring head',(x,2.22,2.20),.064,.022,metal)
 cyl('Wall hook',(x,2.28,2.27),.017,.16,boltmat,axis=(0,1,0))
cube('Box shelf',(1.24,2.10,2.85),(2.66,.52,.12),wood,.025)
for i in range(4):
 x=.30+i*.58;h=(.26,.34,.21,.39)[i]
 cube('Storage cases',(x,2.11,2.92+h/2),(.48,.40,h),[wood2,wallblue,red,wood][i],.044)
 cube('Case labels',(x,1.90,3.0),(.19,.018,.09),cream,.006)
# Oil can and screws on bench
cyl('Oil can',(1.89,1.43,1.14),.14,.31,red);cyl('Oil spout cap',(1.89,1.43,1.34),.065,.11,metal)
line('Curved can spout',[(1.9,1.43,1.39),(2.0,1.39,1.48),(2.16,1.39,1.45)],.024,metal,True)
for i in range(6):
 x=.54+.084*i;cyl('Bench sockets',(x,1.40,1.02),.041,.09,metal,verts=12)
for z in (3.38,3.61):
 segment('Ceiling pipe',(-4.0,2.29,z),(4.0,2.29,z),.045,darkmetal)
for x in (-2.9,0,2.9):cube('Ceiling joist',(x,0,3.76),(.15,5.3,.20),darkmetal,.02)
cube('Industrial overhead fixture',(0,1.05,3.58),(1.9,.23,.09),darkmetal,.025)
cube('Light diffuser',(0,1.05,3.515),(1.76,.18,.036),practical,.016)
# Hanging spare tire and coiled power lead extend workshop beyond the scene's hero prop.
ring('Spare tire stored against wall',(-2.80,2.30,1.33),.42,.053,rubber)
ring('Spare rim',(-2.80,2.277,1.33),.35,.025,metal)
for i in range(3):
 ring('Coiled air hose',(-.12,2.28,2.03),.16+i*.022,.012,rubber)
cube('Safety cabinet',(2.95,2.08,1.20),(.81,.56,1.83),wallblue,.044)
cube('Cabinet panel',(2.95,1.775,1.20),(.70,.035,1.68),darkmetal,.028)
segment('Cabinet pull',(2.70,1.72,1.05),(2.70,1.72,1.28),.026,metal)
# foreground work rack, partially visible
cube('Foreground low equipment tray',(-1.72,-.12,.48),(.44,.67,.09),darkmetal,.03)
for x in (-1.89,-1.55):
 for y in (-.35,.11):segment('Tray leg',(x,y,.02),(x,y,.45),.042,darkmetal)

# --- Bicycle assembly: detailed geometry, no brand --------------------------
# x-right, y-front (towards camera is negative), z-up.
hub=Vector((.61,-.31,.94));rad=.50
ring('Bicycle rubber tire',hub,rad-.049,.072,rubber,major=96,small=18)
ring('Alloy outer rim',hub,rad-.105,.041,metal,major=96,small=14)
ring('Machined rim accent',hub+Vector((0,-.039,0)),rad-.105,.009,boltmat)
# fine tire tread pattern: repeated raised narrow bars
for i in range(54):
 a=2*pi*i/54;loc=hub+Vector(((rad-.049)*cos(a),-.068,(rad-.049)*sin(a)))
 o=cube('Rubber tread notch',loc,(.064,.022,.020),sole,.006);o.rotation_euler[1]=-a
for i in range(24):
 a=2*pi*i/24
 rimpt=hub+Vector(((rad-.112)*cos(a),0,(rad-.112)*sin(a)))
 root=hub+Vector((.072*cos(a+.25),.045 if i%2 else -.045,.072*sin(a+.25)))
 segment('Cross-laced stainless spoke',root,rimpt,.0075,metal,verts=12)
cyl('Hub body',hub,.096,.21,boltmat,axis=(0,1,0));cyl('Hub flange',hub+Vector((0,-.10,0)),.105,.038,metal,axis=(0,1,0))
cyl('Disc brake rotor',hub+Vector((0,.085,0)),.19,.022,metal,axis=(0,1,0),verts=48)
for i in range(8):
 a=2*pi*i/8;cyl('Rotor mounting bolts',hub+Vector((.145*cos(a),.069,.145*sin(a))),.014,.019,darkmetal,axis=(0,1,0),verts=10)
# fork forks from axle to steering head, painted metal and cables
for y in (-.18,.18):
 segment('Painted front fork blade',hub+Vector((0,y,.03)),hub+Vector((-.19,y*.56,.75)),.043,paint)
 cyl('Fork dropout',hub+Vector((0,y,0)),.081,.071,darkmetal,axis=(0,1,0))
steer=hub+Vector((-.19,0,.74))
segment('Bicycle head tube',steer+Vector((0,0,-.09)),steer+Vector((-.07,0,.20)),.075,paint)
segment('Top tube',steer+Vector((-.04,0,.05)),steer+Vector((.80,.02,.15)),.052,paint)
segment('Down tube',steer+Vector((0,0,-.07)),steer+Vector((.73,.02,-.54)),.065,paint)
segment('Handlebar stem',steer+Vector((-.07,0,.18)),steer+Vector((-.10,0,.31)),.036,metal)
segment('Flat handlebar',steer+Vector((-.10,-.31,.31)),steer+Vector((-.10,.31,.31)),.029,metal)
for y in (-.29,.29):cyl('Rubber handlebar grip',steer+Vector((-.10,y,.31)),.048,.19,rubber,axis=(0,1,0))
line('Brake control cable',[steer+Vector((-.12,-.24,.29)),steer+Vector((-.24,-.31,.02)),hub+Vector((-.09,-.18,.30)),hub+Vector((-.08,-.13,.14))],.012,darkmetal,True)
# stable support stand clearly grounded, holds bicycle lifted for repair
cube('Repair stand heavy base',(1.27,.10,.06),(.80,.65,.12),darkmetal,.025)
segment('Repair stand mast',(1.27,.10,.10),(1.27,.10,1.60),.063,darkmetal)
segment('Repair stand horizontal clamp',(1.27,.10,1.60),(1.07,-.31,1.60),.063,metal)
cube('Clamp block',(1.07,-.31,1.60),(.19,.18,.17),darkmetal,.03)
# exposed axle nut, visible working face aligned with wrench
nut=hub+Vector((0,-.195,0));cyl('Axle hex nut',nut,.064,.054,metal,axis=(0,1,0),verts=6,bevel=.007)
cyl('Axle end bolt',nut+Vector((0,-.038,0)),.031,.031,boltmat,axis=(0,1,0),verts=16)

# Wrench defined in its own local space; working ring concentric with hex nut.
wrench=empty('Wrench constrained pivot',nut+Vector((0,-.042,0)))
parent_local(ring('Box wrench machined ring',(0,0,0),.071,.021,metal,axis=(0,1,0)),wrench)
parent_local(cube('Wrench offset handle',(.20,0,0),(.30,.044,.061),metal,.018),wrench)
parent_local(cube('Wrench grip',(.318,-.002,0),(.22,.052,.075),boltmat,.023),wrench)
# small stamped manufacturing details, nonbrand
for k in range(3):parent_local(cube('Tool grip knurl mark',(.255+k*.045,-.032,0),(.013,.008,.058),metal,.003),wrench)

# --- Character: distinct original head shape, clothing and expressive gaze ----
root=empty('Raka mechanic ROOT',(-.43,-.20,0))
torso=empty('Chest acting pivot',(0,0,1.29),root)
def local_uv(name,loc,size,m,p=root,seg=40,rings=24):return parent_local(uv(name,loc,size,m,seg,rings),p)
def local_box(name,loc,size,m,p=root,b=.025):return parent_local(cube(name,loc,size,m,b),p)
# Pelvis, trousers, semi-realistic larger feet and layered boots
parent_local(lathe_shape('Continuous tailored pants waist',[(-.16,.20,.13,0),(-.11,.26,.19,0),(.02,.28,.205,0),(.14,.26,.19,0),(.17,.235,.16,0)],pants,center=(0,0,.91)),root)
for side in (-1,1):
 x=side*.134
 parent_local(lathe_shape('Continuous tapered trouser leg',[(.16,.088,.095,.0),(.22,.096,.101,0),(.36,.107,.112,-.006),(.45,.113,.124,-.018),(.56,.112,.12,-.014),(.69,.126,.130,0),(.84,.137,.14,.0),(.91,.12,.12,.0)],pants,center=(x,0,0),N=48,sub=2),root)
 local_uv('Work boot',(x,-.067,.108),(.129,.223,.108),shoe)
 local_box('Rubber boot sole',(x,-.058,.043),(.254,.42,.080),sole,b=.035)
 for j in range(3):
  line('Boot lace',[(x-.057,-.172+j*.04,.15+j*.015),(x+.057,-.172+j*.04,.15+j*.015)],.008,cream,parent=root)
 local_box('Trouser folded hem',(x,0,.17),(.202,.192,.08),pants,b=.02)
# Sculpted taper of torso in local space around chest origin
levels=[(-.40,.19,.15,.01),(-.35,.25,.18,0),(-.20,.29,.205,0),(.02,.32,.216,.005),(.17,.28,.19,.015),(.28,.18,.13,.018),(.30,.13,.11,.015)]
parent_local(lathe_shape('Tailored jacket torso',levels,shirt),torso)
local_uv('Neck',(0,.005,.345),(.105,.105,.15),skin,torso)
# collar collar tips constructed around chest, stitches and seams
for sign in (-1,1):
 o=local_box('Folded collar flap',(sign*.104,-.105,.251),(.19,.08,.10),shirtDark,torso,.028);o.rotation_euler[1]=sign*.28
 line('Shoulder seam',[(sign*.13,-.10,.235),(sign*.22,-.08,.20),(sign*.293,-.01,.13)],.01,stitch,True,parent=torso)
for z in (-.22,-.10,.02,.14):
 local_uv('Metal zipper bead',(0,-.211,z),(.017,.012,.017),silver,torso,32,12)
line('Jacket zipper tape',[(0,-.17,-.37),(0,-.21,-.18),(0,-.222,.10),(0,-.15,.27)],.013,shirtDark,True,parent=torso)
for sign in (-1,1):
 patch=local_box('Stitched utility chest pocket',(sign*.157,-.186,.033),(.17,.047,.145),shirtDark,torso,.019)
 local_box('Pocket flap',(sign*.157,-.212,.102),(.176,.035,.043),shirt,torso,.012)
 line('Pocket stitches',[(sign*.157-.06,-.215,-.02),(sign*.157+.06,-.215,-.02)],.006,stitch,parent=torso)
 local_box('Shoulder accent patch',(sign*.225,-.17,.187),(.11,.028,.037),yellow,torso,.008)
# Custom continuous head: wider at cheeks, tapering chin, soft adult stylization
headroot=empty('Head gaze pivot',(0,.007,.514),torso)
headlevels=[(-.242,.055,.065,-.015),(-.218,.138,.125,-.018),(-.167,.207,.174,-.015),(-.085,.251,.211,-.006),(.015,.265,.222,.008),(.125,.254,.219,.015),(.223,.203,.186,.018),(.273,.109,.118,.021),(.291,.025,.035,.023)]
parent_local(lathe_shape('Sculpted face and jaw',headlevels,skin,N=80,sub=2),headroot)
for side in (-1,1):
 local_uv('Outer ear',(side*.258,.016,-.020),(.077,.064,.099),skin,headroot)
 local_uv('Inner ear concha',(side*.29,-.026,-.020),(.031,.018,.054),skin2,headroot)
 pass # cheek volume is already integrated in the continuous head mesh
# a single scalp cap with non-uniform hairline, not separate bubble-ball hair
N=96;K=24;vs=[];fs=[]
for k in range(K+1):
 for j in range(N):
  a=2*pi*j/N;front=sin(a)<0
  # forehead fringe higher on one side the rest down to nape
  maxth=1.12 + (.26+.17*sin(2.5*a)) if front else 1.88
  th=.025+(maxth-.025)*k/K
  vs.append((.279*sin(th)*cos(a),.02+.236*sin(th)*sin(a),.034+.30*cos(th)))
for k in range(K):
 for j in range(N):
  a=k*N+j;b=k*N+(j+1)%N;fs.append((a,b,b+N,a+N))
fs.append(tuple(range(N-1,-1,-1)))
cap=mesh('Continuous stylized scalp',vs,fs,hair);cap.modifiers.new('Soft sculpted scalp','SUBSURF').levels=1;parent_local(cap,headroot)
# Smooth sweeping sculpted clumps, curve thickness tapering rather than spheres.
# Broad continuous swept fringe. Smooth tapered sculpting and matte shading,
# each overlapping mass sits directly against the main cap, avoiding tube hair.
for j in range(4):
 o=local_uv('Sculpted broad swept fringe',(-.15+.079*j,-.125,.228+.024*sin(j*.8)),(.120,.104,.077),hair,headroot)
 o.rotation_euler=(.10,.31-.08*j,-.12-.12*j)
# a modest peak and side sweep
o=local_uv('Swept crown mass',(-.076,-.024,.279),(.208,.145,.071),hair,headroot)
o.rotation_euler[1]=-.16
for side in (-1,1):
 pts=[(side*.19,.062,.21),(side*.244,.032,.117),(side*.253,.006,.033)]
 line('Temple taper',pts,.048,hair,True,[.7,1,.20],headroot)
# eyes are separate local pivots for gaze and blink. Visible upper eyelid + pupils
eyes=[];brows=[]
for side in (-1,1):
 pivot=empty('Eye blink gaze',(side*.108,-.181,.033),headroot)
 local_uv('Warm sclera',(0,0,0),(.072,.040,.081),sclera,pivot)
 gaze=empty('Iris gaze pivot',(0,-.040,0),pivot)
 local_uv('Colored iris',(0,0,0),(.034,.013,.043),iris,gaze)
 local_uv('Dark pupil',(0,-.013,0),(.021,.008,.029),pupil,gaze)
 local_uv('Key catchlight',(-.012,-.022,.017),(.010,.004,.011),catch,gaze,24,12)
 local_uv('Fill catchlight',(.012,-.023,-.012),(.004,.003,.005),catch,gaze,24,12)
 line('Upper lid curve',[(-.071,-.005,.017),(-.056,-.025,.064),(0,-.032,.085),(.056,-.025,.064),(.071,-.005,.017)],.010,browmat,True,parent=pivot)
 # Skin-colored lower eyelid for eye integration
 line('Lower eyelid',[(-.070,-.004,-.015),(0,-.028,-.082),(.070,-.004,-.015)],.011,skin,True,parent=pivot)
 br=empty('Expressive brow pivot',(side*.106,-.200,.137),headroot)
 line('Eyebrow',[(-.076,0,-.010),(-.024,-.013,.017),(.030,-.012,.021),(.069,.003,.005)],.017,browmat,True,[.65,1.0,.95,.6],br)
 brows.append(br);eyes.append((pivot,gaze))
# nose sculpted bridge/tip, not a large ball; restrained details.
local_uv('Nose bridge',(0,-.209,-.019),(.038,.030,.075),skin,headroot)
local_uv('Nose tip',(0,-.244,-.053),(.046,.045,.034),skin,headroot)
for s in (-1,1):local_uv('Nostril shadow',(s*.026,-.249,-.070),(.012,.006,.008),skin2,headroot,24,12)
# mouth neutral concentration and smile become different poses, no image-plane overlays.
mouth=empty('Mouth acting pivot',(0,-.179,-.135),headroot)
local_uv('Mouth inner cavity',(0,-.026,0),(.063,.012,.014),pupil,mouth)
smile=local_uv('Smile upper teeth',(0,-.038,.009),(.045,.008,.010),sclera,mouth)
line('Lower lip contour',[(-.062,-.016,.001),(-.028,-.033,-.017),(0,-.036,-.020),(.028,-.033,-.017),(.062,-.016,.001)],.009,skin2,True,parent=mouth)
# hand/arm with fixed segment lengths and local grip topology.
# Model sleeve, upper and lower limbs in native unit dimensions; never stretch
# solver length; positions are animation controls, meshes use fixed lengths.
arms=[]
for side in (-1,1):
 upper=point_mesh('Upper arm skin',.088,skin);lower=point_mesh('Forearm skin',.076,skin)
 sleeve=point_mesh('Short rolled sleeve',.112,shirt);cuff=point_mesh('Folded sleeve cuff',.119,shirtDark)
 uj=uv('Shoulder volume',(0,0,0),(.112,.112,.115),shirt)
 ej=uv('Elbow volume',(0,0,0),(.085,.086,.088),skin)
 h=empty('Hand control')
 # Grip oriented along local x, palm at tool grip; fingers curl around handle plane.
 local_uv('Palm',(0,-.029,0),(.080,.052,.065),skin,h)
 for j in range(4):
  xx=-.060+.037*j
  line('Curved gripping finger',[(xx,-.060,.041),(xx,-.080,.009),(xx,-.056,-.039),(xx,-.012,-.043)],.019,skin,True,[.9,1,.87,.70],h)
 line('Curved thumb',[(-.074,-.025,.018),(-.069,-.010,.062),(-.032,.025,.036)],.024,skin,True,[1,.9,.68],h)
 for j in range(3):local_uv('Hand knuckle',(-.042+j*.038,-.065,.021),(.017,.013,.015),skin,h,24,14)
 arms.append(dict(side=side,upper=upper,lower=lower,sleeve=sleeve,cuff=cuff,shoulder=uj,elbow=ej,hand=h))

# Cloth held by non-working hand. A tapered sheet mesh hanging naturally.
rag=mesh('Folded cotton shop rag',[(-.06,.012,-.03),(.075,.004,-.045),(.068,.02,-.16),(.024,-.01,-.19),(-.028,.016,-.165),(-.075,-.012,-.13),(.002,.038,-.10)],[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],cream)
rag.modifiers.new('Cotton thickness','SOLIDIFY').thickness=.008
rag.modifiers.new('Soft cloth drape','SUBSURF').levels=2
parent_local(rag,arms[0]['hand'])
# --- Actual acting and contact; original four-second benchmark -----------------
def ease(a,b,t):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def solve_elbow(a,b,l1,l2,pole):
 # two-bone analytic IK, preserve segment lengths even through hand poses
 a,b,pole=Vector(a),Vector(b),Vector(pole);delta=b-a;d=delta.length;direction=delta.normalized()
 if not abs(l1-l2)+1e-5<d<l1+l2-1e-5:
  raise RuntimeError('Unreachable hand target %.4f (%.4f+%.4f)'%(d,l1,l2))
 h=(l1*l1-l2*l2+d*d)/(2*d);r=math.sqrt(max(0,l1*l1-h*h))
 n=pole-a;n=n-direction*n.dot(direction)
 if n.length<1e-5:n=Vector((0,-1,0))
 return a+direction*h+n.normalized()*r
def blink_at(t,center):
 return math.exp(-((t-center)/.085)**2)
def stage(f):
 t=(f-1)/args.fps;u=t/args.seconds
 # A slow firm quarter-turn, pause, then slight return and impressed look.
 turn=ease(.28,1.48,t);release=ease(2.32,3.1,t);angle=2.51+.57*turn-.23*release
 # With local +X tool direction, rotate about Y; theta above horizontal => z positive.
 wrench.rotation_euler[1]=-angle
 # tool ring pivot never moves; grip center transforms exactly with wrench.
 grip=wrench.location+Vector((.333*cos(angle),0,.333*sin(angle)))
 torso.location=(0,-.011*sin(t*2.7),1.29+.012*sin(t*2.0))
 torso.rotation_euler=(.12+.09*turn,.12+.055*turn,.24+.06*turn-.08*release)
 # Head: down to interaction then a human expression change, gaze tracks action.
 look=ease(2.70,3.50,t);headroot.rotation_euler=(-.09-.15*turn+.27*look,.025*sin(t*2.1),.12-.27*look)
 for j,(ep,gp) in enumerate(eyes):
  blink=max(blink_at(t,.17),blink_at(t,2.72),blink_at(t,3.78))
  ep.scale=(1,1,max(.055,1-.95*blink));gp.location=(.024*(1-look),-.040,-.021*(1-look))
  brows[j].rotation_euler[1]=(-.14 if j==0 else .12)*(1-look)+(.05 if j==0 else -.07)*look
  brows[j].location.z=.137+.018*look+.008*sin(t*3+j)
 mouth.scale=(1+.20*look,1,.66+.55*look);smile.scale.z=.008*(.03+.97*look)
 bpy.context.view_layer.update()
 for a in arms:
  side=a['side'];S=torso.matrix_world@Vector((side*.285,-.005,.16))
  if side==1:H=grip.copy();pole=Vector((-.04,-.76,1.18))
  else:H=Vector((-.77,-.18,.98+.035*sin(t*2.5)));pole=Vector((-1.12,-.20,1.12))
  E=solve_elbow(S,H,.385,.386,pole)
  set_segment(a['upper'],S,E);set_segment(a['lower'],E,H)
  # Sleeve only covers upper arm, cuff close to elbow but does not stretch.
  M=S+(E-S)*.67;set_segment(a['sleeve'],S,M);set_segment(a['cuff'],M-(E-S)*.065,M+(E-S)*.055)
  a['shoulder'].location=S;a['elbow'].location=E
  a['hand'].location=H
  a['hand'].rotation_euler=(0,-angle,.06) if side==1 else (.10,.12,.08)
 for a in arms:
  (S,E,H)=(a['shoulder'].location,a['elbow'].location,a['hand'].location)
  assert abs((S-E).length-.385)<.0002 and abs((E-H).length-.386)<.0002
 assert (arms[1]['hand'].location-grip).length<.00001
 return grip
# Main camera composition: intentional framing, motivated key, practical visible.
area('Warm sun through workshop',(-3.7,-3.4,4.65),(1,.78,.57),700,2.3,(-.10,0,1.4))
area('Soft blue bounce',(3.1,-3.3,3.1),(.63,.83,1),105,2.8,(0,0,1.4))
area('Strong warm rim from window',(-1.10,2.1,3.10),(1,.82,.56),650,1.8,(-.4,0,1.65))
area('Overhead softbox',(.65,.90,3.50),(.86,.94,1),200,1.7,(.25,-.3,1.25))
bpy.ops.object.camera_add(location=(.25,-5.25,2.15));cam=bpy.context.object;scene.camera=cam
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24;cam.data.lens=40
cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=4.0
focus=empty('Face and prop focus',(0,-.05,1.50));cam.data.dof.focus_object=focus
for f in range(1,F+1):
 scene.frame_set(f);grip=stage(f);u=(f-1)/max(1,F-1)
 # Camera moves in physical space; action exists even without camera motion.
 t=(f-1)/args.fps
 if t<2.65:
  cam.location=(.85+.15*u,-5.65+.32*u,2.18+.04*u)
  target=Vector((.055,-.02,1.34+.04*u))
 else:
  # A genuine camera cut to the upper-body reaction; the action, prop and
  # model persist in world space and only the lens position changes.
  q=ease(2.65,args.seconds,t) if args.seconds>2.65 else 0
  cam.location=(-.53-.12*q,-4.32+.13*q,2.08+.04*q)
  target=Vector((-.13,-.08,1.52+.04*q))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 key(wrench,f,('rotation_euler',));key(torso,f);key(headroot,f)
 key(mouth,f,('scale',));key(smile,f,('scale',))
 for ep,gp in eyes:key(ep,f,('scale',));key(gp,f,('location',))
 for b in brows:key(b,f,('location','rotation_euler'))
 for a in arms:
  for name in ('upper','lower','sleeve','cuff'):
   key(a[name],f,('location','rotation_quaternion','scale'))
  for n in ('shoulder','elbow'):key(a[n],f,('location',))
  key(a['hand'],f)
 key(cam,f,('location','rotation_euler'))
scene.frame_set(min(F,max(1,args.frame)))
if args.blend:
 p=Path(args.blend).resolve();p.parent.mkdir(parents=True,exist_ok=True);bpy.ops.wm.save_as_mainfile(filepath=str(p))
if args.animation:
 out.mkdir(parents=True,exist_ok=True);scene.render.filepath=str(out)+'/'
 bpy.ops.render.render(animation=True)
else:
 scene.render.filepath=str(out);bpy.ops.render.render(write_still=True)
print('BENCHMARK_RENDERED',out,'frames',F,'width',args.width,'fps',args.fps,'engine',args.engine,'IK_assertions_passed')
