# 伊凡的自动直播切片

#大冰的小屋#

你好，我是伊凡。我把自己剪连麦和小屋弹唱的习惯写成了这个 Codex Skill。剪对话时，我想让第一次点进来的人也听得懂那句回答；剪弹唱时，我想把最后一下琴弦的余音也留下来。

如果你手上有一场直播录屏，可以在这里看两种剪法、下载 Skill，再把录屏交给本机的 Codex。它先帮你找片段，标出原片时间码。你选中一段后，再一起把它剪成能单独分享的视频。

[下载剪辑 Skill（ZIP）](https://github.com/mzwmw2v484-commits/yifan-live-creator-skills/releases/download/v1.0.2/yifan-live-editor-1.0.1.zip) · [查看安装方法与配套工具](../README.md#安装后第一句话怎么说)

## 连麦怎么剪

![连麦剪辑示意，从交代提问缘由到保留完整回答](../docs/images/conversation.svg)

**从一句好回答往前找。** 比如老师说「你可以再试一次」，观众得先听见对方遇到了什么。Skill 会列出候选问答和起止时间。你选好后，它剪去口误和重复，把字幕对到各自的说话人，再交一版粗剪给你试听。

## 弹唱怎么剪

![弹唱剪辑示意，从自然起唱到逐句对词，再到最后一个尾音](../docs/images/performance.svg)

**从一句唱词找到一段完整的现场。** Skill 会比较原开头、情绪起势处和高潮，按实际唱词对歌词，保留同期人声、琴声和手上的动作。你可以先用同一句歌词比较两款字幕效果，选好后再做整段，拿到可编辑的剪映草稿，需要时再导出 MP4。

## 封面怎样进片头

| 从录屏选一帧 | 用配套 Skill 做成封面 |
| :---: | :---: |
| <img src="../yifan-cover-studio/examples/舞台练习帧.jpg" width="250" alt="配套练习素材中的舞台原始画面"> | <img src="../yifan-cover-studio/examples/橙蓝演出海报.jpg" width="250" alt="同一画面加上橙蓝演出海报排版后的效果"> |

这组图用的是仓库里的练习素材。封面定稿后，剪辑 Skill 把它放到片头，连同字幕一起后移正文，再检查封面切入现场时有没有吃掉第一个字。

## 下载后，试剪你的一段录屏

把 ZIP 解压到 Codex 技能目录。完整制作需要剪映、Python 3 和 FFmpeg（含 ffprobe）。连麦流程依赖 `local-video-editing` 里的 `live-clip`，弹唱依赖 `live-song-clips`，做封面还要装[配套封面 Skill](../yifan-cover-studio/)。

准备好后，在 Codex 里附上本地录屏，直接说：

> 用 $yifan-live-editor 看这场连麦。先挑三段第一次听也能听懂的问答，标出起止时间，说说为什么值得留。我选一段，你再剪。

[阅读完整剪辑规则](SKILL.md) · [查看成片交付前会检查什么](references/交付复核.md)
