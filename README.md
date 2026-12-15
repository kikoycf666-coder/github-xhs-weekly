<p align="right">
  <a href="README.md"><img src="assets/language-en-active.svg" alt="English" height="28"></a>
  <a href="README.zh-CN.md"><img src="assets/language-zh.svg" alt="简体中文" height="28"></a>
</p>

# GitHub Weekly for Xiaohongshu

An AI agent skill that turns each week's top 10 on [GitHub Trending](https://github.com/trending?since=weekly) into a ready-to-post issue for [Xiaohongshu](https://www.xiaohongshu.com) (RedNote), a Chinese social app where posts are swipeable image sets with a caption.

Each issue has six images, a caption and a list of the sources behind every claim. The agent writes in Chinese for readers who like trying new tools. It stops for your review and never publishes on its own.

![The six images of an example issue, in English](examples/2026-W51/release-en/contact_sheet.png)

*An example issue made from the real ranking on 2026-12-14, shown here in English. The real post is in Chinese: [see the Chinese images](examples/2026-W51/release/contact_sheet.png) and [the full caption in English](examples/2026-W51/post-en.md). It was made as an example and was not posted.*

## How it works

![Workflow: read the ranking, freeze a snapshot, research and write, build the post, human review, publish](docs/workflow-en.svg)

1. **Read the ranking.** The agent opens GitHub Trending with *This week*, and both language filters set to *Any*. It copies the top 10 in their original order, without reordering or filtering, into `ranking.json`.
2. **Freeze a snapshot.** `weekly.py start` saves the ranking with a New York timestamp, plus an empty `draft.json` to fill in.
3. **Research and write.** For each project, the agent reads the README, docs, examples or source, and writes a short card: a one-line hook, a use case, a two-step example, and a note on limits. Every card lists the links it used and what could not be checked.
4. **Build the post.** `weekly.py build` checks the text against the ranking and the layout limits, then draws six 1080 × 1440 images, a contact sheet, a PDF, the caption and the source list.
5. **Review.** The agent shows you everything and stops.
6. **Publish.** Only if you say yes to that issue, the agent uploads it in your signed-in browser. A yes for one issue doesn't carry over to the next.

## What's in this repository

| Path | What it is |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The instructions the AI agent follows (in Chinese) |
| [`scripts/weekly.py`](scripts/weekly.py) | `start` freezes the ranking, `build` checks the draft and makes the release |
| [`scripts/layout.py`](scripts/layout.py) | Draws the six pages |
| [`agents/openai.yaml`](agents/openai.yaml) | Name and default prompt for Codex-style agents |
| [`examples/2026-W51/`](examples/2026-W51/) | A full example issue: ranking, snapshot, draft, the built images, and an English version of the images |

## Use it

You need macOS, because the images use fonts that come with it (Hiragino Sans GB, Avenir Next, SF), and Python 3.9 or newer with [Pillow](https://pypi.org/project/Pillow/).

Put this folder in your project at `workflows/github-xhs-weekly`, and add it to your agent's skills. Then ask it to make this week's issue. Issues go in `work/weekly/YYYY-Www`. To run the scripts yourself:

```bash
python3 workflows/github-xhs-weekly/scripts/weekly.py start work/weekly/2026-W51
python3 workflows/github-xhs-weekly/scripts/weekly.py build work/weekly/2026-W51
```

`start` needs a `ranking.json` in that folder, with ten rows of `["owner/repo", stars this week, total stars]`.

`SKILL.md` refers to an earlier issue, `work/issue05`, as a model for the tone. That issue isn't included here, so use [the example draft](examples/2026-W51/draft.json) instead.

## Notes

- The agent writes only what it can find in a project's own materials. Numbers keep their source and test conditions, and claims are never written as the account owner's own experience.
- Scheduled runs only make a local draft. They don't open Xiaohongshu, upload or publish.
- GitHub Trending changes during the week, so every issue records the time it was read.
- The workflow makes Chinese posts. The English images in the example were drawn with the same layout to show what each page says.

## License

MIT. See [LICENSE](LICENSE).
