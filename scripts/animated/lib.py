"""Small helpers for drawing animated SVGs that work inside a GitHub README."""
import base64, io, html
from fontTools import subset
from fontTools.ttLib import TTFont

FONTS = "/usr/share/fonts/opentype/inter/"
SANS = "Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def mix(a, b, k):
    return "#" + "".join(f"{round(x + (y - x) * k):02x}" for x, y in zip(rgb(a), rgb(b)))


def theme(accent, dark):
    if dark:
        ac = mix(accent, "#ffffff", .42)
        return dict(dark=True, bg=mix("#0d1117", accent, .13), panel=mix("#161b22", accent, .16), ink="#e6edf3",
                    mute="#a3acb6", line=mix("#30363d", accent, .3), ac=ac, on="#0d1117", soft=mix("#0d1117", accent, .42),
                    good="#4ade80", bad="#f87171", warn="#fbbf24", obj="#d5dbe1", obj2="#8b949e", deep="#010409")
    return dict(dark=False, bg=mix("#ffffff", accent, .055), panel="#ffffff", ink="#1b1f24", mute="#57606a",
                line=mix("#d1d9e0", accent, .22), ac=accent, on="#ffffff", soft=mix("#ffffff", accent, .2),
                good="#15803d", bad="#dc2626", warn="#d97706", obj="#ffffff", obj2="#8c959f", deep="#1b1f24")


class S:
    """One scene: collects shapes, keyframes and the characters it needs."""

    def __init__(self, t, dur=9):
        self.t, self.T, self.css, self.o, self.kf, self.chars = t, dur, [], [], {}, {400: set(), 700: set()}

    def add(self, *x):
        self.o += x
        return self

    def a(self, frames, dur=None, ease="linear", delay=0):
        """Register an animation and return the class that plays it."""
        body = "".join(",".join(q + "%" for q in k.split(",")) + f"{{{v}}}" for k, v in frames.items())
        key = (body, dur or self.T, ease, delay)
        if key not in self.kf:
            n = f"a{len(self.kf)}"
            self.kf[key] = n
            self.css.append(f"@keyframes {n}{{{body}}}.{n}{{animation:{n} {key[1]}s {ease} {delay}s infinite}}")
        return self.kf[key]

    def show(self, a, b, hidden=0, shown=1, fade=2):
        """Visible from a% to b% of the loop. Without motion it stays visible."""
        f = {}
        if a > 0:
            f["0," + str(max(a - fade, 0))] = f"opacity:{hidden}"
        f[f"{a},{b}"] = f"opacity:{shown}"
        if b < 100:
            f[f"{min(b + fade, 100)},100"] = f"opacity:{hidden}"
        return self.a(f)

    def g(self, body, cls="", x=0, y=0, s=1, extra=""):
        tr = f"translate({x} {y})" + (f" scale({s})" if s != 1 else "")
        inner = f'<g class="{cls}" {extra}>{body}</g>' if cls or extra else body
        return f'<g transform="{tr}">{inner}</g>'

    def text(self, x, y, s, size=16, w=400, fill=None, anchor="start", cls="", sp=0):
        self.chars[w] |= set(s)
        c = f' class="{cls}"' if cls else ""
        ls = f' letter-spacing="{sp}"' if sp else ""
        an = f' text-anchor="{anchor}"' if anchor != "start" else ""
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill or self.t["ink"]}"{an}{ls}{c}>{html.escape(s)}</text>'

    def rect(self, x, y, w, h, r=0, fill="none", stroke=None, sw=1.5, cls="", extra=""):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} {extra}/>'

    def circ(self, x, y, r, fill="none", stroke=None, sw=2, cls=""):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{st}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}/>'

    def path(self, d, stroke=None, sw=2, fill="none", cls="", dash="", extra=""):
        c = f' class="{cls}"' if cls else ""
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
        return f'<path d="{d}" fill="{fill}"{st}{ds}{c} {extra}/>'

    def draw(self, d, a, b, stroke, sw=3, hold=96):
        """A line that draws itself between a% and b% of the loop."""
        c = self.a({f"0,{a}": "stroke-dashoffset:1;opacity:1", f"{b},{hold}": "stroke-dashoffset:0;opacity:1", "100": "stroke-dashoffset:0;opacity:0"})
        return self.path(d, stroke, sw, cls=c, dash="1", extra='pathLength="1"')

    def follow(self, body, d, a, b, dur=None):
        """Move a shape along a path between a% and b% of the loop."""
        f = {f"0,{a}": "offset-distance:0%", f"{b},100": "offset-distance:100%"} if a > 0 or b < 100 else {"0": "offset-distance:0%", "100": "offset-distance:100%"}
        c = self.a(f, dur)
        return f'<g class="{c}" style="offset-path:path(\'{d}\');offset-rotate:0deg;offset-distance:50%">{body}</g>'

    def box(self, x, y, w, h, label, sub=None, on=False, cls="", size=17):
        t = self.t
        o = self.rect(x, y, w, h, 10, t["ac"] if on else t["panel"], None if on else t["line"], cls=cls)
        cy = y + h / 2 + size * .35 - (9 if sub else 0)
        o += self.text(x + w / 2, round(cy, 1), label, size, 700, t["on"] if on else t["ink"], "middle")
        if sub:
            o += self.text(x + w / 2, round(cy + 20, 1), sub, 14, 400, t["on"] if on else t["mute"], "middle")
        return o


def font_face(chars, w):
    f = TTFont(FONTS + ("Inter-Bold.otf" if w == 700 else "Inter-Regular.otf"))
    o = subset.Options()
    o.flavor, o.layout_features, o.hinting, o.name_IDs, o.notdef_outline = "woff2", ["kern"], False, [], False
    s = subset.Subsetter(o)
    s.populate(text="".join(chars))
    s.subset(f)
    f.flavor = "woff2"
    b = io.BytesIO()
    f.save(b)
    return f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}"


def svg(s, w, h, label, frame=True):
    t = s.t
    ff = "".join(font_face(c, k) for k, c in s.chars.items() if c)
    l = html.escape(label, quote=True)
    bg = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>' if frame else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{l}"><title>{l}</title>'
            f'<style>{ff}text{{font-family:{SANS}}}{"".join(s.css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<clipPath id="fr"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16"/></clipPath>{bg}<g clip-path="url(#fr)">{"".join(s.o)}</g></svg>\n')


def readme_frame(accent, dark, scene, steps, dur, label):
    """Wide picture for a project README: three numbered steps beside the drawing."""
    s = S(theme(accent, dark), dur)
    t = s.t
    n = len(steps)
    for i, (head, sub) in enumerate(steps):
        a, b = 100 * i / n, 100 * (i + 1) / n
        c = s.a({**({f"0,{a-1.5:.1f}": "opacity:.5"} if i else {}), f"{a+1.5:.1f},{b-1.5:.1f}": "opacity:1", **({f"{b+1.5:.1f},100": "opacity:.5"} if i < n - 1 else {})})
        y = 62 + i * 84
        s.add(s.g(s.circ(15, 0, 15, t["ac"]) + s.text(15, 5.5, str(i + 1), 16, 700, t["on"], "middle") + s.text(44, 0, head, 20, 700)
                  + s.text(44, 25, sub, 16, 400, t["mute"]), c, 34, y))
        if i < n - 1:
            s.add(s.path(f"M49 {y+22}V{y+62}", t["line"], 2))
    s.add(s.g(scene(s), x=412, y=20))
    return svg(s, 960, 300, label)


def card_frame(accent, dark, scene, name, tag, dur, label):
    s = S(theme(accent, dark), dur)
    s.add(s.text(32, 58, name, 38, 700, sp=-.8), s.text(32, 90, tag, 20, 400, s.t["mute"]))
    s.add(s.g(scene(s), x=29, y=104, s=1.12))
    return svg(s, 640, 402, label)


def wide_frame(accent, dark, scene, name, tag, dur, label):
    s = S(theme(accent, dark), dur)
    top = 222 - 62 * (len(name) - 1) - (18 if len(name) == 1 else 0)
    for i, n in enumerate(name):
        s.add(s.text(56, top + i * 62, n, 56, 700, sp=-1.4))
    for i, l in enumerate(tag):
        s.add(s.text(56, top + 62 * len(name) - 12 + i * 32, l, 24, 400, s.t["mute"]))
    s.add(s.g(scene(s), x=540, y=18, s=1.36))
    return svg(s, 1280, 390, label)
