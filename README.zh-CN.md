<p align="right">
  <a href="README.md"><img src="assets/language-en.svg" alt="English" height="28"></a>
  <a href="README.zh-CN.md"><img src="assets/language-zh-active.svg" alt="简体中文" height="28"></a>
</p>

# GitHub 周榜 · 小红书

一个 AI 助手 Skill：把每周 [GitHub Trending](https://github.com/trending?since=weekly) 前十做成一期可以直接发的小红书图文。

每期包括六张图、配文，以及每条内容依据的来源清单。文案写给对工具感兴趣的中文读者。做完会停下来等你确认，不会自己发布。

![示例一期的六张图](examples/2026-W51/release/contact_sheet.png)

*示例：用 2026-12-14 的真实周榜做的一期，只是示例，没有发布。另有[英文版图片](examples/2026-W51/release-en/contact_sheet.png)和[英文配文](examples/2026-W51/post-en.md)。*

## 流程

![流程：取榜、固定快照、研究和写稿、出图、人工确认、发布](docs/workflow-zh.svg)

1. **取榜。** AI 助手打开 GitHub Trending，选 *This week*，两个语言筛选都是 *Any*。照原顺序记录前十，不重新排序、不过滤，写进 `ranking.json`。
2. **固定快照。** `weekly.py start` 保存带纽约时间的榜单，并生成待填的 `draft.json`。
3. **研究和写稿。** 逐个阅读项目的 README、文档、示例或源码，每个项目写一张卡片：一句提问、使用场景、两步示例和限制说明。每张卡片都列出用到的链接和没能核实的地方。
4. **出图。** `weekly.py build` 对照榜单和版面限制检查文案，然后生成六张 1080 × 1440 的图、预览总图、PDF、配文和来源清单。
5. **确认。** AI 助手把成品全部给你看，然后停下。
6. **发布。** 只有你明确同意这一期后，才会在已登录的浏览器里上传。上一期的同意不适用于下一期。

## 仓库内容

| 路径 | 内容 |
| --- | --- |
| [`SKILL.md`](SKILL.md) | AI 助手遵循的说明 |
| [`scripts/weekly.py`](scripts/weekly.py) | `start` 固定榜单，`build` 检查稿件并生成成品 |
| [`scripts/layout.py`](scripts/layout.py) | 绘制六页图片 |
| [`agents/openai.yaml`](agents/openai.yaml) | Codex 类助手用的名称和默认提示 |
| [`examples/2026-W51/`](examples/2026-W51/) | 完整的示例一期：榜单、快照、稿件、生成的图片，以及英文版图片 |

## 使用方法

需要 macOS，因为图片用的是系统自带字体（冬青黑体、Avenir Next、SF），还需要 Python 3.9 以上和 [Pillow](https://pypi.org/project/Pillow/)。

把这个文件夹放到项目里的 `workflows/github-xhs-weekly`，并加入 AI 助手的 Skill，然后让它做本周周榜就行。每期放在 `work/weekly/YYYY-Www`。也可以自己运行脚本：

```bash
python3 workflows/github-xhs-weekly/scripts/weekly.py start work/weekly/2026-W51
python3 workflows/github-xhs-weekly/scripts/weekly.py build work/weekly/2026-W51
```

运行 `start` 前，文件夹里要有 `ranking.json`，内容是十行 `["owner/repo", 周内涨星, 总星数]`。

`SKILL.md` 把之前的一期 `work/issue05` 当作语气参照，这一期没有放进仓库，可以改用[示例稿件](examples/2026-W51/draft.json)。

## 说明

- 只写项目自己的资料里能找到的内容。数字保留来源和测试条件，不把项目方的说法写成账号主的亲身体验。
- 定时运行只生成本地草稿，不打开小红书、不上传、不发布。
- GitHub Trending 一周内会变化，所以每期都记录了查看时间。
- 这套流程做的是中文帖子。示例里的英文版图片用同一套版式画出，方便看懂每一页写了什么。

## 许可证

MIT，见 [LICENSE](LICENSE)。
