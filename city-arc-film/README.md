# 城市圆弧短片 · City Arc Film

**中文** · [English](README.en.md)　｜　[下载双语技能包](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/downloads/city-arc-film.zip) · [看 20 秒成片](#film) · [案例目录](https://github.com/vigo472687/AIGC_Skills)

**一块油页岩、一簸箕米食和一颗煎堆，怎么剪进同一条片子？**

| 01 · 油页岩 | 18 · 簸箕炊 | 38 · 煎堆 |
| --- | --- | --- |
| ![侧光勾出油页岩的上缘](media/shale.jpg) | ![簸箕边缘围住米粉，油和芝麻正落下](media/sesame.jpg) | ![金黄色的煎堆占满前景](media/golden-crust.jpg) |

把视线留在画面中央。第一镜看石头的层理，中间看竹篾的边，最后看煎堆的金黄外壳。每次剪切，眼睛都能在差不多的位置找到下一道弧。

我把《茂名的圆弧》九版试做里最常用的步骤整理成了这个 Skill。你给一座城和几个想拍的细节，助手会帮你选题、试构图、排时间轴，用准备好的素材输出 MP4。**不用学剪辑软件。**

## 先用一句话试试

在 Codex 里发送这句安装请求，或下载上方 ZIP，解压后把整个 `city-arc-film` 文件夹交给助手安装。

> 请从 https://github.com/vigo472687/AIGC_Skills/tree/main/city-arc-film 安装 city-arc-film 技能。

在新对话里输入一条创作要求。第一次建议只看三张图。

> 用 $city-arc-film 做《泉州的圆弧》。先给我三张 16∶9 无字分镜。第一张是红砖古厝的屋脊，第二张是面线糊的碗沿，第三张是海上落日。把三张图的弧顶放在同一高度，房柱要直。先给我并排看效果。

看完试镜，可以像导演一样只改一处。

> 保留第一张和第三张。第二张再靠近一点，让碗里的配料占满弧内，弧外还能隐约看出早餐店。改好后扩成 12 镜、15 秒，输出带字幕和无字两版。

## 跟着茂名做一次

### 01　先让矿坑变成湖

| 第 04 镜 · 昔日矿坑 | 第 05 镜 · 今日好心湖 |
| --- | --- |
| ![矿坑两侧的阶地环抱中央](examples/maoming/01.jpg) | ![绿岸沿同一位置围住湖面](examples/maoming/02.jpg) |

先在两张图里认出山脊的最高点，再盯住左右两边的坡。把这三个位置对齐，直接切过去。灰褐色的坑底换成蓝绿色的水，观众就能看懂这里发生过什么。两张图都是 **AI 场景复原**，用于说明构图和变化。

### 02　让主体自己长出弧线

![三镜对弧检查图，虚线仅用于比较山脊和画中金日的高度](media/alignment.jpg)

我会先把弧顶放在画面从上往下约 **43%** 的位置，两边降到约 **71%**。蓝绿色虚线只出现在检查图里。看第三张，金日稍高一点，恰好给城名腾出位置。

- **弧内放信息。** 遮住上半幅，仍要认得出这是一座矿坑、一桌年例饭，还是一片晒干的化橘红。
- **弧外留环境。** 山后保留薄雾，菜后保留店里的灯。中央近、两侧远，画面自然就有了纵深。
- **建筑守住直线。** 遇到厂房左边向上反弯，先换取景和裁切。烟囱保持垂直，靠楼群的高低和远近接出弧形。

### 03　每镜只选一个最值得看的动作

| 场面 | 动什么 | 稳住什么 |
| --- | --- | --- |
| 老百货入夜 | 暗窗、招牌和反光依次亮起 | 门窗、招牌字形 |
| 年例饭桌 | 转盘带着菜肴转过一小段 | 桌沿和宾客 |
| 冼太庙 | 一缕薄烟在逆光里散开 | 匾额、屋脊，香枝留在画外 |
| 中国第一滩 | 白浪推上空滩，退去留下湿沙 | 地平线 |

脚本可以直接做静帧推拉、横移和同机位亮灯。浪花、转盘和摩天轮等局部运动，需要先拍好或单独做成动态片段。生图能力取决于助手能调用的工具，已有照片和视频也可以直接用。

### 04　把最慢的一拍留给片尾

原片 30 fps，共 600 帧，镜号从 01 开始，帧号从 0 开始。第 38 镜只停 9 帧，紧接着是全片最长的一镜。

| 时间 | 画面与声音的关系 |
| --- | --- |
| 16.13 秒 · 第 484 帧 | 煎堆表面的金色接住最后一串快拍。 |
| 16.43 秒 · 第 493 帧 | 金色变成壁画中的日轮，贵妃与杜牧的诗句出现。 |
| 17.90 秒 · 第 537 帧 | 画面继续停留，金日里显出「茂名」和「千年荔乡」小印。 |

换音乐时，重新标出重音，用相邻切点的帧号相减得到镜长。想让人看清每道菜的名字，可以附一条慢看版。原片前 38 镜各两秒，末镜四秒，合计 80 秒。

## 自带三镜练习

下载包带三张无字样图和一份 [film.json](examples/maoming/film.json)。可以直接把下面这句话交给助手。

> 用 $city-arc-film 跑自带的茂名练习。请在工作区生成对弧检查图、6 秒带字幕 MP4 和无字 MP4，检查中文有没有缺字。

<details>
<summary>自己运行脚本</summary>

在技能目录中使用 Python 3.10 或更新版本。建议使用独立环境。中文排字需要可显示中文的字体。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/arcfilm.py review examples/maoming/film.json --out build/review
python3 scripts/arcfilm.py build examples/maoming/film.json --size 1280x720 --out build/demo
```

打开 `build/review/alignment.jpg` 检查构图，打开 `build/demo/subtitled.mp4` 看结果。每次运行用新的输出目录。新城市和原版 39 镜时间表分别这样创建。

```sh
python3 scripts/arcfilm.py new quanzhou --city 泉州 --seconds 15 --count 12
python3 scripts/arcfilm.py new maoming-study --example
```

新项目要自行准备图片和片段。39 镜模板提供切点和字幕，三镜练习提供现成画面。配乐需要单独指定授权音轨，默认静音。

</details>

[构图、提示词与动效](references/direction.md) · [参数与环境配置](references/production.md) · [39 镜原始分镜表](references/maoming.csv) · [技能指令](SKILL.md)

<a id="film"></a>

## 成片 · 《茂名的圆弧》

**第九版　/　20 秒　/　39 镜　/　1920×1080　/　30 fps　/　原声**

片中包含实拍、AI 辅助绘画、场景复原和动态合成。片尾借杜牧诗意演绎，贡荔产地不作历史认定。第 21 镜改编自 13zmlin1 的《晏镜岭》，改编部分沿用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。[逐镜署名与音轨来源](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/maoming/CREDITS.md)

[![点击打开《茂名的圆弧》20 秒原声成片](media/maoming.jpg)](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/maoming/maoming.mp4)

[▶ 打开或下载原声 MP4](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/maoming/maoming.mp4)　·　[双语 SRT 字幕](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/maoming/maoming.srt)
