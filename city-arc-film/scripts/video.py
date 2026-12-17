"""Frames, typography, storyboard and MP4 export for arcfilm.py."""
import os
import shutil
import subprocess as sp
import sys
from contextlib import ExitStack, contextmanager
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageStat

VIDEO = {'.mp4','.mov','.webm','.mkv','.m4v','.avi'}


def ffmpeg():
    exe = os.environ.get('FFMPEG') or shutil.which('ffmpeg')
    if not exe:
        import imageio_ffmpeg
        exe = imageio_ffmpeg.get_ffmpeg_exe()
    return [exe, '-hide_banner','-v','error','-nostdin']


def font_file(given, needs_cjk):
    fonts = [given] if given else [
        '/System/Library/Fonts/Supplemental/Songti.ttc',
        '/System/Library/Fonts/STHeiti Medium.ttc',
        'C:/Windows/Fonts/msyh.ttc','C:/Windows/Fonts/simhei.ttf',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
        '/usr/share/fonts/truetype/arphic/uming.ttc']
    if not given and not needs_cjk:
        fonts = ['C:/Windows/Fonts/arial.ttf', '/System/Library/Fonts/Supplemental/Arial.ttf',
                 '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'] + fonts
    for path in fonts:
        if Path(path).is_file():
            f = ImageFont.truetype(str(path), 32)
            if not needs_cjk or bytes(f.getmask('城')) != bytes(f.getmask('海')):
                return str(path)
    raise ValueError('请用 --font 指定可显示中文的 TTF、OTF 或 TTC 文件。 / Use --font with a suitable TTF, OTF or TTC. Bilingual text needs CJK coverage.')


def smooth(t):
    t = max(0., min(1., t))
    return t*t*(3-2*t)


def still(path, size):
    with Image.open(path) as im:
        return ImageOps.fit(ImageOps.exif_transpose(im).convert('RGB'), size,
                            method=Image.Resampling.LANCZOS)


def movie_frames(path, size, fps, count, available, preview):
    w,h = size
    take = 1 if preview else (1 if count==1 else available)
    vf = f'fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1'
    command = ffmpeg()+['-i',str(path),'-an','-vf',vf,'-frames:v',str(take),
                       '-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    with sp.Popen(command,stdout=sp.PIPE) as proc:
        try:
            idx = -1
            for i in range(1 if preview else count):
                need = round(i*(take-1)/max(1,count-1))
                while idx < need:
                    data = proc.stdout.read(w*h*3)
                    if len(data) != w*h*3:
                        raise ValueError(f'{path.name} 长度不足或解码失败 / Could not decode，需 {take} 帧。 / Short or undecodable clip. Need {take} frames.')
                    idx += 1
                yield Image.frombytes('RGB',size,data)
            if proc.wait():
                raise RuntimeError(f'解码失败 / Could not decode {path.name}')
        finally:
            if proc.poll() is None:
                proc.terminate()


def frames(s, base, size, fps, preview):
    file = base / s['file']
    count = s['frames']
    if file.suffix.lower() in VIDEO:
        available = count if s.get('slow_file') else s.get('normal_frames', count)
        yield from movie_frames(file,size,fps,count,available,preview)
        return
    w,h = size
    im = still(file,size)
    lit = still(base/s['lit_file'],size) if s.get('lit_file') else None
    kind = s.get('motion','hold')
    if kind not in ('hold','push','pull','left','right'):
        raise ValueError(f'未知运镜 / Unknown motion {kind}')
    for i in ([count//2] if preview else range(count)):
        t = i/max(1,count-1)
        frame = Image.blend(im,lit,smooth((t-.24)/.39)) if lit is not None else im
        if kind == 'hold':
            yield frame.copy()
            continue
        t = .65*t + .35*smooth(t)
        depth = min(.046, .075*count/fps)
        anchor = .5
        if kind in ('left','right'):
            anchor = t if kind=='right' else 1-t
        else:
            depth *= t if kind=='push' else 1-t
        dx,dy = w*depth*anchor, h*depth*.43
        box = (dx,dy,min(w,dx+w*(1-depth)),min(h,dy+h*(1-depth)))
        yield frame.resize(size, Image.Resampling.BICUBIC, box=box)


def label(im, s, font, city=False):
    w,h = im.size
    x,y = s.get('pos',[.5,.21])
    tone = s.get('tone','auto')
    width = min(s.get('max_width',.88), 2*min(x,1-x)-.035)
    if not (.03<y<.97 and width>.1 and tone in ('auto','light','dark')):
        raise ValueError(f"无效的字幕位置或色调 / Invalid title position or tone {s.get('zh')}")
    patch = im.crop((round(w*(x-width/2)), round(h*max(0,y-.04)),
                     round(w*(x+width/2)),round(h*min(1,y+.11))))
    light = tone=='light' or (tone=='auto' and ImageStat.Stat(patch.convert('L')).mean[0]<146)
    color,accent,shadow = (('#fff6e5','#ffd788',(9,18,24,140)) if light else
                           ('#132d38','#78381e',(255,247,224,120)))
    overlay = Image.new('RGBA',im.size)
    d = ImageDraw.Draw(overlay)
    unit = min(w/1920, h/1080) if w>=h else w/1180
    seal = s.get('seal','').strip() if city else ''
    vertical = bool(seal and len(seal)<=4 and s.get('zh'))
    if vertical:
        width -= 140*unit/w
    fields = [('zh',144 if city else 72,color),('credit',34,accent),('en',41 if city else 38,color)]
    if seal and not vertical:
        fields.append(('seal',36,accent))
    if not s.get('zh') and s.get('en'):
        fields = [('en', 92 if city else 61, color)] + [f for f in fields if f[0] not in ('zh','en')]
    cy = y*h
    for field, nominal, ink in fields:
        for line in s.get(field,'').strip().splitlines():
            if not line:
                continue
            px = max(8, round(nominal*unit))
            for _ in range(4):
                face = ImageFont.truetype(font,px)
                a,b,c,e = d.textbbox((0,0),line,font=face)
                if c-a <= width*w:
                    break
                px = max(5,int(px*width*w/(c-a)) - 1)
            if c-a>width*w or cy+(e-b)/2>h*.99 or cy-(e-b)/2<h*.01:
                raise ValueError(f'文字超出安全区，缩短或移动这行文字 / Shorten or reposition the text {line}')
            if px < 24*unit:
                print(f'请检查小字 / Review small text {line}', file=sys.stderr)
            ox = round(w*x - (c+a)/2)
            oy = round(cy - (e+b)/2)
            d.text((ox,oy),line,font=face,fill=ink,stroke_width=max(1,round(unit*1.6)),stroke_fill=shadow)
            if city and field=='zh' and vertical:
                sx = round(ox+c+19*unit)
                sy = round(cy-75*unit)
                sw,sh = round(51*unit),round(168*unit)
                if sx+sw>w or sy<0 or sy+sh>h:
                    raise ValueError('印章超出画面，请移动落款。 / Move the city title to keep the seal in frame.')
                d.rounded_rectangle((sx,sy,sx+sw,sy+sh),radius=round(5*unit),
                                    fill='#a72a1d',outline='#ffe2ae',width=max(1,round(unit*1.5)))
                face_seal = ImageFont.truetype(font,max(6,round(32*unit)))
                for i,ch in enumerate(seal):
                    d.text((sx+sw/2,sy+(i+.5)*sh/len(seal)),ch,font=face_seal,
                           fill='#ffe2ae',anchor='mm')
            cy += px*(.81 if city and field=='zh' else 1.13 if field=='zh' else 1.25)
    bounds = overlay.getbbox()
    if bounds:
        return overlay.crop(bounds),bounds[:2]


def stamp(frame, card, opacity=1):
    if not card or opacity<=0:
        return
    layer, pos = card
    mask = layer.getchannel('A')
    if opacity<1:
        mask = mask.point(lambda x: round(opacity*x))
    frame.paste(layer,pos,mask)


@contextmanager
def writer(path,size,fps):
    temp = path.with_suffix('.partial.mp4')
    cmd = ffmpeg()+['-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}',
                    '-r',str(fps),'-i','pipe:0','-an','-c:v','libx264','-preset','veryfast',
                    '-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(temp)]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        try:
            yield proc.stdin
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError(f'视频编码失败 / Encoding failed {path.name}')
    temp.rename(path)


def soundtrack(p, base, dest):
    m = p.get('music')
    if not m:
        return
    if m.get('cleared') is not True or not m.get('rights') or not m.get('source'):
        print('配乐许可或来源待核实，已保留静音版。 / Music rights or source pending. Silent files saved.',file=sys.stderr)
        return
    path = base / m['file']
    sec = p['frames']/p['fps']
    offset = float(m.get('offset',0))
    if offset<0:
        raise ValueError('音乐起点不能为负。 / Music offset cannot be negative.')
    audio = ['-ss',str(offset),'-i',str(path)]
    test = sp.run(ffmpeg()+audio+['-t',str(sec),'-map','0:a:0','-ac','1','-ar','8000',
                                '-f','s16le','pipe:1'],stdout=sp.PIPE)
    if test.returncode or len(test.stdout)<(sec-.002)*16000:
        raise ValueError('已输出静音版。配乐不可读或长度不足，请检查文件和起点。 / Silent version saved. Check music length and offset.')
    cmd = ffmpeg()+['-n','-i',str(dest/'subtitled.mp4')]+audio+['-map','0:v:0','-map','1:a:0',
                     '-c:v','copy','-c:a','aac','-b:a','192k','-t',str(sec),'-movflags','+faststart',
                     str(dest/'film.mp4')]
    if sp.run(cmd).returncode:
        raise RuntimeError('配乐合成失败，静音版已保存。 / Audio mux failed. Silent version saved.')


def render(p,args,ranges):
    base = args.manifest.resolve().parent
    w,h = size = tuple(int(x) for x in args.size.lower().split('x'))
    if min(size)<240 or w%2 or h%2:
        raise ValueError('宽和高须为不小于 240 的偶数。 / Use even dimensions of at least 240 pixels.')
    preview = args.command=='review'
    fps,dest = p['fps'],args.out
    visible = ''.join(s.get(k,'') for s in [*p['shots'], p.get('reveal') or {}]
                      for k in ('zh','credit','en','seal'))
    font = font_file(args.font, any('一' <= ch <= '鿿' for ch in visible))
    missing, pending = [], []
    for i,s,a,b,card in ranges(p):
        for path in [s.get('file'),s.get('lit_file')] if s.get('lit_file') else [s.get('file')]:
            if not path or not (base/path).is_file():
                missing.append(f'{i:02} {path}')
        if not s.get('source') or s.get('rights','') in ('','待核实','Pending'):
            pending.append(str(i))
    if missing:
        raise ValueError('素材缺失， / Missing files '+'，'.join(missing))
    if pending:
        print('画面来源或许可待核实，仅供内部审看。镜号  / Check rights or sources for shots '+', '.join(pending), file=sys.stderr)
    dest.mkdir(parents=True, exist_ok=False)
    cols = min(3, len(p['shots']))
    tw = 480 if w>=h else 270
    th = round(tw*h/w)
    board = Image.new('RGB', (cols*(tw+12)+12, ((len(p['shots'])+cols-1)//cols)*(th+41)+12), '#142128')
    draw = ImageDraw.Draw(board)
    small = ImageFont.truetype(font,18)
    if preview:
        (dest/'frames').mkdir()
    with ExitStack() as stack:
        if not preview:
            clean = stack.enter_context(writer(dest/'clean.mp4',size,fps))
            captioned = stack.enter_context(writer(dest/'subtitled.mp4',size,fps))
        for i,s,a,b,card in ranges(p):
            for j,frame in enumerate(frames(s,base,size,fps,preview)):
                if j==0:
                    text = label(frame,s,font)
                    title = label(frame,card,font,True) if card else None
                if not preview:
                    clean.write(frame.tobytes())
                fade = max(1,round(fps*.2))
                stamp(frame,text,1 if preview or not card else smooth((j+1)/fade))
                if card:
                    stamp(frame,title,1 if preview else smooth((j-card['after']+1)/fade))
                if not preview:
                    captioned.write(frame.tobytes())
                if preview or j==(b-a-1 if card else (b-a)//2):
                    if preview:
                        frame.save(dest/'frames'/f'{i:02}.png')
                    x,y = 12+(i-1)%cols*(tw+12), 12+(i-1)//cols*(th+41)
                    board.paste(frame.resize((tw,th),Image.Resampling.LANCZOS),(x,y))
                    line = f"{i:02}    {a/fps:.2f}s    {b-a}f    "+(s.get('zh') or s.get('en','')).split('\n')[0][:15]
                    draw.text((x+2,y+th+5),line,font=small,fill='#f5e3bf')
    board.save(dest/'overview.jpg',quality=94)
    if preview:
        # Inspect the broad silhouette on a separate sheet, never on the export.
        apex,side = p.get('arc',[.43,.71])
        for idx in range(len(p['shots'])):
            x,y = 12+idx%cols*(tw+12), 12+idx//cols*(th+41)
            def point(u):
                return x+u, y+th*(apex+(side-apex)*(2*u/tw-1)**2)
            for u in range(0,tw-6,12):
                segment = [point(u),point(u+6)]
                draw.line(segment,fill='#1b2936',width=3)
                draw.line(segment,fill='#6fffe3',width=1)
        board.save(dest/'alignment.jpg',quality=94)
    if not preview:
        soundtrack(p,base,dest)
