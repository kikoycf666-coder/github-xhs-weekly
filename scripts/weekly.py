"""Build a reviewed weekly snapshot and editorial copy into a local release bundle."""
from datetime import datetime
import argparse
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from zipfile import ZipFile, ZIP_DEFLATED
from zoneinfo import ZoneInfo
from PIL import Image
import layout

ZONE = ZoneInfo("America/New_York")
URL = "https://github.com/trending?since=weekly"
TAGS = "#GitHub周榜 #开源项目 #AI工具"
END = "图里按 GitHub Trending 周榜原顺序排，右边是周内涨星。哪个项目没讲清楚，评论区问我。"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def save_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_rows(rows):
    need(len(rows) == 10, "需要原榜前十，未满十项时不能补位")
    seen = set()
    for row in rows:
        name, weekly, total = row
        need(re.fullmatch(r'[\w.-]+/[\w.-]+', name) and name.lower() not in seen, f"仓库名无效或重复 {name}")
        seen.add(name.lower())
        need(type(total) is int and type(weekly) is int and total >= weekly >= 0, f"核对两列星数 {name}")


def start(path):
    rows = read(path)
    check_rows(rows)
    now = datetime.now(ZONE)
    directory = path.parent
    draft = directory / "draft.json"
    snapshot = directory / "snapshot.json"
    need(not any(p.exists() for p in (draft, snapshot, directory/"release")), "已有本期记录，继续编辑原稿或另建版本")
    save_json(snapshot, dict(time=now.isoformat(timespec="seconds"), url=URL, rows=rows))
    projects = [dict(owner=name, name=name.split('/')[1], cover_line="", hook="", body="", flow=["",""],
                     icon=10, note="", caption="", evidence="", sources=[]) for name, _, _ in rows]
    save_json(draft, dict(title="", intro="", deck="", projects=projects))
    print(draft)


def compile_issue(folder):
    snap = read(folder/"snapshot.json")
    issue = read(folder/"draft.json")
    rows = snap["rows"]
    check_rows(rows)
    need(snap['url'] == URL and rows == read(folder/'ranking.json'), "榜单与首次记录不一致")
    date = datetime.fromisoformat(snap["time"])
    need(date.tzinfo is not None, "快照需要时区")
    date = date.astimezone(ZONE)
    projects = issue["projects"]
    need(len(projects) == 10, "项目数应为 10")
    for k in ['title', 'intro', 'deck']:
        need(issue[k].strip(), "请填写 "+k)
    title = issue["title"]
    need(len(title) <= 20 and '\n' not in title, "标题请控制在一行 20 字内")
    need(layout.measure(issue["deck"],27) <= 566 and '\n' not in issue["deck"],"封面副标题过长")
    parts = [issue["intro"]]
    audit = [f"# GitHub Trending 周榜 · {date:%Y-%m-%d}", f"[GitHub This week]({URL}) · {date:%Y-%m-%d %H:%M %Z} · Repositories · 两项语言均为 Any。按查看时顺序记录，榜单会更新。"]
    table = ["|名次|仓库|周内涨星|总 Star|","|---:|---|---:|---:|"]
    notes = []
    for i, (p, (owner, weekly, total)) in enumerate(zip(projects,rows),1):
        need(p['owner']==owner, f"第 {i} 项与原榜不一致")
        for key in ['name','cover_line','hook','body','note','caption','evidence']:
            need(p[key].strip() and (key in ['body','note','evidence'] or '\n' not in p[key]),f"{owner} 检查 {key}")
        need(1 <= p['icon'] <= 10 and len(p['flow'])==2, f"{owner} 检查图标与示例")
        for label, limit in zip(p['flow'], [339, 287]):
            need(label.strip() and '\n' not in label and layout.measure(label,32)<=limit, f"{owner} 缩短示例文字")
        need(layout.measure(p['name'],24,True,True)<=620,f"{owner} 请用简短项目显示名")
        for field in ['body','note']:
            lines = layout.wrap(p[field],878,31)
            need(len(lines)<=2 and all(layout.measure(line,31)<=888 for line in lines), f"{owner} 缩短 {field}")
        sources = p['sources']
        need(isinstance(sources,list) and sources and all(urlsplit(u).scheme=='https' and urlsplit(u).hostname for u in sources), f"{owner} 补充原始来源")
        p.update(n=i,weekly=f"+{weekly:,}",total=f"{total:,}",tint=layout.P[['pale_blue','mint','pale_orange'][(i-1)%3]])
        parts.append(f"{i}. {p['name']}｜{p['caption']}")
        table.append(f"|{i}|[{owner}](https://github.com/{owner})|{p['weekly']}|{p['total']}|")
        links = ' · '.join(f"[资料 {j}]({u})" for j,u in enumerate(sources,1))
        notes.extend([f"## {i}. {p['name']}",links,p['evidence']])
    body = '\n\n'.join(parts+[END,TAGS])
    need(len(body)<=1000, f"正文含标签共 {len(body)} 字，请精简")
    copy = title+'\n\n'+body+'\n'
    audit.extend(['\n'.join(table), *notes])
    return date, projects, issue['deck'], copy, '\n\n'.join(audit)+'\n'


def build(folder):
    date, projects, deck, copy, audit = compile_issue(folder)
    result = folder/'release'
    need(not result.exists(), "成品目录已存在。改稿请复制三份 JSON 到同周新版本目录")
    with TemporaryDirectory(dir=folder) as tmp:
        out = Path(tmp)
        main = out/f'upload_{date:%Y%m%d}'
        main.mkdir()
        layout.cover(projects,date,deck,main)
        layout.pairs(projects,main)
        paths=[]
        for f in sorted(main.glob('*.png')):
            paths.append(f.rename(main/(f'{date:%Y%m%d}_'+f.name)))
        need(len(paths)==6,'应输出六页')
        sheet=Image.new("RGB",(1140,1020),layout.P['paper'])
        images=[]
        with ZipFile(out/'six_images.zip','w',ZIP_DEFLATED) as archive:
            for i,f in enumerate(paths):
                with Image.open(f) as im:
                    need(im.size==(1080,1440),'页面尺寸错误')
                    images.append(im.convert("RGB"))
                    phone=im.resize((360,480),Image.Resampling.LANCZOS)
                    sheet.paste(phone,(15+(i%3)*375,20+(i//3)*500))
                    if i<2:
                        phone.save(out/('phone_cover.png' if not i else 'phone_inner.png'))
                archive.write(f,f.name)
        with ZipFile(out/'six_images.zip') as archive:
            need(archive.testzip() is None and len(archive.namelist())==6,"图片包校验失败")
        sheet.save(out/'contact_sheet.png')
        images[0].save(out/'carousel.pdf',save_all=True,append_images=images[1:])
        (out/'发布文案.txt').write_text(copy,encoding='utf-8')
        (out/'核查来源.md').write_text(audit,encoding='utf-8')
        save_json(out/'projects.json',projects)
        out.rename(result)
    print(result.resolve())


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['start','build'])
    parser.add_argument('folder',type=Path)
    args=parser.parse_args()
    if args.action=='start':
        start(args.folder/'ranking.json')
    else:
        build(args.folder)
