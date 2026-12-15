# Example issue in English: GitHub weekly, 2026-12-14

This is an English translation of one issue that the workflow produced. The ranking was read from [GitHub Trending (This week)](https://github.com/trending?since=weekly) on 2026-12-14 at 18:58 New York time. **It was made as an example and was not posted.**

On Xiaohongshu, a post is a set of images that readers swipe through, plus a title and a caption. This issue has 6 images: a cover with the whole top 10, then 5 pages with 2 projects each.

![All six images of the example issue, in English](release-en/contact_sheet.png)

The images above are an English version drawn with the same layout. The real post is in Chinese: [Chinese images](release/contact_sheet.png).

## Title

This week on GitHub: running big AI models at home is everywhere

## Cover subtitle

Four projects are about running large models on your own computer

## Caption

In this week's GitHub top 10, four projects do the same thing: get large AI models running on your own computer. There is also a plugin that saves context, a chatbot platform and a world news dashboard.

1. **Magnitude** | An open source inference engine that spreads a model across your graphics card, RAM and SSD, so ordinary Macs and PCs can run large models. It connects to coding agents such as Codex and Claude Code in one click.
2. **Context Mode** | A local plugin for 11 coding agents. It keeps tool output in an index on your machine and only passes the agent the part it needs.
3. **LangBot** | An open source chatbot platform that puts AI assistants into chat apps, to answer questions, look after group chats and run scheduled workflows.
4. **icm-architect** | An Agent Skill that turns a process you describe, or a folder you already have, into a workspace an AI agent can read step by step.
5. **Decepticon** | An autonomous penetration-testing agent for red teams, which starts its whole toolset on your machine with Docker. Only for security testing you are authorized to do.
6. **Basalt** | A local inference engine made only for NVIDIA Blackwell graphics cards. What doesn't fit in video memory goes into RAM.
7. **World Monitor** | An open source world-situation dashboard you can use on the web, on desktop, in a terminal or through MCP, with news, conflicts and markets in one place.
8. **Orca** | An open source IDE for managing several AI coding agents. You can hand out tasks from Slack or your phone, and it runs on your own subscriptions.
9. **Strata** | An inference engine for ordinary computers: one-click install, then pick the model pack that fits your graphics memory.
10. **Locally Uncensored** | A local AI desktop app with chat, image and video generation and a coding agent in one window. No terminal or Docker needed.

The images follow the original GitHub Trending order, and the number on the right is the stars gained this week. If a project isn't clear, ask in the comments.

#GitHubWeekly #OpenSource #AITools

## One project card, translated

Each project card has the same parts. Here is project 1 from image 2, as it reads in the Chinese post:

| Part | Text on the card |
| --- | --- |
| Name and stars | Magnitude · magnitudedev/magnitude · +8,800 |
| Hook | Not enough video memory, but you want to run a large model on your own computer? |
| Use case | Most large models are sparse MoE, and each word uses only about 5% of the experts. Magnitude splits the model across video memory, RAM and SSD. |
| Example flow | Download a GGUF model → Tunes itself on your machine |
| Note | Works with Apple chips, graphics cards from each maker, or just a CPU. Video memory must at least hold the experts in use. |

The facts on every card come from the project's own README. The sources and what could not be checked are listed in [核查来源.md](release/核查来源.md).
