---
name: github-xhs-weekly
description: 为你的小红书账号制作或修改每期 GitHub Trending 周榜前十的小红书六页图文、配文与核查资料。适用于“和上周一样做周榜”“跑本周 GitHub 周报”等请求。定时任务只交本地草稿。
---

# GitHub 周榜 · 小红书

从项目根目录执行。这里是 workflows/github-xhs-weekly，脚本使用 Mac 上的 python3、Pillow、冬青黑体和 Avenir Next。每期只做一套已定版莫兰迪图组。定时运行时不操作小红书，不上传、不改线上草稿、不发布。上次同意发布只对上期有效。

## 取榜和建档

用纽约当地日期的 ISO 年周建 work/weekly/YYYY-Www 文件夹。先看本周文件及最近一次成稿。已有 release 时直接给成品链接，已有 snapshot.json 时接着做，不重复取榜。如果用户要求修订，复制 ranking.json、snapshot.json、draft.json 到同周 -v2、-v3 等新目录，沿用原快照。若明确要求刷新排名才重新取榜。首个参照为 work/issue05，不改历史文件。

打开 https://github.com/trending?since=weekly 核实 Repositories、Spoken Language Any、Language Any、This week。优先用实时页面，搜索缓存可能过时。逐行记录前十，不按涨星重新排序，不过滤重榜或补位。用页面原值写 ranking.json，内容是十行组成的 JSON 数组，每行依次为 ["owner/repo",周内涨星整数,总星整数]。核对仓库名、周内数与总数后立即运行下列命令，DIR 换成本期目录。

```sh
python3 workflows/github-xhs-weekly/scripts/weekly.py start DIR
```

脚本生成带纽约时间的 snapshot.json 和待填的 draft.json。若榜单或关键资料无法访问，先尝试同一官方来源的可用访问方式。仍受阻就说明具体页面、已见范围、进度与待补内容，保留已完成的部分，询问用户后再换榜或缩减。不要用旧榜冒充新榜。

## 研究与写作

逐个打开十个仓库的 README，核对官方文档、示例、发布记录或源码。可用 GitHub 连接器批量读取公开文件。优先查作者背景、谁会用、具体输入和结果、与现有方案差别、实际限制。选至少三个不同场景追一遍官方示例，给出能复核的新细节。数字要保留项目方、机型、版本或测试口径，不把官方示例写成亲测。对比上期，重榜项目换一个经核实的例子。不要猜涨星原因。

照 work/issue05/projects.json 的语气填 draft.json。封面 deck 写本期看点，title 在 20 字内，intro 用具体事实开场。各项目保留 owner，name 用项目惯用名，cover_line 一行讲亮点，hook 一行写读者关心的问题或事实。body 和 note 各最多两行，可以用换行控制断句，前者写场景，后者写具体短评或有用的限制。flow 填左右两个短语。icon 可用 1 组件、2 分支、3 演示、4 光标、5 文档、6 电脑、7 图表、8 人物、9 对话、10 清单。caption 写一两句，脚本自动加 1 至 10、项目名、评论区结尾、三个话题。sources 填实际读到的 HTTPS 原始链接数组，evidence 写清证据、条件与未核实之处。

面向对工具感兴趣的中文读者。用一件他们做过的事解释用途，不写安装教程、不虚构账号主的体验，不用「十个项目，一眼看懂」「本周重磅」「我最想知道」这类套话。照原榜保留 10 个项目，即便本周平淡也不硬夸。

## 出图和交付

```sh
python3 workflows/github-xhs-weekly/scripts/weekly.py build DIR
```

失败时根据错误修正文案再编译。打开 release/contact_sheet.png、phone_cover.png、phone_inner.png 检查居中、断行、项目与星数、对比度和手机可读性。复核正文与图组一致，确认 6 张 1080×1440 PNG，来源与榜单一致。向用户先给整组预览、六图 ZIP、PDF、可复制的标题正文和核查来源链接，注明查看时间和重要限制。到这里停下等本期确认。

仅在用户另外明确同意发布本期后，核对你的账号主页和笔记管理中是否已有该期。按本期 release/upload_日期 的文件名顺序上传六张图片，填写发布文案.txt，三个话题选正式词条，核对无关活动、可见范围、图序和内容。提交一次，若结果不明先查管理页，避免重复提交。核对发布回执和审核状态，在本期目录另记发布记录，审核中不能声称已公开。
