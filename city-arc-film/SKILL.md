---
name: city-arc-film
description: 制作《茂名的圆弧》式城市文旅分镜、对弧检查图和卡点短片。 Create city films, storyboards and MP4 exports using natural arc match cuts across landmarks, food and local history. Use for city arc film requests or adapting the Maoming cut to another city.
---

按用户语言选择下方流程。For English requests, follow the English workflow below.

# 城市圆弧短片

让观众在相同位置接连看见不同事物的轮廓，最后认出贯穿全片的城市意象。比如从一块油页岩起笔，让矿脊变成湖岸、果壳切到盘沿，再让金黄煎堆接住壁画中的金日。

## 先判断这次交付到哪一步

- 用户只给城市名时，先找这座城最有辨识度的一件东西和一次变化。沿用用户指定的片名、画幅、素材、禁用项和已确认镜头。有参考视频先看关键帧和切点，有原工程先读最新分镜表。
- 缺省采用 16∶9、1920×1080、30 fps、约 20 秒。原版 39 镜适合快速认景。用户要读懂每条说明时，减少镜数、延长停留，或附慢看版。竖封面与正片画幅分别决定。
- 只要方案时给选题、时间轴和衔接。只要试镜时出实际画面和总览，止于约定范围。要成片时从试镜自查继续做到可播放 MP4。由你处理文件、依赖和渲染，用户可以全程用自然语言修改。
- 原有成片只改一镜时，保留其他镜头、总帧数、声轨起点和前后切点。先看左右各一镜。只改封面时独立出图。

## 从选题到画面

1. **找出城市独有的关系。** 用“从什么变成什么”串起前两三镜，再进入人和日常。可沿起源、今昔、生活、山海、风味与落款组织。没有海就用当地的河谷、村镇或产业。用当地名称替代泛泛的齿轮、天际线和宴席。
2. **把证据和素材分开记。** 查当地一手资料、场馆实景、传承人演示和菜品实拍。给每镜记录字幕依据、画面来源、授权范围、AI 生成或修改内容。网络可见的照片要另查使用许可。历史复原、概念场馆群和传说分别标明。年份、非遗级别或起源有疑问时，改写成能从画面看见的细节。
3. **先试三个差异大的主体。** 选一处山水或建筑、一份食物和一个片尾意象，按[构图与运动手册](references/direction.md)出无字底图。优先选获准实拍。缺图时使用可用的图像生成工具，参考真实形制创作。把主体信息放在弧顶以下，中心近、两翼远。弧外留同一场景的天空、雾或虚焦环境。禁止把整幅风景塞进圆窗、描边或硬掰建筑。
4. **接着看连续三镜。** 缩小后能看清主体，前后弧顶能接上，放大看两侧无反弯、文字和立柱无拉伸，再扩展整章。旧址与新景优先同机位硬切。特例允许屋脊、手艺人的手或工具自然突破弧形。
5. **每镜只让一件事动。** 照片可轻推、拉远、横移或定机位。海浪、转盘、木偶和摩天轮等用实拍短片或分层制作好的局部动效。让最清楚的一瞬对准切点。动效依赖素材结构，逐镜检查真实运动。
6. **把说明和落款留给排版。** 上方净空放“名称·一个细节”，下方按需求放短英文。对极短镜头优先保留名字，长说明移至慢看版或分镜表。末镜持画，先给意象或短句，再显城名。诗句标出处，典故留在文学语境。封面另做，标题严格采用用户指定文字。

## 制作与验收

- 需要时间表、试镜或成片时读[本地制作说明](references/production.md)，从技能目录调用 `scripts/arcfilm.py`，在用户工作区新建项目。新城市用 `new --city`。只需分镜表和 SRT 时，Python 标准库即可。先把实际素材准备好，再用 `review` 输出带字分镜、总览和对弧检查图，或用 `build` 直接输出成片。
- 复刻茂名节奏时用 `new --example` 查看[原版 39 镜逐帧样例](references/maoming.csv)。20 秒共 600 帧，末镜从第 493 帧开始，第 537 帧叠城名，均从 0 计。新配乐要按实际听到的重音重排。模板只提供历史切点。
- 核对前后切点、末帧、字幕起止与音画长度。以手机缩略图检查可读性，按原速检查弧顶跳动、边缘扭曲和动效穿帮。确认配乐可用于目标场景再合成。缺少可用配乐时交静音成片。
- 给用户最直接的成片或审看图链接，附需要的无字版、字幕、封面和素材记录。明确哪些是实拍、生成、复原或待核实。没有取得的素材和未做的动作如实说明，保留可替换的镜号。

可直接这样调用

> 用 $city-arc-film 做《泉州的圆弧》，从红砖屋脊切到一碗面线糊。15 秒 12 镜，先给我看三张试镜。

> 用 $city-arc-film 把这批照片做成 20 秒横屏城市短片，最后两秒出城名。给我带字幕和无字的 MP4，再做一张竖封面。

## English workflow

Respond in the user’s language. A city arc film keeps the crest of a physical silhouette in nearly the same place across cuts. The audience sees the subject change from a hillside to a plate rim to a painted sun.

1. **Set the scope.** Keep the requested city, duration, footage, exclusions and approved shots. If the request stops at storyboards, deliver real frames and an overview. For a finished film, continue through export and verification. Use a 20-second 1920×1080 timeline at 30 fps as a starting point. Use fewer shots for readable explanations. A portrait cover can accompany a landscape film.
2. **Find a local connection.** Choose an object that helped shape the city and a change visible in one place. Add local landmarks, a living tradition and a dish shown in the way it is actually served. Check dates and heritage claims against local sources. Record evidence for the text separately from the source, credit, usage rights and AI work for the image. Label reconstructions and poetic interpretations.
3. **Try three frames.** Use a landscape or building, a food detail and a closing motif. Read [Visual direction](references/direction.en.md) before choosing or generating plates. Prefer cleared photography. Keep the subject below the crest and use sky, mist or soft focus above. Match the central height first, then the shoulders. Keep straight lines straight. Reject circular windows, hard outlines and distorted structures.
4. **Direct the cut.** Match points on the same ridge for a before-and-after. Pick one readable action per shot. Use prepared clips for moving surf, a rotating wheel or a puppet performance. Keep the short caption in negative space. Let the last image settle, then add the city name. Credit quoted text. Design the cover separately.
5. **Run the tools for the user.** Read [Production](references/production.en.md). Resolve the script path from this skill and write to a fresh project in the user’s workspace. Use `new --city` with `--lang en`. To test with included media, use `examples/maoming/film.json`. The [39-shot reference](references/maoming.en.csv) includes the original timing. Re-map cuts to the actual track if it changes. Keep adjacent cuts and track offsets intact for a one-shot revision.
6. **Check the result.** Play at speed and inspect the alignment sheet, both sides of each cut, total frames, captions and audio. Use cleared audio or provide a silent version. Report what was photographed, generated or reconstructed and flag unresolved permissions. Provide direct links to the requested deliverables.

> Use $city-arc-film to make a 15-second film of Lisbon. Start with three frames matching rooftops, a custard tart and a sunset over the river.
