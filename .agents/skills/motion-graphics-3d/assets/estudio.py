import bpy as b,sys,os,time
from math import *
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.max_bounces=5
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=4
s.cycles.sample_clamp_indirect=4
s.cycles.use_denoising=True
s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_min_samples=4
s.cycles.adaptive_threshold=.075
s.render.use_persistent_data=True
s.render.resolution_x=1080
s.render.resolution_y=1350
s.render.resolution_percentage=100
s.render.fps=30
s.frame_end=54
s.render.use_motion_blur=True
s.render.motion_blur_shutter=.35
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Softbox')
s.world.color=(.39,.42,.5)
def rgb(h):return [float(int(h[j:j+2],16)/255)**2.2 for j in (0,2,4)]+[1]
def mat(name,h,r=.32,m=0,coat=0,noise=0):
 a=b.data.materials.new(name);a.use_nodes=True;nt=a.node_tree
 p=nt.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=rgb(h);p['Roughness'].default_value=r;p['Metallic'].default_value=m
 p['Coat Weight'].default_value=coat;p['Coat Roughness'].default_value=.14
 if noise:
  q=nt.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=noise;q.inputs['Detail'].default_value=2
  bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.19;bump.inputs['Distance'].default_value=.009
  nt.links.new(q.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs[0],p['Normal'])
 return a
iv=mat('Porcelana','ffedc7',.29,.06,.25,165)
ink=mat('Grafito','151720',.34,.24,.08)
rub=mat('Caucho','22232a',.49,0,0,85)
steel=mat('Aluminio','c5c9d3',.24,.92)
chrome=mat('Cromo','e6e7ed',.14,.97)
orange=mat('Bermellón','ff400e',.24,.14,.4)
sun=mat('Azafrán','ffa310',.27,.12,.38)
jade=mat('Laguna','007e81',.22,.24,.42)
sea=mat('Menta','6fe7ce',.25,.1,.4)
glass=mat('Óptica','11244a',.085,.68,.85)
gold=mat('Latón','efac57',.23,.84)
def obj(p,pos,a=None):
 o=b.context.object;o.parent=p;o.location=pos
 if a:o.data.materials.append(a)
 return o
def node(p=None,pos=(0,0,0),name='Eje'):
 b.ops.object.empty_add();o=obj(p,pos);o.name=name;return o
def bevel(o,r):
 if r:
  q=o.modifiers.new('Radio','BEVEL');q.width=r;q.segments=6;q.harden_normals=True
  o.modifiers.new('Normales','WEIGHTED_NORMAL')
 return o
def box(p,pos,size,a,r=.05):
 b.ops.mesh.primitive_cube_add(size=1);o=obj(p,pos,a);o.dimensions=size
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return bevel(o,r)
def cy(p,pos,r,h,a,edge=.025,vertical=False):
 b.ops.mesh.primitive_cylinder_add(vertices=112,radius=r,depth=h);o=obj(p,pos,a)
 if not vertical:o.rotation_euler.x=pi/2
 return bevel(o,min(edge,h*.41))
def ring(p,pos,r,w,a):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,major_segments=128,minor_segments=12);o=obj(p,pos,a);o.rotation_euler.x=pi/2
 for f in o.data.polygons:f.use_smooth=True
 return o
def ball(p,pos,scale,a):
 b.ops.mesh.primitive_uv_sphere_add(segments=80,ring_count=40);o=obj(p,pos,a);o.scale=scale
 for f in o.data.polygons:f.use_smooth=True
 return o
font_path=os.environ.get('FORMA_FONT','C:/Windows/Fonts/arialbd.ttf')
font=b.data.fonts.load(font_path) if os.path.isfile(font_path) else b.data.fonts.get('Bfont')
def word(p,pos,txt,size,a,align='CENTER'):
 b.ops.object.text_add();o=obj(p,pos,a);o.rotation_euler.x=pi/2
 d=o.data;d.body=txt;d.size=size;d.align_x=align;d.align_y='CENTER';d.extrude=.002;d.resolution_u=6
 if font:d.font=font
 return o
def radial(p,r,y,n,w,h,depth,a):
 for j in range(n):
  t=j*tau/n;o=box(p,(r*sin(t),y,r*cos(t)),(w,depth,h),a,min(w*.32,.009));o.rotation_euler.y=t
def light(pos,power,w,h,color):
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=power;o.data.shape='RECTANGLE';o.data.size=w;o.data.size_y=h;o.data.color=rgb(color)[:3]
light((-5,-5,7),980,5,5,'fff1da')
light((4,2,5),1280,2,5,'e0faff')
light((5,-5,1),390,1,5,'ffdfbc')
light((-4,1,-3),430,4,1,'ffd9c4')
b.ops.object.camera_add(location=(0,-24,4.1));s.camera=c=b.context.object;c.data.lens=46;c.data.sensor_fit='VERTICAL';c.rotation_euler=(Vector((0,0,-.85))-c.location).to_track_quat('-Z','Y').to_euler()
root=node(name='FORMA')
def ease(t):
 t=min(1,max(0,t));return t*t*(3-2*t)
