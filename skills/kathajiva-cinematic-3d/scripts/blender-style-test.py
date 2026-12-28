"""Original rounded cartoon workshop style test for Blender 4.x.
Run: blender -b -t 6 --python blender-style-test.py -- --output style-test.png
Optional: --animation --output style-test.mp4 (3 seconds at 30fps), --blend scene.blend.
No imported characters, images, brand logos, music, or third-party assets.
"""
import argparse, math, random, sys
from pathlib import Path
import bpy
from mathutils import Vector

argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
p=argparse.ArgumentParser()
p.add_argument("--output",default="style-test.png")
p.add_argument("--blend",default="")
p.add_argument("--animation",action="store_true")
p.add_argument("--width",type=int,default=540)
p.add_argument("--samples",type=int,default=64)
args=p.parse_args(argv)
out=Path(args.output).resolve();out.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=max(4,args.samples)
scene.cycles.use_denoising=False  # portable CPU builds may omit OpenImageDenoise
scene.render.resolution_x=args.width;scene.render.resolution_y=round(args.width*16/9);scene.render.resolution_percentage=100
scene.render.fps=30;scene.frame_start=1;scene.frame_end=90
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.world=bpy.data.worlds.new('Workshop ambient');scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.17,.21,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.30

def material(name,color,rough=.5,metal=0):
 m=bpy.data.materials.new(name);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*color,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
 return m

skin=material('Warm skin',(.48,.24,.12),.67); skin.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.04
skinlight=material('Skin warm highlight',(.60,.32,.18),.64)
hair=material('Dark sculpted hair',(.019,.014,.010),.48)
shirt=material('Forest teal fabric',(.028,.26,.23),.72)
shirtlight=material('Collar seam',(.055,.36,.31),.69)
pants=material('Slate trousers',(.055,.078,.088),.77)
shoe=material('Worn brown shoes',(.12,.075,.039),.68)
eye=material('Warm eye white',(.92,.87,.75),.31)
iris=material('Dark hazel iris',(.115,.055,.021),.27)
black=material('Pupil and mouth',(.02,.009,.007),.45)
wood=material('Honey wood',(.32,.16,.069),.53)
woodDark=material('Dark timber',(.17,.072,.028),.68)
woodLight=material('Light wood',(.52,.25,.085),.48)
wall=material('Workshop plaster',(.35,.32,.25),.91)
wallDark=material('Slate-painted lower wall',(.105,.16,.17),.78)
floor=material('Workshop stone',(.20,.20,.18),.80)
metal=material('Brushed steel',(.18,.22,.23),.31,.72)
brass=material('Aged brass',(.49,.25,.068),.30,.63)
blue=material('Cool window glass',(.12,.29,.39),.22,.12)
toolred=material('Oxide tool handle',(.44,.075,.035),.64)
warm=material('Practical lamp',(.73,.39,.11),.35)
bs=warm.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=(1,.57,.18,1);bs.inputs['Emission Strength'].default_value=3
def mat(o,m):o.data.materials.append(m);return o
def smooth(o):
 for f in o.data.polygons:f.use_smooth=True
 return o
def uv(name,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;mat(o,m);smooth(o);return o
def cube(name,loc,dims,m,bevel=.028):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dims;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);mat(o,m)
 if bevel:
  mod=o.modifiers.new('Soft rounded edges','BEVEL');mod.width=min(bevel,min(dims)/3);mod.segments=3
  no=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def cyl(name,loc,radius,depth,m,axis=(0,0,1),bevel=.018):
 bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=radius,depth=depth,location=loc);o=bpy.context.object;o.name=name;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');mat(o,m);smooth(o)
 if bevel:
  mod=o.modifiers.new('Rounded rim','BEVEL');mod.width=min(bevel,radius*.4,depth*.25);mod.segments=3
  o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def segment(name,a,b,r,m):
 a,b=Vector(a),Vector(b);return cyl(name,(a+b)/2,r,(b-a).length,m,b-a,r*.4)
def capsule(name,a,b,r,m):
 o=segment(name,a,b,r,m);uv(name+' upper',a,(r,r,r),m);uv(name+' lower',b,(r,r,r),m);return o
def line_curve(name,points,r,m):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('POLY');s.points.add(len(points)-1)
 for bp,co in zip(s.points,points):bp.co=(*co,1)
 o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.data.materials.append(m);return o
def torus(name,loc,radius,minor,m,axis=(0,0,1)):
 bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=12,location=loc,major_radius=radius,minor_radius=minor)
 o=bpy.context.object;o.name=name;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');mat(o,m);smooth(o);return o

# original set: timber workshop, perspective layers and realistic floor/contact shadows
cube('Floor',(0,0,-.1),(12,11,.2),floor,.01)
random.seed(9)
for i in range(-6,7):
 cube('Floor joint',(i*.74,0,.007),(.012,9,.006),woodDark,0)
for i in range(-5,6):cube('Cross floor joint',(0,i*.74,.008),(10,.010,.006),woodDark,0)
cube('Back wall',(0,2.55,1.85),(9,.18,3.7),wall,.01)
cube('Lower painted wall',(0,2.44,.53),(9,.035,1.06),wallDark,.006)
cube('Left wall',(-3.65,.10,1.85),(.18,5,3.7),wall,.01)
for x in (-2.7,-.65,1.35,3.35):cube('Frame timber',(x,2.38,1.82),(.13,.17,3.65),woodDark)
cube('Overhead beam',(0,2.28,3.4),(7,.23,.22),woodDark,.035)
# window with softly blue practical contrast (no external textures)
cube('Window inset',(-1.61,2.43,2.38),(1.68,.06,1.38),woodDark)
cube('Window panes',(-1.61,2.385,2.38),(1.52,.04,1.23),blue,.01)
for loc,dim in [((-1.61,2.34,2.38),(.07,.085,1.29)),((-1.61,2.34,2.38),(1.58,.085,.07)),((-1.61,2.34,1.72),(1.75,.13,.09))]:cube('Window mullion',loc,dim,woodLight)
# shelves and props behind action
cube('Shelf',(1.55,2.14,2.3),(2.6,.52,.12),woodLight)
for i,h in enumerate((.28,.38,.25,.45)):
 x=.65+i*.50;cube('Storage box',(x,2.10,2.36+h/2),(.36,.34,h),wood if i%2 else metal)
cube('Tool board',(1.51,2.36,1.55),(2.28,.09,.82),woodDark)
for i in range(5):
 x=.65+i*.43;segment('Hanging tool shaft',(x,2.24,1.32),(x,2.24,1.75),.025,metal)
 cyl('Tool grip',(x,2.23,1.30),.045,.25,toolred)
 cube('Tool working head',(x,2.20,1.79),(.15,.07,.075),metal,.015)
for j in range(4):cube('Timber offcut',(-2.9+.16*j,1.80,.37+.12*j),(.17,.28,.75),woodLight)
# beam practical fixture
cube('Lamp housing',(.1,1.15,3.46),(1.43,.25,.11),metal)
cube('Lamp diffuser',(.1,1.15,3.39),(1.33,.19,.04),warm,.015)

# Workbench and original wooden mechanism. No reference car or copied image.
cube('Workbench top',(.73,.04,1.01),(1.89,.93,.16),woodLight,.035)
for x in (-.05,1.50):
 for y in (-.30,.37):cube('Workbench leg',(x,y,.49),(.14,.14,.98),woodDark)
cube('Workbench stretcher',(.73,.34,.36),(1.54,.13,.16),woodDark)
cube('Mechanism base',(.82,.06,1.14),(1.25,.60,.12),wood)
for yy in (-.35,.28):cube('Axle support',(.82,yy,1.39),(.16,.12,.52),woodDark)
center=Vector((.82,-.07,1.60))
segment('Axle',(center.x,-.45,center.z),(center.x,.35,center.z),.06,metal)
bpy.ops.object.empty_add(type='PLAIN_AXES',location=center);wheel=bpy.context.object;wheel.name='Wheel assembly animated pivot'
def parent_world(o,parent):
 bpy.context.view_layer.update();mw=o.matrix_world.copy();o.parent=parent;o.matrix_world=mw;bpy.context.view_layer.update()
circ=torus('Wooden wheel rim',center,.39,.065,woodLight,axis=(0,1,0));parent_world(circ,wheel)
for i in range(8):
 a=2*math.pi*i/8;pt=center+Vector((.35*math.cos(a),0,.35*math.sin(a)));sp=segment('Wheel spoke',center,pt,.026,woodDark);parent_world(sp,wheel)
hub=cyl('Wheel hub',center,.11,.18,brass,axis=(0,1,0));parent_world(hub,wheel)
knob_radius=.32
knob=segment('Hand crank',center+Vector((knob_radius,-.05,0)),center+Vector((knob_radius,-.23,0)),.055,woodDark);parent_world(knob,wheel)
cube('Note block',(.23,-.29,1.115),(.28,.22,.035),wall)
segment('Hand tool',(.21,-.38,1.13),(.50,-.29,1.13),.025,metal)
cyl('Tool handle',(.52,-.29,1.15),.036,.13,toolred,axis=(1,.25,0))

# Original adult artisan: rounded, dimensional body and face, not a copied character.
x=-.48;y=-.48
# legs and grounded shoes (sole touches floor)
for sign in (-1,1):
 a=(x+sign*.13,y,1.04);b=(x+sign*.16,y-.015,.58);c=(x+sign*.18,y-.05,.17)
 capsule('Trouser upper',a,b,.112,pants);capsule('Trouser lower',b,c,.093,pants)
 uv('Shoe',(c[0],c[1]-.11,.098),(.115,.20,.098),shoe)
uv('Pelvis',(x,y,1.06),(.31,.20,.22),pants)
uv('Rounded fabric torso',(x,y,1.35),(.35,.225,.42),shirt)
uv('Collar',(x,y-.015,1.68),(.18,.16,.065),shirtlight)
uv('Neck',(x,y,1.74),(.108,.103,.16),skin)
# torso seam and pocket
cube('Pocket',(x+.13,y-.21,1.38),(.13,.035,.115),shirtlight,.02)
for z in (1.32,1.47,1.60):uv('Button',(x,y-.23,z),(.019,.013,.019),woodLight)
# head: adult jaw and cheek shape, sculpted eyebrows and gaze
head=Vector((x,y-.015,2.03));uv('Head skin',head,(.323,.283,.358),skin)
uv('Soft jaw',head+Vector((0,-.035,-.16)),(.272,.235,.205),skin)
for s in (-1,1):uv('Ear',head+Vector((s*.321,.005,-.025)),(.064,.083,.112),skinlight)
# anatomical facing -Y
uv('Hair main',head+Vector((0,.015,.175)),(.334,.292,.205),hair)
for j in range(4):
 xx=-.20+.12*j;zz=.234+.019*math.sin(j);o=uv('Sculpted sweeping hair',head+Vector((xx,-.12,zz)),(.15,.155,.095),hair);o.rotation_euler[1]=-.22+.19*j
for sign in (-1,1):
 uv('Hair temple',head+Vector((sign*.267,.02,.055)),(.078,.22,.15),hair)
 cx=head+Vector((sign*.11,-.237,.025))
 uv('Eyes',cx,(.089,.049,.108),eye)
 # gaze toward mechanism to screen right
 uv('Iris',cx+Vector((.024,-.042,-.016)),(.041,.018,.049),iris)
 uv('Pupil',cx+Vector((.029,-.056,-.016)),(.023,.010,.031),black)
 uv('Catchlight',cx+Vector((.017,-.064,.010)),(.010,.004,.013),eye)
 brow=uv('Eyebrow',head+Vector((sign*.108,-.241,.146)),(.095,.026,.024),hair);brow.rotation_euler[1]=sign*.10
uv('Nose',head+Vector((0,-.273,-.045)),(.065,.070,.071),skinlight)
# restrained smile
line_curve('Mouth smile',[head+Vector((-.075,-.248,-.155)),head+Vector((-.035,-.267,-.174)),head+Vector((.035,-.267,-.174)),head+Vector((.075,-.248,-.155))],.015,black)
# left arm supports workbench; right articulated arm contacts crank; rounded elbow/hand
shoulder_l=Vector((x-.30,y,1.58));elbow_l=Vector((x-.38,y-.04,1.27));hand_l=Vector((x-.27,y-.07,1.02))
capsule('Left sleeve',shoulder_l,(shoulder_l+elbow_l)*.5,.105,shirt);capsule('Left upper arm',(shoulder_l+elbow_l)*.5,elbow_l,.073,skin);capsule('Left forearm',elbow_l,hand_l,.06,skin)
uv('Supporting left hand',hand_l,(.09,.07,.055),skin)
shoulder_r=Vector((x+.30,y,1.58));elbow_r=Vector((.00,y-.18,1.36))
capsule('Right sleeve',shoulder_r,(shoulder_r+elbow_r)*.5,.107,shirt)
# Extend one articulated hand to the near rim, not an impossible long reach. The two dynamic point-to-point meshes below illustrate adaptation.
upper=cyl('Right upper arm',(0,0,0),.071,1,skin)
lower=cyl('Right forearm',(0,0,0),.060,1,skin)
joint=uv('Right elbow',(0,0,0),(.072,.072,.072),skin)
palm=uv('Right palm',(0,0,0),(.087,.061,.071),skin)
thumb=uv('Right thumb',(0,0,0),(.030,.033,.047),skinlight)
# Position artisan beside the wheel; shift wheel set as a whole slightly toward artist for grip; front crank rotates through a small arc.
# Key the wheel in a subtle arc and aim the arm toward its physical contact point. For full production use IK/constraints with fixed segment lengths.
def place_segment(o,a,b,r):
 a,b=Vector(a),Vector(b);o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y');o.scale=(1,1,(b-a).length)
for frame in range(1,91,3):
 q=(frame-1)/89
 angle=math.pi*.87+(.24*math.sin(q*math.pi))
 wheel.rotation_euler[1]=angle;wheel.keyframe_insert(data_path='rotation_euler',frame=frame)
 pt=center+Vector((knob_radius*math.cos(angle),-.18,-knob_radius*math.sin(angle)))
 elbow=Vector((.04,-.46,1.39+.06*math.sin(q*math.pi)))
 place_segment(upper,shoulder_r,elbow,.071);place_segment(lower,elbow,pt,.06);joint.location=elbow;palm.location=pt;thumb.location=pt+Vector((-.05,-.035,.045))
 for o in (upper,lower):
  o.keyframe_insert(data_path='location',frame=frame);o.keyframe_insert(data_path='rotation_quaternion',frame=frame);o.keyframe_insert(data_path='scale',frame=frame)
 for o in (joint,palm,thumb):o.keyframe_insert(data_path='location',frame=frame)

# Character and prop are the subject; practical motivated key plus controlled rim.
def area(name,loc,color,energy,size,target):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.color=color;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
area('Warm window key',(-3,-3.6,5.0),(1,.78,.52),650,2.8,(0,0,1.5))
area('Cool soft fill',(3,-2.2,3.1),(.61,.79,1),120,3.2,(0,0,1.55))
area('Cool rim separation',(1.6,2.0,3.25),(.54,.80,1),550,1.6,(0,-.1,1.8))
area('Motivated overhead practical',(.15,.8,3.35),(1,.72,.46),160,1.2,(.15,0,1.1))
bpy.ops.object.camera_add(location=(3.15,-6.75,2.95));camera=bpy.context.object;scene.camera=camera
camera.data.lens=37;camera.data.sensor_fit='VERTICAL';camera.data.sensor_height=24
def cam_at(frame,loc):
 camera.location=loc;camera.rotation_euler=(Vector((.21,-.08,1.43))-camera.location).to_track_quat('-Z','Y').to_euler()
 camera.keyframe_insert(data_path='location',frame=frame);camera.keyframe_insert(data_path='rotation_euler',frame=frame)
cam_at(1,(2.15,-7.85,2.85));cam_at(90,(1.90,-7.30,2.76))
# Depth of field intentionally gentle, essential object remains readable.
camera.data.dof.use_dof=True;camera.data.dof.focus_distance=7.6;camera.data.dof.aperture_fstop=6.3
scene.frame_set(45)
if args.blend:
 b=Path(args.blend).resolve();b.parent.mkdir(parents=True,exist_ok=True);bpy.ops.wm.save_as_mainfile(filepath=str(b))
if args.animation:
 scene.render.image_settings.file_format='FFMPEG';scene.render.ffmpeg.format='MPEG4';scene.render.ffmpeg.codec='H264';scene.render.ffmpeg.constant_rate_factor='MEDIUM';scene.render.filepath=str(out);bpy.ops.render.render(animation=True)
else:
 scene.render.image_settings.file_format='PNG';scene.render.filepath=str(out);bpy.ops.render.render(write_still=True)
print('Rendered original visual test:',out)
