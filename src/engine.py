"""Motor de animação: elementos desenhados com PIL, cenas, linha do tempo e composição de quadros."""
import math
import re
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
FADE_OUT = 0.3
SCENE_FADE = 0.35

C = {
    'bg': (246, 248, 251, 255),
    'card': (255, 255, 255, 255),
    'border': (212, 220, 231, 255),
    'navy': (18, 58, 99, 255),
    'navy2': (70, 102, 140, 255),
    'text': (30, 41, 55, 255),
    'muted': (96, 112, 133, 255),
    'green': (22, 124, 64, 255),
    'green_bg': (230, 244, 235, 255),
    'orange': (206, 104, 8, 255),
    'orange_bg': (255, 242, 226, 255),
    'blue_bg': (233, 240, 250, 255),
    'row_alt': (242, 245, 250, 255),
    'head_bg': (225, 233, 244, 255),
    'white': (255, 255, 255, 255),
    'track': (222, 228, 237, 255),
}
TAG = {'g': 'green', 'o': 'orange', 'n': 'navy', 'm': 'muted', 't': 'text', 'w': 'white'}

FONT_DIR = '/usr/share/fonts/opentype/inter/'
WEIGHTS = {'r': 'Inter-Regular.otf', 'm': 'Inter-Medium.otf', 's': 'Inter-SemiBold.otf', 'b': 'Inter-Bold.otf'}


@lru_cache(maxsize=None)
def font(size, w='r'):
    return ImageFont.truetype(FONT_DIR + WEIGHTS[w], size)


def br(v, dec=0):
    """Formata número no padrão brasileiro: 1.233.333 / 90.708,87."""
    neg = v < 0
    v = abs(v)
    s = f"{v:,.{dec}f}"
    s = s.replace(',', 'X').replace('.', ',').replace('X', '.')
    return ('-' if neg else '') + s


class N:
    """Número em célula de tabela, com contagem animada."""

    def __init__(self, v, dec=0, paren=False, prefix='', suffix='', color=None, bold=False):
        self.v, self.dec, self.paren, self.prefix, self.suffix = v, dec, paren, prefix, suffix
        self.color, self.bold = color, bold

    def fmt(self, p=1.0):
        val = self.v * p
        if self.dec == 0:
            val = round(val)
        s = br(val, self.dec)
        s = self.prefix + s + self.suffix
        return f"({s})" if self.paren else s


# ---------------------------------------------------------------- texto rico
def parse_rich(s, color, weight):
    runs, buf, stack = [], [], [color]
    bold = False
    i = 0

    def flush():
        if buf:
            runs.append((''.join(buf), stack[-1], 'b' if bold else weight))
            buf.clear()

    while i < len(s):
        if s.startswith('**', i):
            flush()
            bold = not bold
            i += 2
            continue
        if s[i] == '{':
            j = s.find('}', i)
            tag = s[i + 1:j] if j > 0 else ''
            if tag == '/':
                flush()
                if len(stack) > 1:
                    stack.pop()
                i = j + 1
                continue
            if tag in TAG:
                flush()
                stack.append(C[TAG[tag]])
                i = j + 1
                continue
        buf.append(s[i])
        i += 1
    flush()
    return runs


def strip_markup(s):
    return re.sub(r'\{[a-z/]\}', '', s.replace('**', ''))


def _items(runs):
    out, cur = [], []
    for text, col, wt in runs:
        for ch in text:
            if ch == ' ':
                if cur:
                    out.append(('w', cur))
                    cur = []
            elif ch == '\n':
                if cur:
                    out.append(('w', cur))
                    cur = []
                out.append(('nl',))
            else:
                if cur and cur[-1][1] == col and cur[-1][2] == wt:
                    cur[-1][0] += ch
                else:
                    cur.append([ch, col, wt])
    if cur:
        out.append(('w', cur))
    return out


def text_len(t, size, wt, tnum=False):
    if tnum:
        return font(size, wt).getlength(t, features=['tnum'])
    return font(size, wt).getlength(t)


def layout(s, size, maxw=None, color=None, weight='r', tnum=False):
    color = color or C['text']
    items = _items(parse_rich(s, color, weight))
    sp = font(size, 'r').getlength(' ')
    lines, widths = [[]], [0.0]
    for it in items:
        if it[0] == 'nl':
            lines.append([])
            widths.append(0.0)
            continue
        ww = sum(text_len(t, size, wt, tnum) for t, _, wt in it[1])
        if lines[-1] and maxw and widths[-1] + sp + ww > maxw:
            lines.append([])
            widths.append(0.0)
        if lines[-1]:
            widths[-1] += sp
        lines[-1].append((it[1], ww))
        widths[-1] += ww
    return lines, widths, sp


def text_height(s, size, maxw=None, lh=1.32, weight='r'):
    lines, _, _ = layout(s, size, maxw, weight=weight)
    asc, desc = font(size, 'r').getmetrics()
    return round(size * lh) * (len(lines) - 1) + asc + desc


def draw_rich(img, x, y, s, size, maxw=None, color=None, weight='r', align='left', lh=1.32, tnum=False):
    """Desenha texto rico em img com canto superior esquerdo em (x, y). Retorna a altura usada."""
    lines, widths, sp = layout(s, size, maxw, color, weight, tnum)
    d = ImageDraw.Draw(img)
    asc, desc = font(size, 'r').getmetrics()
    lhp = round(size * lh)
    boxw = maxw if maxw else max(widths)
    for i, line in enumerate(lines):
        if align == 'center':
            cx = x + (boxw - widths[i]) / 2
        elif align == 'right':
            cx = x + boxw - widths[i]
        else:
            cx = x
        by = y + i * lhp + asc
        for runs, ww in line:
            for t, col, wt in runs:
                f = font(size, wt)
                if tnum:
                    d.text((cx, by), t, font=f, fill=col, anchor='ls', features=['tnum'])
                else:
                    d.text((cx, by), t, font=f, fill=col, anchor='ls')
                cx += text_len(t, size, wt, tnum)
            cx += sp
    return lhp * (len(lines) - 1) + asc + desc


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def with_shadow(img, m, radius=10, alpha=38, dy=4):
    """Recebe sprite já com margem m e adiciona sombra suave por baixo."""
    a = img.getchannel('A').point(lambda v: alpha if v > 0 else 0)
    sh = Image.new('RGBA', img.size, (20, 40, 70, 0))
    sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(radius))
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.alpha_composite(sh, dest=(0, dy))
    out.alpha_composite(img)
    return out


def set_alpha(img, a):
    if a >= 0.999:
        return img
    out = img.copy()
    out.putalpha(img.getchannel('A').point(lambda v: int(v * a)))
    return out


def paste(canvas, img, x, y):
    x, y = int(round(x)), int(round(y))
    sx, sy = 0, 0
    if x < 0:
        sx = -x
        x = 0
    if y < 0:
        sy = -y
        y = 0
    w = min(img.width - sx, canvas.width - x)
    h = min(img.height - sy, canvas.height - y)
    if w <= 0 or h <= 0:
        return
    if sx or sy or w < img.width or h < img.height:
        img = img.crop((sx, sy, sx + w, sy + h))
    canvas.alpha_composite(img, dest=(x, y))


def ease(p):
    p = min(1.0, max(0.0, p))
    return 1 - (1 - p) ** 3


# ---------------------------------------------------------------- elementos
class El:
    dur = 0.45

    def __init__(self, x=0, y=0, anim='up', z=0):
        self.x, self.y, self.anim, self.z = x, y, anim, z
        self.ox = self.oy = 0  # deslocamento do sprite (margem de sombra)
        self.t0 = None
        self.t1 = None
        self._spr = None

    def make(self):
        raise NotImplementedError

    @property
    def spr(self):
        if self._spr is None:
            self._spr = self.make()
        return self._spr

    def sprite_at(self, t):
        return self.spr

    def anim_end(self):
        return self.t0 + self.dur

    def visible(self, t):
        return self.t0 is not None and t >= self.t0 and (self.t1 is None or t < self.t1 + FADE_OUT)

    def is_dynamic(self, t):
        return t < self.anim_end() or (self.t1 is not None and t >= self.t1)

    def draw(self, canvas, t, k=1.0):
        img = self.sprite_at(t)
        p = ease((t - self.t0) / self.dur) if self.dur > 0 else 1.0
        a, dx, dy = k, 0.0, 0.0
        if self.anim == 'up':
            a *= p
            dy = (1 - p) * 22
        elif self.anim == 'fade':
            a *= p
        elif self.anim == 'left':
            a *= p
            dx = -(1 - p) * 40
        elif self.anim == 'grow':
            wv = max(1, int(img.width * p))
            img = img.crop((0, 0, wv, img.height))
        elif self.anim == 'pop':
            a *= p
            s = 0.9 + 0.1 * p
            if s < 0.999:
                nw, nh = max(1, int(img.width * s)), max(1, int(img.height * s))
                img = img.resize((nw, nh), Image.BILINEAR)
                dx, dy = (self.spr.width - nw) / 2, (self.spr.height - nh) / 2
        if self.t1 is not None and t >= self.t1:
            a *= max(0.0, 1 - (t - self.t1) / FADE_OUT)
        if a <= 0.003:
            return
        paste(canvas, set_alpha(img, a), self.x - self.ox + dx, self.y - self.oy + dy)


class Txt(El):
    def __init__(self, x, y, s, size=34, color=None, weight='r', w=None, align='left', lh=1.32, anim='up', z=0, tnum=False):
        super().__init__(x, y, anim, z)
        self.s, self.size, self.color, self.weight = s, size, color or C['text'], weight
        self.w, self.align, self.lh, self.tnum = w, align, lh, tnum

    def make(self):
        lines, widths, _ = layout(self.s, self.size, self.w, self.color, self.weight, self.tnum)
        bw = int(self.w if self.w else max(widths) + 4)
        hh = text_height(self.s, self.size, self.w, self.lh, self.weight) + 6
        img = Image.new('RGBA', (max(1, bw), hh), (0, 0, 0, 0))
        draw_rich(img, 0, 0, self.s, self.size, self.w, self.color, self.weight, self.align, self.lh, self.tnum)
        return img


class Box(El):
    """Retângulo arredondado com texto rico opcional (cartão)."""

    def __init__(self, x, y, w, h=None, s=None, size=32, fill=None, border=None, bw=2, r=16, bar=None,
                 pad=26, color=None, weight='r', align='left', valign='top', title=None, title_color=None,
                 title_size=None, shadow=True, anim='up', z=0, lh=1.32, tnum=False, padx=None):
        super().__init__(x, y, anim, z)
        self.w, self.h, self.s, self.size = w, h, s, size
        self.fill = fill or C['card']
        self.border = border if border is not None else C['border']
        self.bw, self.r, self.bar, self.pad = bw, r, bar, pad
        self.padx = padx if padx is not None else pad
        self.color, self.weight, self.align, self.valign = color, weight, align, valign
        self.title, self.title_color = title, title_color or C['navy']
        self.title_size = title_size or size
        self.shadow, self.lh, self.tnum = shadow, lh, tnum

    def inner_w(self):
        return self.w - 2 * self.padx - (10 if self.bar else 0)

    def content_h(self):
        h = 0
        if self.title:
            h += text_height(self.title, self.title_size, self.inner_w(), 1.25, 'b') + 10
        if self.s:
            h += text_height(self.s, self.size, self.inner_w(), self.lh)
        return h

    def height(self):
        if self.h is None:
            self.h = int(self.content_h() + 2 * self.pad)
        return self.h

    def make(self):
        h = self.height()
        m = 18 if self.shadow else 0
        self.ox = self.oy = m
        img = Image.new('RGBA', (self.w + 2 * m, h + 2 * m), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        rrect(d, (m, m, m + self.w - 1, m + h - 1), self.r, fill=self.fill,
              outline=self.border if self.bw else None, width=self.bw)
        if self.bar:
            d.rounded_rectangle((m, m, m + 9, m + h - 1), radius=4, fill=self.bar)
            d.rectangle((m + 4, m, m + 9, m + h - 1), fill=self.bar)
        if self.shadow:
            img = with_shadow(img, m)
        ix = m + self.padx + (10 if self.bar else 0)
        ch = self.content_h()
        iy = m + (self.pad if self.valign == 'top' else (h - ch) / 2)
        if self.title:
            th = draw_rich(img, ix, iy, self.title, self.title_size, self.inner_w(), self.title_color, 'b', self.align, 1.25)
            iy += th + 10
        if self.s:
            draw_rich(img, ix, iy, self.s, self.size, self.inner_w(), self.color or C['text'], self.weight,
                      self.align, self.lh, self.tnum)
        return img

    @property
    def bottom(self):
        return self.y + self.height()


class Pill(El):
    def __init__(self, x, y, s, size=28, fg=None, bg=None, padx=22, pady=10, weight='s', border=None, anim='pop', z=0,
                 align='left'):
        super().__init__(x, y, anim, z)
        self.s, self.size, self.fg, self.bg = s, size, fg or C['white'], bg or C['navy']
        self.padx, self.pady, self.weight, self.border, self.align = padx, pady, weight, border, align

    def make(self):
        _, widths, _ = layout(self.s, self.size, None, self.fg, self.weight)
        tw = max(widths)
        asc, desc = font(self.size, 'r').getmetrics()
        w = int(tw + 2 * self.padx)
        h = int(asc + desc + 2 * self.pady)
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        rrect(d, (0, 0, w - 1, h - 1), h // 2, fill=self.bg, outline=self.border, width=2 if self.border else 0)
        draw_rich(img, self.padx, self.pady, self.s, self.size, None, self.fg, self.weight)
        if self.align == 'center':
            self.ox = w // 2
        elif self.align == 'right':
            self.ox = w
        return img


class Rect(El):
    def __init__(self, x, y, w, h, fill=None, border=None, bw=0, r=0, anim='fade', z=0, dash=False):
        super().__init__(x, y, anim, z)
        self.w, self.h, self.fill, self.border, self.bw, self.r = w, h, fill, border, bw, r

    def make(self):
        img = Image.new('RGBA', (int(self.w), int(self.h)), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        if self.r:
            rrect(d, (0, 0, self.w - 1, self.h - 1), self.r, fill=self.fill, outline=self.border, width=self.bw)
        else:
            d.rectangle((0, 0, self.w - 1, self.h - 1), fill=self.fill, outline=self.border, width=self.bw)
        return img


class Hi(El):
    """Destaque translúcido (contorno + preenchimento leve)."""

    def __init__(self, x, y, w, h, color=None, r=12, anim='pop', z=5, bw=4, fill_alpha=34):
        super().__init__(x, y, anim, z)
        self.w, self.h, self.color, self.r, self.bw, self.fa = w, h, color or C['green'], r, bw, fill_alpha

    def make(self):
        img = Image.new('RGBA', (int(self.w), int(self.h)), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        c = self.color
        rrect(d, (0, 0, self.w - 1, self.h - 1), self.r, fill=(c[0], c[1], c[2], self.fa), outline=c, width=self.bw)
        return img


class Line(El):
    """Linha ou seta que se desenha progressivamente."""
    dur = 0.5

    def __init__(self, x1, y1, x2, y2, color=None, width=5, head=0, dash=0, anim='draw', z=3):
        super().__init__(min(x1, x2) - 30, min(y1, y2) - 30, anim, z)
        self.p1, self.p2 = (x1, y1), (x2, y2)
        self.color, self.width, self.head, self.dash = color or C['navy'], width, head, dash
        self._cache = {}

    def render(self, p):
        x0, y0 = self.x, self.y
        w = int(abs(self.p2[0] - self.p1[0]) + 61)
        h = int(abs(self.p2[1] - self.p1[1]) + 61)
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        ax, ay = self.p1[0] - x0, self.p1[1] - y0
        bx, by = self.p2[0] - x0, self.p2[1] - y0
        L = math.hypot(bx - ax, by - ay)
        if L < 1:
            return img
        ux, uy = (bx - ax) / L, (by - ay) / L
        cl = L * p
        end_line = cl - (self.head * 0.8 if self.head and p >= 0.999 else 0)
        if self.head:
            end_line = max(0, cl - self.head * 0.8)
        if self.dash:
            s = 0.0
            while s < end_line:
                e = min(s + self.dash, end_line)
                d.line((ax + ux * s, ay + uy * s, ax + ux * e, ay + uy * e), fill=self.color, width=self.width)
                s += self.dash * 1.8
        else:
            d.line((ax, ay, ax + ux * end_line, ay + uy * end_line), fill=self.color, width=self.width)
        if self.head and cl > self.head:
            tx, ty = ax + ux * cl, ay + uy * cl
            hl, hw = self.head, self.head * 0.62
            bxp, byp = tx - ux * hl, ty - uy * hl
            d.polygon([(tx, ty), (bxp - uy * hw, byp + ux * hw), (bxp + uy * hw, byp - ux * hw)], fill=self.color)
        return img

    def make(self):
        return self.render(1.0)

    def sprite_at(self, t):
        p = ease((t - self.t0) / self.dur)
        if p >= 0.999:
            return self.spr
        q = round(p, 2)
        if q not in self._cache:
            self._cache[q] = self.render(q)
        return self._cache[q]

    def draw(self, canvas, t, k=1.0):
        img = self.sprite_at(t)
        a = k
        if self.t1 is not None and t >= self.t1:
            a *= max(0.0, 1 - (t - self.t1) / FADE_OUT)
        paste(canvas, set_alpha(img, a), self.x, self.y)


def Arrow(x1, y1, x2, y2, color=None, width=5, head=20, **kw):
    return Line(x1, y1, x2, y2, color=color, width=width, head=head, **kw)


class Row(El):
    """Linha de tabela com células (texto rico ou N), números contando ao aparecer."""
    count_dur = 0.7

    def __init__(self, x, y, cols, cells, h=48, size=28, fill=None, color=None, weight='r', anim='left',
                 border=None, z=0, count=True, pad=14, line_below=None, r=0, valign='center', lh=1.25):
        super().__init__(x, y, anim, z)
        self.cols, self.cells, self.h, self.size = cols, cells, h, size
        self.fill, self.color, self.weight, self.border = fill, color or C['text'], weight, border
        self.count, self.pad, self.line_below, self.r, self.valign, self.lh = count, pad, line_below, r, valign, lh
        self.w = sum(c[0] for c in cols)
        self._cache = {}

    def has_num(self):
        return self.count and any(isinstance(c, N) for c in self.cells)

    def anim_end(self):
        return self.t0 + max(self.dur, (self.count_dur + 0.1) if self.has_num() else 0)

    def render(self, p):
        img = Image.new('RGBA', (self.w, self.h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        if self.fill:
            if self.r:
                rrect(d, (0, 0, self.w - 1, self.h - 1), self.r, fill=self.fill)
            else:
                d.rectangle((0, 0, self.w - 1, self.h - 1), fill=self.fill)
        if self.border:
            d.line((0, self.h - 1, self.w, self.h - 1), fill=self.border, width=2)
        if self.line_below:
            d.line((0, self.h - 2, self.w, self.h - 2), fill=self.line_below, width=3)
        x = 0
        for (cw, al), cell in zip(self.cols, self.cells):
            if cell is None or cell == '':
                x += cw
                continue
            if isinstance(cell, N):
                s = cell.fmt(p)
                col = cell.color or self.color
                wt = 'b' if cell.bold else self.weight
                tnum = True
            else:
                s, col, wt, tnum = cell, self.color, self.weight, False
            maxw = cw - 2 * self.pad
            th = text_height(s, self.size, maxw if not isinstance(cell, N) else None, self.lh, wt)
            ty = (self.h - th) / 2 if self.valign == 'center' else self.pad * 0.6
            draw_rich(img, x + self.pad, ty, s, self.size, maxw, col, wt, al, self.lh, tnum)
            x += cw
        return img

    def make(self):
        return self.render(1.0)

    def sprite_at(self, t):
        if not self.has_num():
            return self.spr
        p = ease((t - self.t0) / self.count_dur)
        if p >= 0.999:
            return self.spr
        q = round(p, 2)
        if q not in self._cache:
            self._cache[q] = self.render(q)
        return self._cache[q]


class NumBox(El):
    """Caixa com rótulo pequeno e número grande (contando)."""
    count_dur = 0.8

    def __init__(self, x, y, w, h, label, value, color=None, fill=None, border=None, size=50, lsize=26, anim='up', z=0,
                 note=None):
        super().__init__(x, y, anim, z)
        self.w, self.h, self.label, self.value = w, h, label, value
        self.color, self.fill, self.border = color or C['navy'], fill or C['card'], border or C['border']
        self.size, self.lsize, self.note = size, lsize, note
        self._cache = {}

    def anim_end(self):
        return self.t0 + max(self.dur, self.count_dur + 0.1 if isinstance(self.value, N) else 0)

    def render(self, p):
        m = 18
        self.ox = self.oy = m
        img = Image.new('RGBA', (self.w + 2 * m, self.h + 2 * m), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        rrect(d, (m, m, m + self.w - 1, m + self.h - 1), 16, fill=self.fill, outline=self.border, width=3)
        img = with_shadow(img, m)
        draw_rich(img, m + 10, m + 16, self.label, self.lsize, self.w - 20, C['muted'], 'm', 'center')
        s = self.value.fmt(p) if isinstance(self.value, N) else self.value
        lh = text_height(self.label, self.lsize, self.w - 20, 1.32, 'm')
        top = m + 16 + lh
        avail = self.h - 16 - lh - (34 if self.note else 12)
        th = text_height(s, self.size, None, 1.2, 'b')
        draw_rich(img, m + 10, top + (avail - th) / 2, s, self.size, self.w - 20, self.color, 'b', 'center', 1.2, True)
        if self.note:
            draw_rich(img, m + 10, m + self.h - 40, self.note, 22, self.w - 20, C['muted'], 'r', 'center')
        return img

    def make(self):
        return self.render(1.0)

    def sprite_at(self, t):
        if not isinstance(self.value, N):
            return self.spr
        p = ease((t - self.t0) / self.count_dur)
        if p >= 0.999:
            return self.spr
        q = round(p, 2)
        if q not in self._cache:
            self._cache[q] = self.render(q)
        return self._cache[q]


class TAcc(El):
    """Razonete (conta em T)."""

    def __init__(self, x, y, w, title, rows=3, rh=50, size=27, anim='fade', z=0, labels=True):
        super().__init__(x, y, anim, z)
        self.w, self.title, self.rows, self.rh, self.size, self.labels = w, title, rows, rh, size, labels
        self.top = int(text_height(title, size, w, 1.25, 'b') + 14)  # y relativo da barra horizontal

    def make(self):
        hh = self.top + self.rows * self.rh + 20
        img = Image.new('RGBA', (self.w, hh), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        draw_rich(img, 0, 2, self.title, self.size, self.w, C['navy'], 'b', 'center', 1.25)
        d.rectangle((0, self.top, self.w, self.top + 4), fill=C['navy'])
        cx = self.w // 2
        d.rectangle((cx - 2, self.top, cx + 2, hh - 4), fill=C['navy'])
        if self.labels:
            f = font(19, 'm')
            d.text((6, self.top + 8), 'débito', font=f, fill=C['muted'])
            tw = f.getlength('crédito')
            d.text((self.w - tw - 6, self.top + 8), 'crédito', font=f, fill=C['muted'])
        return img

    def slot(self, side, row):
        half = self.w // 2
        x = self.x if side == 'D' else self.x + half
        y = self.y + self.top + 30 + row * self.rh
        return x, y, half


class TEnt(El):
    count_dur = 0.7

    def __init__(self, tacc, side, row, value, tag='', color=None, bold=False, anim='up', z=1, size=None):
        x, y, half = tacc.slot(side, row)
        super().__init__(x, y, anim, z)
        self.side, self.value, self.tag, self.half = side, value, tag, half
        self.size = size or tacc.size
        self.color, self.bold = color or C['text'], bold
        self._cache = {}

    def anim_end(self):
        return self.t0 + max(self.dur, self.count_dur + 0.1)

    def render(self, p):
        w, h = self.half, int(self.size * 1.5)
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        s = self.value.fmt(p) if isinstance(self.value, N) else str(self.value)
        wt = 'b' if self.bold else 'm'
        tw = text_len(s, self.size, wt, True)
        if self.side == 'D':
            vx = w - 18 - tw
            tx = 6
        else:
            vx = w - 8 - tw
            tx = 18
        d = ImageDraw.Draw(img)
        if self.tag:
            d.text((tx, h * 0.72), self.tag, font=font(self.size - 6, 'm'), fill=C['muted'], anchor='ls')
        d.text((vx, h * 0.72), s, font=font(self.size, wt), fill=self.color, anchor='ls', features=['tnum'])
        return img

    def make(self):
        return self.render(1.0)

    def sprite_at(self, t):
        if not isinstance(self.value, N):
            return self.spr
        p = ease((t - self.t0) / self.count_dur)
        if p >= 0.999:
            return self.spr
        q = round(p, 2)
        if q not in self._cache:
            self._cache[q] = self.render(q)
        return self._cache[q]


class TSaldo(El):
    """Linha de soma no razonete + saldo."""

    def __init__(self, tacc, row, value, side='D', label='saldo', color=None, anim='fade', z=1):
        x, y, half = tacc.slot('D', row)
        super().__init__(x, y - 8, anim, z)
        self.tacc, self.value, self.side, self.label = tacc, value, side, label
        self.color = color or C['green']

    def make(self):
        w = self.tacc.w
        size = self.tacc.size
        h = int(size * 1.6) + 12
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rectangle((0, 2, w, 4), fill=C['muted'])
        s = self.value.fmt() if isinstance(self.value, N) else str(self.value)
        half = w // 2
        tw = text_len(s, size, 'b', True)
        if self.side == 'D':
            vx = half - 18 - tw
            lx = 6
        else:
            vx = w - 8 - tw
            lx = half + 18
        d.text((lx, h * 0.78), self.label, font=font(size - 6, 'm'), fill=C['muted'], anchor='ls')
        d.text((vx, h * 0.78), s, font=font(size, 'b'), fill=self.color, anchor='ls', features=['tnum'])
        return img


class Countdown(El):
    def __init__(self, cx, cy, r, secs=5, anim='pop', z=2):
        super().__init__(cx - r - 10, cy - r - 10, anim, z)
        self.r, self.secs = r, secs
        self._cache = {}

    def is_dynamic(self, t):
        return True

    def render(self, rem):
        r = self.r
        S = 2 * r + 20
        img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        box = (10, 10, 10 + 2 * r, 10 + 2 * r)
        d.ellipse(box, fill=C['card'], outline=C['track'], width=12)
        frac = max(0.0, min(1.0, rem / self.secs))
        if frac > 0:
            d.arc(box, -90, -90 + 360 * frac, fill=C['navy'], width=12)
        n = str(max(1, math.ceil(rem - 1e-6))) if rem > 0 else '0'
        d.text((S / 2, S / 2), n, font=font(int(r * 0.9), 'b'), fill=C['navy'], anchor='mm')
        return img

    def make(self):
        return self.render(self.secs)

    def sprite_at(self, t):
        rem = self.secs - (t - self.t0)
        q = round(max(0.0, rem), 1)
        if q not in self._cache:
            self._cache[q] = self.render(q)
        return self._cache[q]


class Custom(El):
    """Sprite desenhado por função f(img, draw) em uma tela w x h."""

    def __init__(self, x, y, w, h, fn, anim='fade', z=0):
        super().__init__(x, y, anim, z)
        self.w, self.h, self.fn = w, h, fn

    def make(self):
        img = Image.new('RGBA', (int(self.w), int(self.h)), (0, 0, 0, 0))
        self.fn(img, ImageDraw.Draw(img))
        return img


# ---------------------------------------------------------------- tabelas (atalhos)
def table(x, y, cols, header, rows, rh=48, hh=None, size=28, hsize=None, zebra=True, anim='left', count=True,
          bold_rows=(), green_rows=(), head_fill=None, head_color=None):
    """Retorna (linha_cabecalho, [linhas]). cols = [(largura, alinhamento)]."""
    hh = hh or rh
    hrow = Row(x, y, cols, header, h=hh, size=hsize or size - 2, fill=head_fill or C['head_bg'],
               color=head_color or C['navy'], weight='b', anim='fade', count=False)
    out = []
    for i, cells in enumerate(rows):
        fill = (C['card'] if i % 2 == 0 else C['row_alt']) if zebra else C['card']
        wt = 'b' if i in bold_rows else 'r'
        col = C['green'] if i in green_rows else None
        out.append(Row(x, y + hh + i * rh, cols, cells, h=rh, size=size, fill=fill, weight=wt, color=col,
                       anim=anim, border=C['border'], count=count))
    return hrow, out


def journal(x, y, rows, widths=(80, 700, 190, 190), rh=46, size=27, title=None):
    """Lançamentos contábeis. rows: (nº, 'D'|'C', conta, valor). Retorna (header, [linhas])."""
    cols = [(widths[0], 'left'), (widths[1], 'left'), (widths[2], 'right'), (widths[3], 'right')]
    header = ['Nº', 'Conta', 'Débito', 'Crédito']
    out = []
    hrow = Row(x, y, cols, header, h=rh, size=size - 2, fill=C['head_bg'], color=C['navy'], weight='b', anim='fade',
               count=False)
    for i, (n, dc, conta, v) in enumerate(rows):
        val = v if isinstance(v, N) else N(v)
        if dc == 'D':
            cells = [n, 'D – ' + conta, val, '']
        else:
            cells = [n, '\u00a0' * 7 + 'C – ' + conta, '', val]
        fill = C['card'] if (i // 2) % 2 == 0 else C['row_alt']
        out.append(Row(x, y + rh + i * rh, cols, cells, h=rh, size=size, fill=fill, anim='left', border=C['border']))
    return hrow, out


# ---------------------------------------------------------------- cenas
class Beat:
    def __init__(self, sub, say, show, hide, gap, pause, hide_at):
        self.sub, self.say, self.show, self.hide, self.gap, self.pause = sub, say, show, hide, gap, pause
        self.hide_at = hide_at
        self.start = 0.0
        self.dur = 0.0
        self.words = []  # [(t, texto)]
        self.audio = None


class Scene:
    def __init__(self, section='', title=None, desc='', chapter=None, kind='content', alert=False):
        self.section, self.title, self.desc, self.chapter, self.kind = section, title, desc, chapter, kind
        self.base = []
        self.beats = []
        self.dur = 0.0
        tc = C['orange'] if alert else C['navy']
        if kind == 'content':
            if section:
                self.base.append(Txt(100, 34, section.upper(), size=23, color=C['navy2'], weight='s', anim='fade'))
            if title:
                self.base.append(Txt(100, 72, title, size=48, color=tc, weight='b', anim='fade'))
                self.base.append(Rect(100, 146, 1720, 4, fill=tc, anim='grow'))

    def b(self, sub, *show, say=None, hide=(), gap=0.28, pause=0.0, hide_at=0.0):
        items = []
        for i, s in enumerate(show):
            if isinstance(s, tuple):
                items.append(s)
            else:
                items.append((s, None))
        self.beats.append(Beat(sub, say, items, list(hide), gap, pause, hide_at))
        return self.beats[-1]

    def all_elements(self):
        els = list(self.base)
        for bt in self.beats:
            for e, _ in bt.show:
                els.append(e)
        return els


def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z0-9%]', '', s)


def resolve_at(at, bt, i):
    if at is None:
        return i * 0.12
    if isinstance(at, (int, float)):
        return float(at)
    if at == 'end':
        return bt.dur
    if isinstance(at, str) and at.startswith('w:'):
        target = norm(at[2:])
        for t, txt in bt.words:
            if norm(txt).startswith(target) and target:
                return max(0.0, t - 0.08)
        print('  [aviso] palavra não encontrada:', at, '|', (bt.say or bt.sub)[:60])
        return 0.0
    if isinstance(at, str) and at.startswith('f:'):
        return bt.dur * float(at[2:])
    raise ValueError(at)


LEAD = 0.35
TAIL = 0.45


def resolve_scene(sc):
    t = LEAD
    for e in sc.base:
        e.t0 = 0.0
    for bt in sc.beats:
        bt.start = t
        for i, (e, at) in enumerate(bt.show):
            e.t0 = bt.start + resolve_at(at, bt, i)
        for e in bt.hide:
            e.t1 = bt.start + bt.hide_at
        t = bt.start + bt.dur + bt.gap + bt.pause
    sc.dur = t + TAIL
    return sc.dur


# ---------------------------------------------------------------- legendas
SUB_SIZE = 40
SUB_MAXW = 1580


def chunk_sub(text):
    """Divide a legenda em blocos de até 2 linhas."""
    text = strip_markup(text).strip()
    if not text:
        return []
    sents = re.split(r'(?<=[.!?:;])\s+', text)
    pieces = []
    for s in sents:
        if len(layout(s, SUB_SIZE, SUB_MAXW, weight='m')[0]) <= 2:
            pieces.append(s)
        else:
            parts = re.split(r'(?<=,)\s+', s)
            cur = ''
            for p in parts:
                cand = (cur + ' ' + p).strip()
                if len(layout(cand, SUB_SIZE, SUB_MAXW, weight='m')[0]) <= 2:
                    cur = cand
                else:
                    if cur:
                        pieces.append(cur)
                    cur = p
                    while len(layout(cur, SUB_SIZE, SUB_MAXW, weight='m')[0]) > 2:
                        ws = cur.split(' ')
                        k = len(ws) // 2
                        pieces.append(' '.join(ws[:k]))
                        cur = ' '.join(ws[k:])
            if cur:
                pieces.append(cur)
    chunks, cur = [], ''
    for p in pieces:
        cand = (cur + ' ' + p).strip()
        if cur and len(layout(cand, SUB_SIZE, SUB_MAXW, weight='m')[0]) > 2:
            chunks.append(cur)
            cur = p
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def sub_sprite(text):
    lines, widths, _ = layout(text, SUB_SIZE, SUB_MAXW, weight='m')
    bw = int(max(widths) + 72)
    hh = text_height(text, SUB_SIZE, SUB_MAXW, 1.3, 'm') + 40
    m = 14
    img = Image.new('RGBA', (bw + 2 * m, hh + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rrect(d, (m, m, m + bw - 1, m + hh - 1), 18, fill=(255, 255, 255, 246), outline=C['border'], width=2)
    img = with_shadow(img, m, radius=8, alpha=30)
    draw_rich(img, m + 36, m + 18, text, SUB_SIZE, bw - 72 + 8, (17, 24, 39, 255), 'm', 'center', 1.3)
    return img


SUB_BOTTOM = 1052


# ---------------------------------------------------------------- composição
class Renderer:
    def __init__(self, sc, offset, total, subs):
        self.sc, self.offset, self.total, self.subs = sc, offset, total, subs  # subs: [(t0, t1, texto)]
        self.els = sorted(sc.all_elements(), key=lambda e: (e.z, e.t0 if e.t0 is not None else 0))
        self.bg = Image.new('RGBA', (W, H), C['bg'])
        self._static_key = None
        self._static = None
        self._sub_cache = {}
        self._frame_key = None
        self._frame = None

    def sub_at(self, t):
        for i, (a, b, txt) in enumerate(self.subs):
            if a <= t < b:
                return i
        return None

    def frame(self, f):
        t = f / FPS
        gt = self.offset + t
        bar = int(W * min(1.0, gt / self.total))
        fade = t > self.sc.dur - SCENE_FADE
        k = 1.0
        if fade:
            k = max(0.0, (self.sc.dur - t) / SCENE_FADE)
        vis = [e for e in self.els if e.visible(t)]
        static = [e for e in vis if not e.is_dynamic(t)] if not fade else []
        dyn = [e for e in vis if e.is_dynamic(t)] if not fade else vis
        skey = tuple(id(e) for e in static)
        si = self.sub_at(t)
        if not dyn and self._frame_key == (skey, si, bar):
            return self._frame
        if skey != self._static_key:
            img = self.bg.copy()
            for e in static:
                e.draw(img, t)
            self._static, self._static_key = img, skey
        img = self._static.copy()
        for e in dyn:
            e.draw(img, t, k)
        if si is not None:
            if si not in self._sub_cache:
                self._sub_cache[si] = sub_sprite(self.subs[si][2])
            sp = self._sub_cache[si]
            paste(img, sp, (W - sp.width) / 2, SUB_BOTTOM - sp.height)
        d = ImageDraw.Draw(img)
        d.rectangle((0, 0, W, 7), fill=C['track'])
        if bar > 0:
            d.rectangle((0, 0, bar, 7), fill=C['navy'])
        out = img.convert('RGB').tobytes()
        if not dyn:
            self._frame_key, self._frame = (skey, si, bar), out
        else:
            self._frame_key = None
        return out
