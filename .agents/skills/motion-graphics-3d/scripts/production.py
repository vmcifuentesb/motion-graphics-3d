"""Plan, render and verify a continuous Blender animation. No project code is imported."""
import argparse,json,subprocess,sys,time
from pathlib import Path
from fractions import Fraction
from decimal import Decimal

def plan(p):
    fps=p["fps"]
    assert all(type(p[x]) is int and p[x]>0 for x in ("fps","width","height"))
    assert not (p["width"]%2 or p["height"]%2)
    total=Decimal(0)
    end=0
    cuts=[]
    for shot in p["shots"]:
        start=end+1
        total+=Decimal(str(shot["seconds"]))
        end=round(total*fps)
        if end<start: raise ValueError("Plano sin fotogramas")
        cuts.append((start,end,shot["title"]))
    if not cuts or total!=Decimal(str(p["seconds"])) or total*fps!=end:
        raise ValueError("Revisa la duración total y su correspondencia con los fps")
    return cuts

def valid(path,size):
    from PIL import Image
    try:
        with Image.open(path) as im:
            im.load()
            return im.size==size and im.format=="PNG"
    except (OSError,ValueError):return False

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=["plan","sample","render","encode","verify"])
    ap.add_argument("project",type=Path)
    ap.add_argument("--blend",type=Path)
    ap.add_argument("--video",type=Path)
    ap.add_argument("--frames",type=int,nargs="+")
    args=ap.parse_args()
    p=json.loads(args.project.read_text(encoding="utf-8-sig"))
    cuts=plan(p)
    n=cuts[-1][1]
    fps=p["fps"]
    size=p["width"],p["height"]
    folder=args.project.resolve().parent
    frames=folder/"frames"
    video=args.video or folder/"video.mp4"
    if args.mode=="plan":
        for a,z,label in cuts:print(f"{a:05d}–{z:05d}  {label}")
        print(n,"frames",fps,"fps",size)
        return
    def png(i):return frames/f"{i:06}.png"
    if args.mode in ("sample","render"):
        import bpy
        if not args.blend:ap.error("--blend requerido")
        bpy.ops.wm.open_mainfile(filepath=str(args.blend.resolve()),use_scripts=False)
        scene=bpy.context.scene
        if scene.frame_start!=1 or scene.frame_end!=n or scene.render.fps/scene.render.fps_base!=fps:
            raise ValueError("La escena debe cubrir el plan desde el fotograma 1 y coincidir en fps")
        scene.render.resolution_x,scene.render.resolution_y=size
        scene.render.resolution_percentage=100
        scene.render.image_settings.file_format="PNG"
        scene.render.use_file_extension=True
        frames.mkdir(exist_ok=True)
        selection=args.frames or (sorted({i for a,z,_ in cuts for i in (a,(a+z)//2,z)}) if args.mode=="sample" else range(1,n+1))
        for i in selection:
            if not 1<=i<=n:raise ValueError(i)
            if valid(png(i),size):continue
            scene.frame_set(i)
            tmp=png(i).with_suffix(".part.png")
            scene.render.filepath=str(tmp)
            t=time.monotonic()
            bpy.ops.render.render(write_still=True)
            if not valid(tmp,size):raise RuntimeError(tmp)
            tmp.replace(png(i))
            print(i,round(time.monotonic()-t,2),"s",flush=True)
        return
    if args.mode=="encode":
        from PIL import Image
        for i in range(1,n+1):
            if not valid(png(i),size):raise ValueError(png(i))
            with Image.open(png(i)) as im:
                if "A" in im.getbands() and im.getchannel("A").getextrema()[0]<255:
                    raise ValueError("Compón el fondo antes de exportar "+str(png(i)))
        subprocess.run(["ffmpeg","-v","error","-n","-framerate",str(fps),"-start_number","1","-i",str(frames/"%06d.png"),"-frames:v",str(n),"-c:v","libx264","-crf","14","-pix_fmt","yuv420p","-movflags","+faststart",str(video)],check=True)
    st=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-count_frames","-show_streams","-of","json",str(video)]))["streams"][0]
    if (st["width"],st["height"])!=size or int(st["nb_read_frames"])!=n or Fraction(st["avg_frame_rate"])!=fps or abs(float(st["duration"])-n/fps)>.001:
        raise ValueError("El video no coincide con el plan")
    print("OK",video,n,size,fps,st["duration"])
if __name__=="__main__":main()
