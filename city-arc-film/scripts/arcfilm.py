#!/usr/bin/env python3
"""Plan and render a city arc film from a portable, frame-based manifest."""
import argparse
import csv
import json
import sys
from pathlib import Path

REFERENCE = Path(__file__).resolve().parents[1] / 'references' / 'maoming.csv'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def example_rows(lang):
    table = REFERENCE.with_name('maoming.en.csv') if lang == 'en' else REFERENCE
    with table.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f)
        next(reader)
        fields = ['id','start','end','frames','role','zh','en','direction','fact']
        return [dict(zip(fields, row, strict=True)) for row in reader]


def create(args):
    ref = example_rows(args.lang)
    n, fps = args.count, args.fps
    require(2 <= n and 1 <= fps <= 120 and args.seconds > 0, '至少两镜，帧率须在 1 到 120 之间，时长须为正。 / Use at least two shots, 1–120 fps and a positive duration.')
    total = round(fps * args.seconds)
    require(total >= n + 1, '时长太短，无法分配镜头和片尾落款。 / Too short for the shots and end title.')
    if args.example:
        require((n, fps, total) == (39, 30, 600), '复盘样例采用 39 镜、30 fps、600 帧。新节奏请用 --city。 / Use --city to customize timing.')
    city = '茂名' if args.example else args.city.strip()
    require(city, '请填写城市名。 / Supply a city name.')
    # Interpolate cumulative frame boundaries, then round once on the target grid.
    edges = [int(r['start']) for r in ref]
    end = min(total - 2, max(n - 1, round(total * edges[-1] / 600)))
    cuts = [0]
    for i in range(1, n - 1):
        j, rem = divmod(i * (len(edges) - 1), n - 1)
        point = edges[j] + rem / (n - 1) * (edges[j + 1] - edges[j])
        cuts.append(min(end - (n - 1 - i), max(cuts[-1] + 1, round(point * end / edges[-1]))))
    cuts += [end, total]
    last = total - end
    card = dict(after=max(1, min(last-1, round(last * 44 / 107))),
                zh=city, en='', seal='', pos=[.5, .53], tone='auto')
    if args.example:
        card.update(en='MAOMING', seal='千年荔乡', pos=[.385, .5], tone='dark')
    project = dict(city=city, lang=args.lang, fps=fps, frames=total, music=None, reveal=card, shots=[])
    for i in range(n):
        k = 38 if i == n-1 else round(i * 37 / max(1, n-2))
        row = ref[k]
        shot = dict(role=row['role'], frames=cuts[i+1]-cuts[i],
                    file=f'media/{i+1:02d}.png', zh='', en='', pos=[.5, .21], tone='auto',
                    motion='hold' if i == n-1 else ('pull' if i % 3 == 2 else 'push'),
                    direction='', fact='', source='', rights='Pending' if args.lang=='en' else '待核实', ai='')
        if args.example:
            shot.update(zh=row['zh'], en=row['en'], direction=row['direction'],
                        fact=row['fact'])
            if i+1 in (4, 5):
                shot.update(motion='hold')
            if i+1 in (22, 28):
                shot.update(pos=[.5, .15])
            if i+1 == 39:
                shot.update(zh='一骑红尘妃子笑\n无人知是荔枝来', credit='唐·杜牧《过华清宫绝句三首·其一》',
                            en='A rider stirs red dust. The imperial consort smiles.\nWho would guess he brings her lychees?',
                            pos=[.385, .10], tone='light', max_width=.68)
        project['shots'].append(shot)
    folder = args.folder
    folder.mkdir(parents=True, exist_ok=False)
    (folder/'media').mkdir()
    (folder/'film.json').write_text(json.dumps(project, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    write_plan(project, folder)
    print(folder/'film.json')


def timed(project, slow):
    shots, fps = project['shots'], project['fps']
    require(type(fps) == int and 1 <= fps <= 120 and shots, 'fps 或镜头列表无效。 / Invalid frame rate or shot list.')
    require(all(type(s['frames']) == int and s['frames'] > 0 for s in shots), '镜长必须是正整数帧。 / Shot lengths must be positive integers.')
    require(sum(s['frames'] for s in shots) == project['frames'], '各镜帧数之和与项目 frames 不一致。 / The sum of shot frames must match the project frame count.')
    reveal = project.get('reveal')
    if reveal:
        require(type(reveal['after']) == int and 0 < reveal['after'] < shots[-1]['frames'],
                'reveal.after 必须落在末镜内部。 / reveal.after must be inside the last shot.')
    if slow:
        for i, s in enumerate(shots):
            s['normal_frames'] = s['frames']
            s['frames'] = fps * (4 if i == len(shots)-1 else 2)
            s['file'] = s.get('slow_file') or s['file']
        if reveal:
            reveal['after'] = round(fps * 4 * .48)
        project['frames'] = sum(s['frames'] for s in shots)
        project['music'] = None
    print(f"{len(shots)} 镜 / shots · {project['frames']} 帧 / frames · {project['frames']/fps:.3f} s · {fps} fps")
    return project


def ranges(p):
    start = 0
    for i, s in enumerate(p['shots'], 1):
        stop = start + s['frames']
        yield i, s, start, stop, p.get('reveal') if i == len(p['shots']) else None
        start = stop


def timestamp(frame, fps):
    sec, ms = divmod((frame * 1000 + fps//2)//fps, 1000)
    return f'{sec//3600:02}:{sec//60%60:02}:{sec%60:02},{ms:03}'


def write_plan(p, dest):
    def cell(x):
        v = str(x)
        return "'" + v if v.lstrip().startswith(('=', '@', '+', '-')) else v

    eng = p.get('lang') == 'en'
    fps, cues = p['fps'], []
    def cue(a,b,text):
        if text:
            cues.append(f'{len(cues)+1}\n{timestamp(a,fps)} --> {timestamp(b,fps)}\n{text}\n\n')

    with (dest/'shots.csv').open('w', encoding='utf-8-sig', newline='') as f:
        out = csv.writer(f)
        out.writerow(['Shot','Start','End exclusive','Frames','In','Out','Story beat','Chinese','Credit',
                      'English','Direction','Motion','File','Lit plate','Caption reference','Picture source',
                      'Rights or limits','AI work'] if eng else ['编号','起始帧','结束帧不含','帧数','入点','出点','选题','中文','署名','英文','方向','运动',
                      '文件','亮灯图','字幕依据','画面来源','许可或限制','AI处理'])
        for i,s,a,b,card in ranges(p):
            vals = [s.get(k,'') for k in ('role','zh','credit','en','direction','motion','file','lit_file','fact','source','rights','ai')]
            out.writerow([i,a,b,b-a,timestamp(a,fps),timestamp(b,fps)] + list(map(cell, vals)))
            txt = '\n'.join(x for x in (s.get('zh'), s.get('credit'), s.get('en')) if x)
            mid = a+card['after'] if card else b
            cue(a,mid,txt)
            if card:
                city = '  '.join(x for x in (card.get('zh'),card.get('en'),card.get('seal')) if x)
                cue(mid,b,'\n'.join(x for x in (txt, city) if x))
                out.writerow(['Reveal' if eng else '落款',mid,b,b-mid,timestamp(mid,fps),timestamp(b,fps),'Overlay on final shot' if eng else '同一末镜叠字',cell(city)])
        if p.get('music'):
            m=p['music']
            out.writerow(['Music' if eng else '音乐',0,p['frames'],'','','','Offset in seconds' if eng else '起点秒',m.get('offset',0),'','','','',
                          cell(m['file']),'','',cell(m.get('source','')),cell(m.get('rights',''))])
    if cues:
        (dest/'captions.srt').write_text(''.join(cues), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description='城市圆弧短片 · 分镜、样张和逐帧输出 / City Arc Film · Plan, review and render')
    sub = parser.add_subparsers(dest='command', required=True)
    new = sub.add_parser('new', help='创建全新项目和选题表 / Create a new project and shot list')
    new.add_argument('folder', type=Path)
    group = new.add_mutually_exclusive_group(required=True)
    group.add_argument('--city')
    group.add_argument('--example', action='store_true', help='使用茂名原始时间点和文字，不附素材 / Maoming timing and text, no images')
    new.add_argument('--lang', choices=('zh','en'), default='zh', help='选题和表格语言 / Planning language')
    new.add_argument('--count', type=int, default=39)
    new.add_argument('--fps', type=int, default=30)
    new.add_argument('--seconds', type=float, default=20)
    for name, desc in [('plan','刷新分镜表和字幕 / Export shot list and captions'), ('review','出分镜总览 / Preview storyboards'), ('build','出成片及总览 / Render video and overview')]:
        p = sub.add_parser(name, help=desc)
        p.add_argument('manifest', type=Path)
        p.add_argument('--lang', choices=('zh','en'), help='本次导出表格语言 / Export language')
        p.add_argument('--out', type=Path, required=True, help='新目录，保护已有文件 / New output folder')
        p.add_argument('--slow', action='store_true', help='前面每镜 2 秒，末镜 4 秒，静音 / Silent 2s shots with 4s finale')
        if name != 'plan':
            p.add_argument('--size', default='1920x1080')
            p.add_argument('--font', help='中文字体路径 / Font file path')
    args = parser.parse_args()
    if args.command == 'new':
        create(args)
        return
    project = timed(json.loads(args.manifest.read_text(encoding='utf-8-sig')), args.slow)
    if args.lang:
        project['lang'] = args.lang
    if args.command != 'plan':
        from video import render
        render(project, args, ranges)
    else:
        args.out.mkdir(parents=True, exist_ok=False)
    write_plan(project, args.out)
    print(args.out)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, RuntimeError, ImportError, OverflowError) as err:
        sys.exit(f'未完成 / Could not finish — {err}')
