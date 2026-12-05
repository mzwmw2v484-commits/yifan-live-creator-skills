---
name: yifan-cover-studio
display_name: 伊凡切片封面与发布
version: "1.0.2"
tags: ["大冰的小屋"]
author: 伊凡
display_name_zh: 伊凡切片封面与发布
description_zh: "从现场静帧和实唱歌词制作三种比例的封面，准备标题、简介和相关话题。　标签：#大冰的小屋#"
display_name_en: Yifan Cover Studio
description_en: Design portrait and landscape covers and prepare publishing materials for live music clips.
description: 大冰的小屋系列。伊凡的切片封面与双平台发布素材。收到“按我的风格做封面”“歌词放进封面”“做横竖版”“填好发布信息给我看”时使用。可单独处理已有成片，也接收伊凡直播切片的定稿正文。
---

# 伊凡的切片封面与发布素材

先确认作品、可见人物及实际说唱内容。用户给了链接让截图时，截取原帖可核对的封面并保留来源。用户让设计新封面时，从本条视频里挑人物清楚、光线好、动作成立的一帧。两种任务分别交付。

1. 在本包目录运行 `scripts/publisher.py inspect`。核对显示尺寸、旋转、实际画幅、候选帧和已校对字幕。给每段引用记原片时间和说话人。歌名、原唱、现场演唱人分开填写。
2. 连麦优先用暖纸底、砖红重点字、真实人像，标题抓住这段对话的转折，封面写入双方署名原话或单人金句。演唱优先保留现场肤色与光色，在干净的暗部排歌名、核实的演出信息与本段实际唱出的歌词。长短句要有主次。用[三画幅生成器](references/三画幅.md)出首版，再看缩略图调整焦点和字数。
3. 用户点名已有版式时优先用该版式。暖场手写用暖白毛笔歌名、紧贴的落款；《袖手旁观》样张落款选“齐秦”，属于原唱。橙蓝演出海报要在人物身上体现暖主光和冷轮廓光。春山水墨保留山野留白。按[包内版式说明](references/cover.md)出图，横、竖及平台封面分别调版；每版都补齐本条要求的引文。
4. 单独出 3:4 平台封面、9:16 和 16:9。交给剪辑时按成片显示比例提供片头图。构图、行宽和字号逐版复查，手机宽度下歌名、落款和引文都能读清。用户说“到封面停”就交小样供挑选。
5. 做发布包时用[发布计划及文案手册](references/发布计划及文案手册.md)。弹唱文案用用户喜欢的轻声问候，写入完整《歌名》和核实的原唱，按需添一句现场感受。两站各选五个与作品直接有关的话题，小屋系列把 #大冰小屋# 计入五个。连麦写原话和回应，保留发言归属。不要把小屋歌手写成原唱。
6. 运行包内工具的 prepare 生成基础包。若使用另外排版的定稿图，以定稿替换各站封面，按原包字段重算 cover_sha256。片头合成后用终版 MP4 重新 inspect、prepare，复用同一组定稿图并重新绑定哈希；打开包内实际引用的文件核验。试做用 --no-open；用户要求上传填表时按[自动填表说明](references/auto-fill.md)操作。上传适配原视频显示比例，用平台原生话题并核对封面裁切、标题与正文。分别截两站填好的实际编辑页，停在最终发布前。未登录或只能本地预演时如实标明截图类型。


## 安装与依赖

标签　#大冰的小屋#

三画幅工具使用 Python 3 与 Pillow，已内置示例用字的 OFL 字库，其他字形回退到系统中文字体；也可通过计划的 font 指定字体。视频抽帧需 FFmpeg 与 ffprobe。发布界面自动填写另需 Chrome 和 Node.js。

## 安装后试跑

从本目录运行下列命令，示例视频、静帧、计划和预设均随包提供。完整字段见[发布计划](references/plan.md)和[三画幅说明](references/三画幅.md)。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/covers.py examples/三画幅计划.json output/三画幅
python3 scripts/publisher.py inspect --video examples/封面练习.mp4 --out output/发布包
python3 scripts/publisher.py prepare --video examples/封面练习.mp4 --plan examples/练习发布计划.json --out output/发布包 --no-open
```
