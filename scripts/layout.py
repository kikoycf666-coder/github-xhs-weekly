"""The six-page Morandi column. Draw at 2x, center numbers on their painted pixels."""
from PIL import Image, ImageDraw, ImageFont
import zipfile
from functools import lru_cache
W, H, S = 1080, 1440, 2
FONT_CJK = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_LATIN = "/System/Library/Fonts/Avenir Next.ttc"
FONT_NUM = "/System/Library/Fonts/SFNS.ttf"


P = dict(paper="#F2EEE9", white="#FFFCF8", ink="#282D32", muted="#626A6B", line="#D4D1CC", blue="#596878", orange="#A5586A", mint="#E3E7DD", pale_blue="#E5E9E9", pale_orange="#EFE1DD", strong="#8E5267", soft="#E5D5DB", highlight="#D8AD6B")

@lru_cache(maxsize=128)
def font(size, bold=False, latin=False):
    path = FONT_LATIN if latin else FONT_CJK
    return ImageFont.truetype(path, size * S, index=1 if bold and not latin else 0)

def new(bg):
    return Image.new("RGB", (W * S, H * S), bg)

def box(draw, xy, fill, radius=0, outline=None, width=1):
    xy = tuple(int(v * S) for v in xy)
    if radius:
        draw.rounded_rectangle(xy, radius=int(radius * S), fill=fill, outline=outline, width=width * S)
    else:
        draw.rectangle(xy, fill=fill, outline=outline, width=width * S)

def line(draw, xy, fill, width=1):
    draw.line(tuple(int(v * S) for v in xy), fill=fill, width=width * S)

def tx(draw, xy, text, size, color, bold=False, latin=False, anchor=None):
    draw.text((int(xy[0] * S), int(xy[1] * S)), text, font=font(size, bold, latin), fill=color, anchor=anchor)

def measure(text, size, bold=False, latin=False):
    f = font(size, bold, latin)
    return f.getlength(text) / S

def wrap(text, max_width, size, bold=False):
    lines = []
    current = ""
    for ch in text:
        if ch == "\n":
            lines.append(current)
            current = ""
            continue
        if ch in "。，；：！？、" and current:
            current += ch
            continue
        trial = current + ch
        if current and measure(trial, size, bold) > max_width:
            lines.append(current)
            current = ch
        else:
            current = trial
    if current:
        lines.append(current)
    return lines

def wrapped(draw, xy, text, max_width, size, color, bold=False, leading=1.32, max_lines=None):
    lines = wrap(text, max_width, size, bold)
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError(f"Too many lines ({len(lines)}>{max_lines}): {text}")
    for i, l in enumerate(lines):
        tx(draw, (xy[0], xy[1] + i * size * leading), l, size, color, bold)
    return len(lines) * size * leading

def save(im, path):
    im.resize((W, H), Image.Resampling.LANCZOS).save(path, optimize=True)

def flow(d, x, y, p, color):
    box(d, (x, y, x + 378, y + 72), p["tint"], radius=12)
    box(d, (x + 475, y, x + 853, y + 72), p["tint"], radius=12)
    tx(d, (x + 19, y + 15), p["flow"][0], 32, P["ink"])
    tx(d, (x + 494, y + 15), p["flow"][1], 32, P["ink"])
    line(d, (x + 394, y + 36, x + 455, y + 36), color, 3)
    d.polygon([(int((x + 455) * S), int((y + 36) * S)),
               (int((x + 438) * S), int((y + 27) * S)),
               (int((x + 438) * S), int((y + 45) * S))], fill=color)
    symbol(d, x + 805, y + 15, p.get("icon", 10), color)

def symbol(d, x, y, n, c):
    def rect(a, b, w, h, fill=None, outline=None, radius=0, thick=2):
        box(d, (x+a, y+b, x+a+w, y+b+h), fill, radius, outline, thick)
    def circ(cx, cy, r, fill=None, outline=None, thick=2):
        d.ellipse(((x+cx-r)*S, (y+cy-r)*S, (x+cx+r)*S, (y+cy+r)*S), fill=fill, outline=outline, width=thick*S)
    if n == 1:
        for a, b in [(0,0),(24,0),(0,24),(24,24)]: rect(a,b,17,17,outline=c,radius=3)
    elif n == 2:
        circ(6,22,5,c); circ(37,6,5,c); circ(39,38,5,c)
        line(d,(x+10,y+20,x+32,y+8),c,2); line(d,(x+11,y+25,x+34,y+36),c,2)
    elif n == 3:
        rect(2,0,42,43,outline=c,radius=5)
        tx(d,(x+12,y+5),"P",28,c,bold=True,latin=True)
    elif n == 4:
        d.polygon([((x+5)*S,(y+3)*S),((x+5)*S,(y+42)*S),((x+16)*S,(y+31)*S),((x+25)*S,(y+44)*S),((x+32)*S,(y+39)*S),((x+23)*S,(y+26)*S),((x+37)*S,(y+24)*S)],fill=c)
    elif n == 5:
        rect(0,1,44,43,outline=c,radius=4)
        for b in (12,22,32): line(d,(x+9,y+b,x+35,y+b),c,2)
    elif n == 6:
        rect(0,0,46,32,outline=c,radius=4)
        line(d,(x+23,y+32,x+23,y+42),c,3); line(d,(x+10,y+42,x+36,y+42),c,3)
    elif n == 7:
        for a,h in [(3,19),(17,32),(31,25)]: rect(a,42-h,9,h,c,radius=2)
    elif n == 8:
        circ(23,6,6,outline=c)
        line(d,(x+23,y+12,x+23,y+29),c,3)
        line(d,(x+8,y+20,x+38,y+20),c,3)
        line(d,(x+23,y+29,x+10,y+44),c,3)
        line(d,(x+23,y+29,x+37,y+44),c,3)
    elif n == 9:
        rect(0,3,46,32,outline=c,radius=6)
        d.polygon([((x+12)*S,(y+35)*S),((x+19)*S,(y+35)*S),((x+12)*S,(y+43)*S)],fill=c)
        line(d,(x+9,y+15,x+37,y+15),c,2); line(d,(x+9,y+23,x+29,y+23),c,2)
    else:
        for b in (3,18,33):
            rect(0,b,10,10,outline=c,radius=2)
            line(d,(x+17,y+b+5,x+45,y+b+5),c,2)

def centered_tx(d, bounds, s, size, color, bold=False, latin=False):
    """Center the painted glyph pixels, not the font's advance/baseline box."""
    x0, y0, x1, y1 = bounds
    f = font(size, bold, latin)
    pad=20*S
    mask=Image.new("L",(round(f.getlength(s))+2*pad,size*S*3+2*pad),0)
    ImageDraw.Draw(mask).text((pad,pad),s,font=f,fill=255)
    painted=mask.getbbox()
    if painted is None: return
    mask=mask.crop(painted)
    cx, cy = (x0+x1)*S/2, (y0+y1)*S/2
    d.bitmap((round(cx-mask.width/2),round(cy-mask.height/2)),mask,fill=color)

def footer(d, page, theme):
    line(d, (70, 1353, 1010, 1353), theme["line"], 2)
    tx(d, (70, 1376), "GITHUB TRENDING / WEEKLY", 21, theme["muted"], latin=True)
    tx(d, (1010, 1376), f"{page:02d} / 06", 23, theme["ink"], latin=True, anchor="ra")

def masthead(draw, palette, date, deck):
    box(draw, (0, 0, 19, H), palette["strong"])
    tx(draw, (70, 32), f"{date:%Y.%m.%d}  /  WEEKLY", 24, palette["muted"], latin=True)
    tx(draw, (70, 75), "GitHub 周榜", 80, palette["ink"], bold=True)
    badge = (70, 165, 410, 255)
    box(draw, badge, palette["strong"], radius=12)
    centered_tx(draw, badge, "TOP 10", 69, palette["white"], bold=True, latin=True)
    tx(draw, (443, 189), deck, 27, palette["muted"])
    line(draw, (70, 272, 1010, 272), palette["line"], 2)

def cover(projects, date, deck, out):
    palette = P
    im = new(palette["paper"])
    draw = ImageDraw.Draw(im)
    masthead(draw, palette, date, deck)
    top, step, height = 295, 100, 87
    for i, project in enumerate(projects):
        y = top + i * step
        fill = palette["soft"] if i < 3 else (palette["white"] if i % 2 == 0 else palette["paper"])
        box(draw, (70, y, 1010, y + height), fill, radius=12)
        badge = (88, y + 15, 151, y + 70)
        box(draw, badge, palette["strong"], radius=8)
        centered_tx(draw, badge, f"{project['n']:02d}", 32, palette["white"], bold=True, latin=True)
        size = 34
        while measure(project["name"], size, True, True) > 620:
            size -= 1
        tx(draw, (170, y + 3), project["name"], size, palette["ink"], bold=True, latin=True)
        tx(draw, (989, y + 11), project["weekly"], 29, palette["orange"], bold=True, latin=True, anchor="ra")
        if measure(project["cover_line"], 32) > 810:
            raise ValueError(f"Cover line too long: {project['name']}")
        tx(draw, (170, y + 44), project["cover_line"], 32, palette["muted"])
    tx(draw, (70, 1301), f"{date:%m.%d %H:%M} ET · 右侧为周内涨星，排名按 GitHub 原榜", 23, palette["muted"])
    footer(draw, 1, palette)
    save(im, out / "01_cover_list.png")

def card(draw, project, y):
    x, w, h = 70, 940, 545
    p = P
    box(draw, (x, y, x + w, y + h), p["white"], radius=28, outline=p["line"], width=2)
    badge = (x + 28, y + 30, x + 108, y + 102)
    box(draw, badge, p["ink"], radius=12)
    centered_tx(draw, badge, f"{project['n']:02d}", 39, p["white"], bold=True, latin=True)
    size = 51
    while measure(project["name"], size, True, True) > min(650, 760 - measure(project["weekly"],30,True,True)):
        size -= 1
    tx(draw, (x + 137, y + 29), project["name"], size, p["ink"], bold=True, latin=True)
    owner_size = 24
    while measure(project["owner"], owner_size, False, True) > 760:
        owner_size -= 1
    if size < 30 or owner_size < 19:
        raise ValueError(f"Shorten display name or check owner: {project['owner']}")
    tx(draw, (x + 139, y + 91), project["owner"], owner_size, p["muted"], latin=True)
    tx(draw, (x + w - 29, y + 48), project["weekly"], 30, p["orange"], bold=True, latin=True, anchor="ra")
    line(draw, (x + 30, y + 133, x + w - 30, y + 133), p["line"], 2)
    if measure(project["hook"], 39, True) > 878:
        raise ValueError(f"Hook too long: {project['name']}")
    tx(draw, (x + 31, y + 157), project["hook"], 39, p["blue"], bold=True)
    wrapped(draw, (x + 31, y + 232), project["body"], w - 62, 31, p["ink"], leading=1.35, max_lines=2)
    flow(draw, x + 43, y + 343, project, p["blue"])
    wrapped(draw, (x + 31, y + 443), project["note"], w - 62, 31, p["ink"], leading=1.35, max_lines=2)

def inner_footer(draw, page):
    line(draw, (70, 1358, 1010, 1358), P["line"], 2)
    tx(draw, (70, 1380), "GITHUB TRENDING / WEEKLY", 22, P["muted"], latin=True)
    tx(draw, (1010, 1380), f"{page:02d} / 06", 24, P["ink"], latin=True, anchor="ra")

def pairs(projects, out):
    for i in range(5):
        a, b = projects[2 * i : 2 * i + 2]
        im = new(P["paper"])
        d = ImageDraw.Draw(im)
        tx(d, (70, 62), f"榜单第 {a['n']:02d}—{b['n']:02d} 名", 36, P["blue"], bold=True)
        card(d, a, 155)
        card(d, b, 730)
        inner_footer(d, i + 2)
        save(im, out / f"{i + 2:02d}_projects_{a['n']:02d}_{b['n']:02d}.png")
