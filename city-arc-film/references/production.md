# 本地制作说明

[English](production.en.md) · [中文图文指南](../README.md)

初次使用可先从技能目录执行下方命令。示例自带三张图片，输出六秒短片。环境依赖见后文。

```sh
python3 scripts/arcfilm.py review examples/maoming/film.json --out build/review
python3 scripts/arcfilm.py build examples/maoming/film.json --size 1280x720 --out build/demo
```

新建项目默认使用中文选题和表头，加 `--lang en` 切到英文。已有项目在导出时也可使用 `--lang zh` 或 `--lang en` 临时切换表格语言。字幕跟随 JSON 里的原文。

以下步骤由执行技能的助手完成。用户只需描述城市、题材和期望效果。项目放在工作区，每个版本用新目录，素材和成片留在项目内。脚本不会联网找图、调用生图服务、分析音乐节拍或发布内容。

## 建一个项目

将下列示例中的 `scripts/arcfilm.py` 解析为当前技能文件夹内的实际路径，在工作区调用。Python 3.10 或更高版本可直接运行 `new` 和 `plan`。用 PowerShell 时可将 `python3` 换为 `py -3`。路径含空格要加引号。

```sh
python3 scripts/arcfilm.py new quanzhou --city 泉州 --seconds 15 --count 12 --fps 30
python3 scripts/arcfilm.py new maoming-study --example
```

两个命令是独立选项。前者生成新城市的选题位置、空白字幕和时间分配。后者读取原项目逐镜表，提供 39 镜示范、诗句和落款。两者均生成 `film.json`、`shots.csv` 与空的 `media/`。原图、音乐、字体和第三方视频需另备。示例里的网址用于追溯文字依据，素材授权另记。

把用户偏好和已选素材落实到 `film.json`。这是唯一需要维护的时间表。CSV 与 SRT 由它导出。每次调整时以改后的 JSON 为准。

| 字段 | 如何填写 |
|---|---|
| `city`、`fps`、`frames` | 城名、整数帧率、总帧数。各镜正整数帧之和必须等于总数。第一帧编号 0，出点不包含在该镜内。 |
| `shots` | 数组顺序即剪辑顺序。增删镜头时一并调整帧数与片尾位置。文件名可以保持不变。 |
| `role`、`direction` | 选题和构图、衔接、动作说明。初始选题按茂名的节奏取样，重新写成本地的故事。 |
| `file`、`frames` | 相对 JSON 的图片或短视频路径，及该镜帧数。推荐先做成目标比例。图片使用 PNG / JPEG，视频使用 MP4 / MOV 等。自动居中等比填满并裁掉溢出部分，关键物件被切掉时重新构图。 |
| `zh`、`en`、`credit` | 主行中文、可选英文、可选署名。可用 JSON 的换行符 `\n` 显式分行。无文字字段留空。 |
| `pos`、`tone`、`max_width` | 首行文字中心 [横向占比, 纵向占比]，默认 [0.5, 0.21]。色调 `auto`、`light` 浅字或 `dark` 深字。文字宽度上限默认 0.88，注意避开建筑尖顶和人物。 |
| `motion` | 静帧用 `hold` 定机位、`push` 推近、`pull` 拉远、`left` 或 `right` 横移。自动依据时长限制幅度。视频直接按时间取帧，沿用片内运动。 |
| `lit_file` | 可选，与静帧对齐的亮灯后图片。脚本在此镜约 24% 至 63% 之间渐变。底图和亮图只应有光线差异。 |
| `slow_file` | 可选，慢看版专用长镜头。素材准备阶段先把要用的片段起点裁准。 |
| `fact`、`source`、`rights`、`ai` | 字幕出处、画面作者或来源与文件、许可与署名要求、生成或修图范围。多来源在同一字段列明。存在待核实项就标明仅供审看。 |
| `reveal` | 末镜城名叠加。用 `after` 指定距末镜开始多少帧，须大于 0 且小于末镜时长。另填 `zh`、`en`、`seal`、`pos`、`tone`。1 至 4 字短印贴在城名旁。无落款设为 `null`。 |
| `arc` | 可选顶层字段，例如 `[0.43, 0.71]` 是检查图上弧顶与两侧的画高占比。仅绘制检查线，构图在准备素材时完成。 |
| `music` | 默认 `null`。已有许可的配乐可按下方例子填写，`offset` 是从声源开头跳过的秒数。 |

实际填写镜头时，可按这个例子替换 `shots` 中的一项，并把帧数改成该镜原定长度。

```json
{
  "role": "老店开灯",
  "frames": 30,
  "file": "media/03.png",
  "lit_file": "media/03-lit.png",
  "zh": "老百货·入夜亮灯",
  "en": "The old store lights up",
  "pos": [0.5, 0.19],
  "tone": "light",
  "motion": "hold",
  "direction": "中央招牌最高，两翼退远。暖窗灯亮起时切至下一镜。",
  "fact": "画面可见的动作",
  "source": "项目自摄，原片 03",
  "rights": "仅供内部演示",
  "ai": "同机位亮灯图为模拟效果"
}
```

`music` 对象示意如下。根据真实授权填写，不要复制示例当作已获许可。

```json
{
  "file": "media/music.wav",
  "offset": 0.25,
  "source": "曲名和作者",
  "rights": "实际许可记录及范围",
  "cleared": false
}
```

只有确认使用许可后才设 `cleared` 为 `true`。声源须覆盖偏移后的整个正片。视频片段自带的声音默认舍弃。需要环境声时先按时间轴混成独立音轨。更换音乐要实际听取节拍，脚本按录入的帧数切镜。

## 生成审看图和成片

先检查当前 Python 能否导入 Pillow，系统是否有支持 libx264 的 FFmpeg。渲染器先用 `FFMPEG` 环境变量指定的可执行文件，其次找系统命令，再尝试 `imageio-ffmpeg`。缺依赖时由助手在项目内使用隔离环境，已有合适运行环境可跳过。

```sh
python3 -m venv .arc-env
.arc-env/bin/python -m pip install "Pillow>=10" "imageio-ffmpeg>=0.5"
```

建了隔离环境时，以下的 `python3` 换成 `.arc-env/bin/python`，Windows 用 `.arc-env/Scripts/python.exe`。渲染需可显示中文的字体，脚本会找常见系统字体，也可用 `--font "字体文件路径"`。检查生僻地名是否出现方框。每个 `--out` 应是尚未使用的新目录。

```sh
python3 scripts/arcfilm.py plan quanzhou/film.json --out quanzhou/plan-v2
python3 scripts/arcfilm.py review quanzhou/film.json --out quanzhou/review-v1
python3 scripts/arcfilm.py build quanzhou/film.json --size 960x540 --out quanzhou/preview-v1
python3 scripts/arcfilm.py build quanzhou/film.json --out quanzhou/final-v1
python3 scripts/arcfilm.py build quanzhou/film.json --slow --out quanzhou/slow-v1
```

- `plan` 仅校验时间，刷新 `shots.csv` 和有内容的 `captions.srt`，可以缺图。
- `review` 输出带字幕分镜 `frames/`、总览 `overview.jpg` 和单独带虚线的 `alignment.jpg`。视频取首帧，照片取运动中段，末镜预览显示完整落款。只看三张时用三镜临时项目，或另存 JSON 只保留三镜并同步合计帧数，没选片尾就把 `reveal` 设为 `null`。
- `build` 默认输出 1920×1080，H.264 / yuv420p。生成无字无声 `clean.mp4`、带字幕无声 `subtitled.mp4`、总览、表格和有内容的 SRT。配乐确认后再生成带字幕和 AAC 音轨的 `film.mp4`。所有片段从头取指定帧数。时长不足会报出对应文件。要做竖版正片，先按竖屏重排素材和文字，再用 `--size 1080x1920`。
- `--slow` 前面每镜 2 秒，末镜 4 秒，重新计算静帧运动和片尾显示时间，关闭音乐。39 镜即 80 秒。动态镜头优先提供 `slow_file`，否则按已有帧重新取样，短片段可能重复帧。
- 视觉素材没有来源或许可时脚本会提示，字段仍须人工复核。脚本没有代替美术设计、事实校对、视觉验收和许可判断。单独制作封面，按用户需求交付。

核验文件时，用可用的媒体信息工具读取视频的帧率、宽高、帧数与音轨数。再看切点前后、叠字第一帧和最后一帧。若听到配乐起拍偏移，先核对声源起点和帧率，再调整入点。不要通过反复变速迁就模板。
