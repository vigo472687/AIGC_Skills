# AIGC Skills

**中文** · [English](README.en.md)

我是 [Vigo](https://github.com/vigo472687)。这里收录了我在创作中用到的 AI 技能。挑一个你想试的案例，换成自己的素材和想法，就能开始。

## 案例目录

### 01 · 《茂名的圆弧》 · `city-arc-film`

[<img src="showcase/maoming/lychee.jpg" width="420" alt="《茂名的圆弧》第 17 镜，带着露珠的高州鲜荔">](city-arc-film/README.md#film)

*第 17 镜 · 高州鲜荔。留意果肉上缘的弧线。*

怎样把油页岩、荔枝和煎堆剪进同一支 20 秒短片？让不同画面里的弧线落在相近的位置，切换镜头时，观众的目光就能顺着轮廓走。

[图文教程](city-arc-film/README.md) · [看成片](city-arc-film/README.md#film) · [下载技能](downloads/city-arc-film.zip)

### 02 · 智能视觉提示词导演 · `visual-prompt-director`

同一句“女孩强忍泪水，笑着告别”，写成一张图和一段视频，眼神该怎么处理？这个技能能写文生图、文生视频和图生视频提示词。

| 原始想法 | 改写示例（节选） |
| --- | --- |
| 女孩强忍泪水，笑着告别。 | 她看向画外右侧，嘴角轻轻扬起。下眼睑托着一线泪光，目光仍停在对方脸上。 |
| 让这张图动起来，6 秒，最后才移开视线。 | 前 2 秒保持浅笑，第 2 到 5 秒轻轻吸气，最后 1 秒垂下视线。镜头固定，只留风声。 |

[图像与视频教程](visual-prompt-director/README.md) · [19 秒通勤提示词](visual-prompt-director/examples/morning.txt) · [下载技能](downloads/visual-prompt-director.zip)

### 03 · 情境式穿搭短片导演 · `libtv-outfit-writer`

**V4.2 · 整理一次腰带，要演几秒？** 她伸手、收紧、松开，眼角才有了笑意。先看九列分镜表，再展开每一镜的独立提示词，逐秒安排动作、眼神和声音。

[10 秒风衣与旁白](libtv-outfit-writer/examples/monday.md) · [6 秒镜前表演](libtv-outfit-writer/examples/cardigan.md) · [下载 V4.2](downloads/libtv-outfit-writer.zip)

**案例一 · 《见到他之前》从穿搭照到成片**

[<img src="libtv-outfit-writer/media/five-looks.jpg" width="920" alt="《见到他之前》的五套造型，焦糖开衫、牛仔夹克与银链分别引出她的小心思">](libtv-outfit-writer/README.md#film)

*《见到他之前》· 五套穿搭的 AI 成片抽帧。第二格里，她刚发现开衫领口快挡住左耳后的蝴蝶结。*

她松开衣领，心里想「那我坐他右边好啦」。给一张穿搭照，从衣服的细节写出人物的小动作。看整套时留住脸和鞋，拍开衫时就让观众看清它怎么落回肩头。五套衣服从同一幅帘子进出，剪成一段约会前的独白。

[图文教程](libtv-outfit-writer/README.md) · [看完整成片](libtv-outfit-writer/README.md#film) · [一件开衫的三种拍法](libtv-outfit-writer/examples/cardigan.md) · [下载技能](downloads/libtv-outfit-writer.zip)

**案例二 · 《一周五种我》给已有视频重新卡点、加动效字幕**

[<img src="libtv-outfit-writer/media/week-looks.jpg" width="920" alt="《一周五种我》周一到周五的五套造型，从驼色风衣到浅粉长裙">](libtv-outfit-writer/examples/five-days.md#film)

*30 秒动效成片抽帧。每天用三个镜头讲一个小心思。留意周四那只换了边的手袋。*

她想「赢得毫不费力」，却忙着拢领口、换手拎包。提前切近，等 6 帧再让「那就——」出现。看 15 个镜头和 15 句内心话怎样跟着原来的音乐走。

[卡点与字幕教程](libtv-outfit-writer/examples/five-days.md) · [看 30 秒成片](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.mp4) · [15 镜对照图](showcase/five-days/all-shots.jpg) · [中文字幕](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.zh.srt) · [下载双案例技能包](downloads/libtv-outfit-writer.zip)

## 第一次用 Skill

Skill 是一套可以重复使用的任务说明。你告诉 AI 助手想做什么，它就能按这套方法处理你提供的内容。

1. **选一个技能。** 打开案例教程，看看它能交付什么、需要哪些素材或工具。标题里的英文名就是调用时用的技能名。
2. **安装技能。** 下载对应的 ZIP 并解压，保留包含 `SKILL.md` 的完整文件夹。以 Codex 为例，在包含该文件夹的工作区里说：“请帮我安装这个文件夹里的 Skill。”
3. **说清目标。** 安装后新开对话，按需附上素材。可以这样说：“用 $技能名，基于这些素材帮我做……，请保留……，输出为……” 把“技能名”换成上面的英文名。
4. **看结果，再调整。** 在同一对话里指出想保留什么、改动什么。需要换题材时，替换素材和目标即可。

**例如，试试智能视觉提示词导演**

> 用 $visual-prompt-director 把“雨夜，女孩在车站等人”改写成一段生图提示词。保留站台的暖光，控制在 150 字以内。

接着可以说：“只改她的眼神，让人看出她已经等了很久，其他不变。”
