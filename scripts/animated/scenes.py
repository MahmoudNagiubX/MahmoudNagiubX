"""One drawing per project. Each draws inside a 520 x 260 box and loops."""
import csv, json, math, os
W = os.environ.get("REPOS", "/home/user/work")
P = lambda f: f"{f:.1f}".rstrip("0").rstrip(".")


def inno(s):
    t = s.t
    o = s.path("M20 236H500", t["line"], 2)
    # speech
    o += s.g(s.path("M0 14a14 14 0 0 1 14-14H166a14 14 0 0 1 14 14V38a14 14 0 0 1-14 14H40L24 66V52H14A14 14 0 0 1 0 38Z", t["line"], 1.5, t["panel"])
             + s.text(90, 32, "Where is the library?", 16, 700, anchor="middle"), s.show(3, 98), 14, 18)
    # visitor
    o += s.circ(52, 122, 20, t["soft"], t["ac"], 2.5) + s.path("M18 236V186a34 34 0 0 1 68 0V236", t["ac"], 2.5, t["soft"])
    for i in range(3):
        o += s.path(f"M{98+i*15} {112-i*7}q{9+i*3} {14+i*5} 0 {28+i*10}", t["ac"], 3, cls=s.a({"0,4": "opacity:0", f"{8+i*3}": "opacity:1", "27,100": "opacity:0"}))
    # robot rolls off at the end
    eye = s.a({"0,44": "transform:scaleY(1)", "46": "transform:scaleY(.1)", "48,80": "transform:scaleY(1)", "82": "transform:scaleY(.1)", "84,100": "transform:scaleY(1)"})
    r = s.path("M-34 104L-26 0Q-25-10-15-10H33Q43-10 44 0L52 104Z", t["obj2"], 2, t["obj"])
    r += s.rect(-14, 2, 46, 32, 6, "#101820")
    for x in (0, 18):
        r += s.g(s.rect(-3, -6, 6, 12, 3, "#67e8f9"), eye, x, 18)
    r += s.rect(-18, 44, 54, 42, 6, "#101820")
    for i in range(5):
        r += s.g(s.rect(-2.5, -11, 5, 22, 2.5, t["warn"], cls=s.a({"0,34": "transform:scaleY(.15)", f"{38+i*2}": "transform:scaleY(1)", f"{44+i}": "transform:scaleY(.35)", f"{52-i}": "transform:scaleY(.9)", f"{58+i}": "transform:scaleY(.4)", "64,100": "transform:scaleY(.15)"})), x=-9 + i * 9, y=65)
    r += s.rect(-38, 104, 94, 12, 5, t["obj2"]) + s.circ(-24, 121, 7, t["deep"], t["obj2"], 2) + s.circ(42, 121, 7, t["deep"], t["obj2"], 2)
    o += s.g(r, s.a({"0,70": "transform:translateX(0)", "92,97": "transform:translateX(112px)", "100": "transform:translateX(0)"}, ease="ease-in-out"), 190, 108)
    # answer
    o += s.g(s.rect(0, 0, 190, 44, 12, t["ac"]) + s.text(95, 28, "Follow me, this way", 16, 700, t["on"], "middle"), s.show(36, 97), 250, 24)
    # way to the library
    pin = s.path("M0 0C-22-26-20-50 0-50S22-26 0 0Z", None, 0, t["bad"]) + s.circ(0, -33, 7, "#ffffff")
    o += s.g(pin, s.a({"0,60": "transform:translateY(-16px);opacity:0", "67": "transform:translateY(3px);opacity:1", "70,97": "transform:translateY(0);opacity:1", "100": "opacity:0"}), 456, 158)
    bk = "".join(s.rect(424 + i * 13, 172 + (i % 3) * 5, 10, 64 - (i % 3) * 5, 2, [t["ac"], t["soft"], t["obj2"]][i % 3]) for i in range(5))
    return o + bk


def spider(s):
    t = s.t
    o = s.path("M20 226H500", t["line"], 2)
    dash = s.a({"0": "stroke-dashoffset:0", "100": "stroke-dashoffset:80"}, 1.6)
    o += s.path("M150 240H500", t["ac"], 3, cls=dash, dash="26 54")
    # phone
    o += s.rect(24, 52, 92, 168, 14, t["deep"], t["obj2"], 2) + s.rect(31, 62, 78, 148, 8, t["panel"])
    o += s.text(70, 84, "Drive", 14, 700, anchor="middle")
    for dx, dy, rot in ((0, -30, 0), (-24, -4, -90), (24, -4, 90), (0, 22, 180)):
        o += s.g(s.rect(-11, -11, 22, 22, 6, t["soft"] if rot else t["ac"]) + f'<path transform="rotate({rot})" d="M-5 3L0-4L5 3Z" fill="{t["ac"] if rot else t["on"]}"/>', "" if rot else s.a({"0,40,50,90,100": "transform:scale(1)", "45,95": "transform:scale(.86)"}, 3.2), 70 + dx, 138 + dy)
    o += s.rect(42, 184, 56, 17, 8, t["bad"]) + s.text(70, 196.5, "HOLD", 11.5, 700, t["on"], "middle")
    for i in range(3):
        o += s.path(f"M{130+i*14} {104-i*9}a{26+i*12} {26+i*12} 0 0 1 0 {36+i*18}", t["ac"], 3, cls=s.a({"0": "opacity:.15", f"{20+i*20}": "opacity:1", "90,100": "opacity:.15"}, 1.6))
    # robot: side view, four two-joint legs
    def leg(x, y, flip, ph, back):
        col = t["obj2"] if back else t["ink"]
        up = s.a({"0,100": "transform:rotate(-14deg)", "25": "transform:rotate(-34deg)", "50": "transform:rotate(12deg)", "75": "transform:rotate(0deg)"}, 1.6, "ease-in-out", ph)
        lo = s.a({"0,100": "transform:rotate(6deg)", "25": "transform:rotate(30deg)", "50": "transform:rotate(-8deg)", "75": "transform:rotate(0deg)"}, 1.6, "ease-in-out", ph)
        shin = s.path("M0 0L14 24L4 62L-4 62L-6 22Z", col, 2, col) + s.circ(0, 0, 9, t["ac"])
        l = s.path("M0 0L50 6", col, 17) + s.circ(0, 0, 11, col) + s.g(shin, lo, 50, 8)
        return f'<g transform="translate({x} {y}) scale({flip} 1)"><g class="{up}">{l}</g></g>'
    bob = s.a({"0,50,100": "transform:translateY(0)", "25,75": "transform:translateY(-5px)"}, 1.6, "ease-in-out")
    blink = s.a({"0,44,52,100": "transform:scaleY(1)", "48": "transform:scaleY(.08)"}, 4)
    b = leg(-34, 4, -1, -.8, True) + leg(34, 4, 1, 0, True)
    b += s.path("M-58 10L-50-20L-28-72Q-24-80-14-80H26Q36-80 40-72L58-20L60 10Q60 20 50 20H-48Q-58 20-58 10Z", t["obj2"], 2, t["ink"])
    b += s.rect(-34, -46, 70, 38, 6, "#06131a", t["obj2"], 1.5)
    for x in (-15, 17):
        b += s.g(s.rect(-7, -9, 14, 18, 4, "#5eead4"), blink, x, -27)
    b += leg(-48, 8, -1, 0, False) + leg(50, 8, 1, -.8, False)
    o += s.g(b, bob, 335, 152)
    return o


def siren(s):
    """A citizen taps for help, an operator approves, and the ambulance drives over."""
    t = s.t
    red = "#ef233c"
    # map with tilted streets
    o = f'<clipPath id="sgm"><rect x="146" y="8" width="366" height="244" rx="14"/></clipPath>' + s.rect(146, 8, 366, 244, 14, t["panel"], t["line"])
    st = "".join(f"M{146} {y}L{512} {y-34}" for y in (62, 104, 146, 188, 230, 272)) + "".join(f"M{x} 262L{x-24} 0" for x in (182, 232, 282, 332, 382, 432, 482, 532))
    big = "M146 188L512 154M382 262L358 0"
    m = s.path(st, t["line"], 5) + s.path(big, t["soft"], 13)
    way = "M196 232L387 214L376 156L460 147"
    m += s.path(way, t["panel"], 11) + s.path(way, t["soft"], 6) + s.draw(way, 58, 68, t["ac"], 6)
    # the person who asked
    ring = s.a({"0": "transform:scale(.6);opacity:.8", "100": "transform:scale(2.6);opacity:0"}, 2, "ease-out")
    m += s.g(s.g(s.circ(0, 0, 14, "none", red, 3), ring, extra='opacity="0"') + s.circ(0, 0, 11, red, "#ffffff", 3), s.show(17, 97), 460, 147)
    # ambulance
    lamp = s.a({"0,49": "opacity:1", "50,100": "opacity:.15"}, .7)
    am = s.path("M-25 9V-9Q-25-14-20-14H9V-14H15L26-1V9Z", "#1b1f24", 2, "#ffffff") + s.path("M12-9H15L21-1H12Z", None, 0, "#8fb3d9")
    am += s.path("M-25 3H26", red, 3) + s.path("M-9-10V-1M-13.5-5.5H-4.5", red, 3.4) + s.circ(-14, 10, 5.5, "#1b1f24", "#ffffff", 1.6) + s.circ(14, 10, 5.5, "#1b1f24", "#ffffff", 1.6)
    am += s.rect(-4, -19, 6, 5, 1.5, red, cls=lamp) + s.rect(3, -19, 6, 5, 1.5, "#3b82f6")
    m += s.follow(am, way, 66, 90)
    o += f'<g clip-path="url(#sgm)">{m}</g>'
    # phone
    o += s.rect(8, 8, 122, 244, 18, t["deep"], t["obj2"], 2) + s.rect(15, 16, 108, 228, 12, t["panel"])
    o += s.path("M15 28a12 12 0 0 1 12-12H111a12 12 0 0 1 12 12V66H15Z", None, 0, red) + s.text(69, 47, "Need help?", 15, 700, "#ffffff", "middle")
    ic = ("M-7-2H7M0-9V5", "M0-10Q9-1 5 5Q0 10-5 5Q-8 0-3-4Q-1-1 0-10Z", "M0-9L8-6V0Q7 6 0 9Q-7 6-8 0V-6Z", "M-7 6H7M-5 6V-1a5 5 0 0 1 10 0V6")
    for i, d in enumerate(ic):
        x, y = 43 + (i % 2) * 52, 95 + (i // 2) * 48
        o += s.g(s.rect(-22, -20, 44, 40, 9, t["soft"] if i else red) + s.path(d, "#ffffff" if not i else t["ink"], 3), x=x, y=y)
    tap = s.a({"0,8": "transform:scale(1)", "10": "transform:scale(.92)", "13,100": "transform:scale(1)"})
    o += s.g(s.rect(-46, -17, 92, 34, 17, red) + s.text(0, 5, "Request", 15, 700, "#ffffff", "middle"), tap, 69, 190)
    o += s.g(s.circ(0, 0, 18, "none", red, 3), s.a({"0,9": "transform:scale(.6);opacity:0", "10": "transform:scale(.8);opacity:1", "17,100": "transform:scale(2.4);opacity:0"}), 69, 190, extra='opacity="0"')
    o += s.g(s.text(69, 231, "On the way", 14, 700, t["good"], "middle"), s.show(60, 97))
    # what the operator sees
    c = s.rect(0, 0, 190, 98, 12, t["panel"], t["line"]) + s.text(14, 25, "Ambulance request", 15, 700) + s.text(14, 46, "Plan A: there in 4 min", 14, 400, t["mute"])
    c += s.rect(14, 58, 162, 30, 8, t["ac"]) + s.text(95, 78, "Approve", 15, 700, t["on"], "middle")
    ok = s.rect(14, 58, 162, 30, 8, t["good"]) + s.text(95, 78, "Approved", 15, 700, t["on"], "middle")
    c += s.g(ok, s.show(50, 100, fade=1))
    cur = s.path("M0 0V20L5 15L9 24L13 22L9 14H16Z", t["panel"], 1.5, t["ink"])
    c += s.g(cur, s.a({"0,34": "transform:translate(60px,70px);opacity:0", "37": "opacity:1", "46,54": "transform:translate(0,0);opacity:1", "58,100": "transform:translate(0,0);opacity:0"}, ease="ease-in-out"), 134, 72, extra='opacity="0"')
    o += s.g(c, s.show(24, 97), 160, 20)
    return o


def medguard(s):
    t = s.t
    red, wood = "#c8262d", "#f4f1ec"
    x, y = 34, 14
    o = s.rect(x, y, 196, 232, 8, wood, t["obj2"], 2) + s.rect(x, y, 196, 92, 8, red) + s.rect(x, y + 80, 196, 14, 0, red)
    o += s.rect(x + 18, y + 20, 84, 50, 6, "#0b1220") + s.text(x + 60, y + 52, "08:00", 22, 700, "#7dd3fc", "middle")
    for i in range(12):
        o += s.rect(x + 122 + i % 3 * 19, y + 16 + i // 3 * 16, 15, 12, 3, "#1f2937")
    n = ["1", "2", "3", "4"]
    for i in range(4):
        yy = y + 98 + i * 33
        d = s.rect(0, 0, 184, 29, 4, "#ffffff", "#b8b2a8", 1.5) + s.text(22, 20, n[i], 14, 700, "#57534e", "middle") + s.circ(92, 14.5, 5, "#78716c")
        if i == 1:
            led = s.circ(160, 14.5, 7, "#16a34a", cls=s.a({"0,100": "opacity:1", "50": "opacity:.15"}, .9))
            pills = "".join(s.g(s.rect(-9, -5, 18, 10, 5, c), x=108 + k * 22, y=-3 + (k % 2) * 3) for k, c in enumerate(["#f59e0b", "#0ea5e9", "#ef4444"]))
            o += s.g(s.g(pills, s.a({"0,40": "opacity:0", "43,64": "opacity:1", "67,100": "opacity:0"}), extra='opacity="0"') + s.rect(0, 0, 184, 29, 4, "#ffffff", "#b8b2a8", 1.5) + d + led, s.a({"0,36": "transform:translateX(0)", "44,62": "transform:translateX(66px)", "70,100": "transform:translateX(0)"}, ease="ease-in-out"), x + 6, yy)
        else:
            o += s.g(d + s.circ(160, 14.5, 7, "#d6d3d1"), x=x + 6, y=yy)
    # alarm waves
    for i in range(3):
        o += s.path(f"M{x+208+i*13} {y+30-i*7}q{8+i*3} {16+i*6} 0 {32+i*14}", t["ac"], 3.5, cls=s.a({"0,100": "opacity:.1", f"{25+i*20}": "opacity:1"}, 1.1))
    # messages
    def msg(yy, a, col, icon, h, sub):
        ic = s.circ(24, 27, 14, col) + s.path(icon, "#ffffff", 3)
        return s.g(s.rect(0, 0, 200, 54, 12, t["panel"], t["line"]) + ic + s.text(48, 24, h, 16, 700) + s.text(48, 43, sub, 14, 400, t["mute"]),
                   s.a({f"0,{a}": "opacity:0;transform:translateY(10px)", f"{a+4},96": "opacity:1;transform:translateY(0)", "100": "opacity:0"}), 312, yy)
    o += msg(22, 2, t["ac"], "M24 18V27L30 31", "Medicine time", "Open drawer 2")
    o += msg(100, 42, t["good"], "M17 27L22 32L31 22", "Right drawer", "Type the amount")
    o += msg(178, 70, t["warn"], "M24 19V28M24 34V34.2", "Count saved", "12 left in drawer 2")
    return o


def scale(s):
    t = s.t
    o = s.path("M10 236H510", t["line"], 2)
    # camera arm
    o += s.path("M46 214V40Q46 26 60 26H138", t["obj2"], 12) + s.rect(116, 18, 52, 30, 8, t["obj"], t["obj2"], 2) + s.circ(142, 48, 8, t["deep"], t["ac"], 3)
    o += s.path("M142 54L82 168H202Z", None, 0, t["ac"], cls=s.a({"0,34": "opacity:0", "40": "opacity:.34", "46": "opacity:.12", "52": "opacity:.34", "60,100": "opacity:0"}), extra='opacity=".16"')
    # base
    o += s.path("M66 184H218L236 236H48Z", t["obj2"], 2, t["obj"]) + s.rect(56, 170, 172, 15, 6, t["ac"])
    o += s.rect(98, 196, 88, 30, 6, "#0b1220")
    for a, b, v in ((0, 20, "0 g"), (22, 25, "168 g"), (27, 30, "149 g"), (32, 100, "152 g")):
        c = s.a({**({f"0,{a-.1}": "opacity:0"} if a else {}), f"{a},{b}": "opacity:1", **({f"{b+.1},100": "opacity:0"} if b < 100 else {})})
        # without motion only the settled weight shows
        o += f'<g opacity="{1 if b == 100 else 0}" class="{c}">{s.text(142, 218, v, 19, 700, "#7dd3fc", "middle")}</g>'
    ap = s.path("M0 8C-8 2-30 4-28 28C-26 48-12 56 0 50C12 56 26 48 28 28C30 4 8 2 0 8Z", None, 0, "#dc2626") + s.path("M0 8Q0-4 6-10", "#7c4a1e", 4) + s.path("M4 0Q14-14 26-8Q18 4 4 0Z", None, 0, "#22c55e") + s.path("M-17 22Q-16 14-9 12", "#ffffff", 4, extra='opacity=".55"')
    o += s.g(ap, s.a({"0,4": "transform:translateY(-150px);opacity:0", "10": "opacity:1", "20": "transform:translateY(0)", "23": "transform:translateY(-9px)", "26,96": "transform:translateY(0);opacity:1", "100": "opacity:0"}, ease="ease-in"), 142, 117)
    # camera box
    o += s.path("M104 130V112H122M162 112H180V130M180 158V168M104 168V158", t["warn"], 3.5, cls=s.show(40, 95))
    # app
    o += s.rect(300, 12, 196, 236, 20, t["deep"], t["obj2"], 2) + s.rect(308, 20, 180, 220, 13, t["panel"])
    o += s.g(s.text(16, 0, "Is this an apple?", 16, 700) + s.rect(16, 14, 72, 30, 9, t["ac"]) + s.text(52, 34.5, "Yes", 15, 700, t["on"], "middle") + s.rect(96, 14, 68, 30, 9, "none", t["line"]) + s.text(130, 34.5, "Change", 14, 400, t["mute"], "middle"), s.show(44, 97), 308, 52)
    o += s.g(s.circ(0, 0, 20, "none", t["ac"], 3), s.a({"0,56": "opacity:0;transform:scale(.4)", "59": "opacity:1", "65,100": "opacity:0;transform:scale(1.5)"}), 360, 81, extra='opacity="0"')
    for i, (n, f, c) in enumerate((("Energy", .34, t["ac"]), ("Carbs", .5, t["warn"]), ("Protein", .1, t["good"]), ("Fat", .08, "#0ea5e9"))):
        y = 124 + i * 29
        o += s.text(324, y, n, 14, 400, t["mute"]) + s.rect(324, y + 6, 148, 8, 4, t["soft"])
        o += s.g(s.rect(0, 0, round(148 * f), 8, 4, c), s.a({f"0,{64+i*2}": "transform:scaleX(0)", f"{74+i*2},97": "transform:scaleX(1)", "100": "transform:scaleX(0)"}, ease="ease-out"), 324, y + 6)
    return o


def mdds(s):
    t = s.t
    o = ""
    rows = [("Heart", "M-13 0H-6L-2-10L4 10L8 0H13"), ("Diabetes", "M0-12C8-2 10 2 10 5A10 10 0 0 1-10 5C-10 2-8-2 0-12Z"), ("Kidney", "M4-12C-10-14-12 12 2 12C10 12 8 4 4 1C8-2 12-10 4-12Z"), ("Brain MRI", None)]
    for i, (n, ic) in enumerate(rows):
        y = 12 + i * 62
        a = 4 + i * 6
        o += s.rect(6, y, 138, 48, 12, t["panel"], t["line"])
        if ic:
            o += s.g(s.path(ic, t["ac"], 3), s.a({"0,100": "transform:scale(1)", "50": "transform:scale(1.14)"}, 1.2 + i * .3, "ease-in-out"), 30, y + 24)
        else:
            o += s.circ(30, y + 24, 13, "none", t["ac"], 3) + s.path("M30 12V36M22 18q6 5 0 12M38 18q-6 5 0 12", t["ac"], 2, extra=f'transform="translate(0 {y})"')
        o += s.text(52, y + 30, n, 16, 700)
        d = f"M144 {y+24}C178 {y+24} 176 130 208 130"
        o += s.path(d, t["line"], 2.5) + s.follow(s.circ(0, 0, 6, t["ac"], cls=s.show(a, a + 16)), d, a, a + 18)
    ring = s.a({"0": "transform:rotate(0)", "100": "transform:rotate(360deg)"}, 7)
    o += s.g(s.circ(0, 0, 47, "none", t["ac"], 3).replace("/>", ' stroke-dasharray="20 9.5"/>'), ring, 256, 130) + s.circ(256, 130, 38, t["ac"])
    o += s.text(256, 128, "5", 27, 700, t["on"], "middle") + s.text(256, 146, "models", 14, 400, t["on"], "middle")
    o += s.path("M304 130H330", t["line"], 2.5) + s.follow(s.circ(0, 0, 6, t["ac"], cls=s.show(38, 46)), "M304 130H330", 38, 46)
    # result with reasons
    o += s.rect(332, 12, 180, 234, 14, t["panel"], t["line"]) + s.text(350, 40, "Your result", 17, 700)
    # MRI slice with outline
    o += s.rect(350, 52, 144, 82, 8, "#0b1014") + s.path("M422 58C396 56 386 78 390 98C394 120 408 128 422 128C436 128 450 120 454 98C458 78 448 56 422 58Z", "#9aa4ad", 2.5, "#3b444c")
    o += s.path("M422 62V124M404 74q10 6 2 16q-8 8 4 16M440 74q-10 6-2 16q8 8-4 16", "#7b858e", 2)
    o += s.draw("M430 84C440 76 452 86 446 96C442 106 428 104 426 96C424 90 426 87 430 84Z", 46, 60, "#fbbf24", 3.5)
    o += s.path("M350 0H494", "#5eead4", 2, cls=s.a({"0,44": "transform:translateY(54px);opacity:0", "46": "opacity:1", "58": "transform:translateY(132px);opacity:1", "60,100": "transform:translateY(132px);opacity:0"}), extra='opacity="0"')
    o += s.text(350, 160, "Why this result", 14, 400, t["mute"])
    for i, f in enumerate((.92, .66, .4)):
        o += s.rect(350, 172 + i * 22, 144, 11, 5.5, t["soft"]) + s.g(s.rect(0, 0, round(144 * f), 11, 5.5, t["ac"]), s.a({f"0,{66+i*3}": "transform:scaleX(0)", f"{76+i*3},97": "transform:scaleX(1)", "100": "transform:scaleX(0)"}, ease="ease-out"), 350, 172 + i * 22)
    return o


def gradtrack(s):
    t = s.t
    o = ""
    xs = [36, 148, 260, 372, 484]
    o += s.path("M36 34H484", t["line"], 5) + s.g(s.rect(0, -2.5, 448, 5, 2, t["ac"]), s.a({"0": "transform:scaleX(0)", "18,50": "transform:scaleX(.25)", "60,78": "transform:scaleX(.5)", "90,97": "transform:scaleX(1)", "100": "transform:scaleX(0)"}, ease="ease-in-out"), 36, 34)
    for i, (x, n) in enumerate(zip(xs, ("Proposal", "Design", "Build", "Report", "Final"))):
        a = [1, 16, 58, 84, 89][i]
        o += s.circ(x, 34, 13, t["panel"], t["line"], 3) + s.g(s.circ(0, 0, 13, t["ac"]) + s.path("M-5 0L-1 4L6-4", t["on"], 3), s.a({f"0,{a}": "transform:scale(0)", f"{a+4}": "transform:scale(1.2)", f"{a+6},97": "transform:scale(1)", "100": "transform:scale(0)"}), x, 34)
        o += s.text(min(max(x, 38), 484), 68, n, 14, 700 if i == 4 else 400, t["mute"], "middle")
    # two sides and a file that travels between them
    for x, n in ((14, "Student team"), (340, "Supervisor")):
        o += s.rect(x, 92, 166, 154, 14, t["panel"], t["line"]) + s.text(x + 83, 118, n, 16, 700, anchor="middle")
    for i, x in enumerate((52, 97, 142)):
        o += s.g(s.circ(0, 0, 11, t["soft"], t["ac"], 2) + s.path("M-17 34V28a17 15 0 0 1 34 0V34Z", t["ac"], 2, t["soft"]), s.a({"0,100": "transform:translateY(0)", "50": "transform:translateY(-4px)"}, 2.4, "ease-in-out", -i * .5), x, 192)
    o += s.circ(423, 184, 14, t["soft"], t["ac"], 2) + s.path("M400 230V222a23 18 0 0 1 46 0V230Z", t["ac"], 2, t["soft"])
    o += s.path("M188 142H332M332 200H188", t["line"], 2.5, dash="5 7")
    doc = s.rect(-17, -21, 34, 42, 5, t["ac"]) + s.path("M-9-9H9M-9 0H9M-9 9H3", t["on"], 2.5)
    o += s.g(doc, s.a({"0,2": "transform:translate(0,0);opacity:0", "5": "opacity:1", "20,26": "transform:translate(142px,0);opacity:1", "30": "transform:translate(142px,58px)", "46,50": "transform:translate(0,58px)", "54": "transform:translate(0,0)", "70,96": "transform:translate(142px,0);opacity:1", "100": "transform:translate(142px,0);opacity:0"}, ease="ease-in-out"), 189, 142)
    def tag(a, b, txt, col, y, still):
        w = len(txt) * 8.4 + 22
        return f'<g opacity="{still}" class="{s.show(a, b)}">' + s.rect(260 - w / 2, y, w, 26, 13, col) + s.text(260, y + 18, txt, 14, 700, "#ffffff", "middle") + "</g>"
    o += tag(6, 22, "Submitted", "#475569", 98, 0) + tag(30, 48, "Sent back", "#b45309", 208, 1) + tag(54, 68, "Version 2", "#475569", 98, 0) + tag(74, 96, "Approved", "#15803d", 98, 1)
    return o


def planner(s):
    t = s.t
    o = s.rect(10, 8, 322, 244, 16, t["panel"], t["line"]) + s.text(28, 36, "Today", 18, 700)
    for i, h in enumerate(("08", "10", "12", "14", "16", "18")):
        o += s.text(28, 66 + i * 34, h, 14, 400, t["mute"]) + s.path(f"M56 {61+i*34}H318", t["line"], 1)
    o += s.path("M60 0H318", t["bad"], 2.5, cls=s.a({"0": "transform:translateY(54px)", "100": "transform:translateY(240px)"}), extra='style="transform:translateY(146px)"')
    # fixed first
    for i, (y, h, n, c) in enumerate(((114, 26, "Prayer", t["warn"]), (166, 26, "Class", t["obj2"]), (218, 24, "Prayer", t["warn"]))):
        o += s.g(s.rect(0, 0, 244, h, 7, c, cls="") + s.text(14, h / 2 + 5, n, 14, 700, "#1b1f24"), s.a({f"0,{4+i*5}": "opacity:0", f"{8+i*5},96": "opacity:1", "100": "opacity:0"}), 66, y)
    # tasks slide into the gaps
    o += s.text(362, 36, "Tasks by score", 16, 700)
    for i, (n, sc, h, gy) in enumerate((("Report", "92", 42, 66), ("Study", "78", 20, 143), ("Gym", "61", 18, 196))):
        sy = 56 + i * 58
        o += s.rect(362, sy, 146, 44, 10, "none", t["line"], 1.5, extra='stroke-dasharray="4 5"')
        a = 38 + i * 13
        chip = s.g(s.rect(0, 0, 146, 44, 10, t["ac"]) + s.text(14, 28, n, 16, 700, t["on"]) + s.text(132, 28, sc, 16, 700, t["on"], "end"), s.a({"0,4": "opacity:0;transform:translate(0,0)", f"{10+i*4},{a}": "opacity:1;transform:translate(0,0)", f"{a+7}": f"opacity:1;transform:translate(-270px,{gy-sy}px)", f"{a+8},100": f"opacity:0;transform:translate(-270px,{gy-sy}px)"}, ease="ease-in-out"), 362, sy, extra='opacity="0"')
        o += f"{chip}" + s.g(s.rect(0, 0, 244, h, 7, t["ac"]) + s.text(14, h / 2 + 5, n, 14, 700, t["on"]) + s.text(232, h / 2 + 5, sc, 14, 700, t["on"], "end"), s.a({f"0,{a+6}": "opacity:0", f"{a+8},96": "opacity:1", "100": "opacity:0"}), 66, gy)
    o += s.g(s.rect(0, 0, 146, 36, 18, t["good"]) + s.text(73, 24, "Accept plan", 16, 700, "#ffffff" if not t["dark"] else "#0d1117", "middle"), s.a({"0,80": "transform:scale(.9);opacity:.25", "86": "transform:scale(1.06);opacity:1", "90,96": "transform:scale(1);opacity:1", "100": "transform:scale(.9);opacity:.25"}), 362, 214)
    return o


def _routes():
    d = W + "/Egypt-Smart-City-Digital-Twin/backend/app/data/nasr_city/outputs/"
    return [json.load(open(d + f"demo_route_top_rain_{k}.geojson"))["features"][0]["geometry"]["coordinates"] for k in ("normal", "safe")], json.load(open(d + "top_rain_event_risk.geojson"))["features"]


def geo(s):
    t = s.t
    (nr, sr), zones = _routes()
    xs = [p[0] for p in nr + sr]; ys = [p[1] for p in nr + sr]
    k = math.cos(math.radians(30.06))
    sc = min(300 / ((max(xs) - min(xs)) * k), 196 / (max(ys) - min(ys)))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    pr = lambda p: (342 + (p[0] - cx) * k * sc, 134 - (p[1] - cy) * sc)
    o = f'<clipPath id="mp"><rect x="8" y="8" width="504" height="244" rx="14"/></clipPath>' + s.rect(8, 8, 504, 244, 14, t["panel"], t["line"])
    val = lambda f: next((f["properties"][q] for q in ("y_pred", "risk_score", "predicted_risk_score", "mean_predicted_score") if q in f["properties"]), .5)
    v = sorted(val(f) for f in zones)
    z = {}
    for f in zones:
        g = f["geometry"]; rings = [g["coordinates"][0]] if g["type"] == "Polygon" else [q[0] for q in g["coordinates"]]
        for ring in rings:
            pts = [pr(p) for p in ring]
            if any(-40 < x < 560 and -40 < y < 300 for x, y in pts):
                r = sum(q <= val(f) for q in v) / len(v)
                z.setdefault(min(int(r * 4), 3), []).append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z")
    zz = ""
    for q, ds in sorted(z.items()):
        zz += s.path("".join(ds), t["panel"], 1.5, t["ac"], extra=f'opacity="{(.1,.24,.42,.66)[q]}"')
    rain = "".join(s.path(f"M{(i*47)%540} {-30+(i*83)%260}l-5 16", t["ac"], 2.5) for i in range(30))
    rn = s.g(rain, s.a({"0": "transform:translate(0,0)", "100": "transform:translate(-26px,83px)"}, .9), extra='opacity=".55"') 
    dn, ds = ("M" + "L".join(f"{pr(p)[0]:.1f} {pr(p)[1]:.1f}" for p in r) for r in (nr, sr))
    o += f'<g clip-path="url(#mp)">{zz}<g class="{s.a({"0,4": "opacity:0", "10,30": "opacity:1", "44,100": "opacity:.35"})}">{rn}</g>'
    o += s.path(dn, t["panel"], 8) + s.path(ds, t["panel"], 8) + s.draw(dn, 34, 50, t["bad"], 4) + s.draw(ds, 64, 80, t["good"], 5)
    car = s.rect(-13, -8, 26, 16, 5, "#ffffff", "#1b1f24", 2) + s.path("M-4 0H4M0-4V4", "#dc2626", 3)
    o += s.follow(s.g(car, s.show(80, 98)), ds, 81, 97) + "</g>"
    (ax, ay), (bx, by) = pr(sr[0]), pr(sr[-1])
    o += s.circ(round(ax), round(ay), 9, t["ink"], t["panel"], 3) + s.circ(round(bx), round(by), 12, "#dc2626", "#ffffff", 3) + s.path(f"M{bx-5:.0f} {by:.0f}h10m-5-5v10", "#ffffff", 3)
    for y, a, c, h, sub in ((22, 48, t["bad"], "Usual route", "90 risky segments"), (82, 78, t["good"], "Safer route", "57 risky segments")):
        o += s.g(s.rect(0, 0, 162, 50, 11, t["panel"], t["line"]) + s.rect(11, 12, 6, 26, 3, c) + s.text(27, 22, h, 15, 700) + s.text(27, 40, sub, 14, 400, t["mute"]), s.a({f"0,{a}": "opacity:0", f"{a+3},97": "opacity:1", "100": "opacity:0"}), 22, y)
    return o


SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def digit(s, x, y, d, col):
    g = {"a": "M6 2H26", "b": "M28 5V25", "c": "M28 33V53", "d": "M6 56H26", "e": "M4 33V53", "f": "M4 5V25", "g": "M6 29H26"}
    return s.g("".join(s.path(p, col if k in SEG[d] else "#2b1113", 5.5) for k, p in g.items()), x=x, y=y)


def alu(s):
    t = s.t
    cases = [("9 + 5 = 14", "1001", "0101", "14", 0), ("9 − 5 = 4", "1001", "0101", "4", 1), ("9 AND 5 = 1", "1001", "0101", "1", 2)]
    seq = lambda i: s.a({**({f"0,{i*33.33-.5:.2f}": "opacity:0"} if i else {}), f"{i*33.33:.2f},{i*33.33+32.8:.2f}": "opacity:1", **({f"{i*33.33+33.3:.2f},100": "opacity:0"} if i < 2 else {})})
    late = lambda i: s.a({f"0,{i*33.33+15:.2f}": "opacity:0", f"{i*33.33+17:.2f},{i*33.33+32.8:.2f}": "opacity:1", **({f"{i*33.33+33.3:.2f},100": "opacity:0"} if i < 2 else {})})
    o = ""
    for yy, n, bits in ((18, "A", "1001"), (150, "B", "0101")):
        o += s.text(8, yy + 47, n, 24, 700, t["ac"]) + s.rect(34, yy + 10, 112, 58, 8, "#c62828")
        for i, b in enumerate(bits):
            o += s.rect(44 + i * 25, yy + 19, 17, 40, 4, "#7f1d1d") + s.rect(46 + i * 25, yy + (21 if b == "1" else 42), 13, 15, 3, "#ffffff")
            o += s.text(52.5 + i * 25, yy + 88, b, 16, 700, t["ink"] if b == "1" else t["mute"], "middle")
    # wires with moving bits
    for i in range(4):
        col = ["#ef4444", "#f59e0b", "#22c55e", "#3b82f6"][i]
        for yy, bits in ((18, "1001"), (150, "0101")):
            y0 = yy + 24 + i * 10
            d = f"M146 {y0}C176 {y0} 174 {100+i*18} 204 {100+i*18}"
            o += s.path(d, col, 3)
            if bits[i] == "1":
                o += f'<g class="{s.a({"0": "offset-distance:0%;opacity:1", "38": "offset-distance:100%;opacity:1", "40,100": "offset-distance:100%;opacity:0"}, s.T/3)}" style="offset-path:path(\'{d}\');offset-distance:40%">{s.circ(0, 0, 6, t["ink"], t["bg"], 2)}</g>'
    # chip
    o += s.rect(204, 76, 112, 108, 8, "#1f2430", t["obj2"], 1.5) + s.path("M248 76a12 9 0 0 0 24 0", t["obj2"], 1.5, t["bg"])
    for i in range(6):
        o += s.rect(212 + i * 17, 68, 9, 8, 1, t["obj2"]) + s.rect(212 + i * 17, 184, 9, 8, 1, t["obj2"])
    for i, op in enumerate(("+", "−", "AND")):
        o += f'<g opacity="{int(i==0)}" class="{seq(i)}">' + s.text(260, 146 if i < 2 else 139, op, 48 if i < 2 else 30, 700, "#ffffff", "middle") + "</g>"
    o += s.path("M316 130H352", "#a855f7", 4) + s.follow(s.circ(0, 0, 6, t["ink"], t["bg"], 2), "M316 130H352", 0, 100, s.T / 3)
    # displays
    o += s.rect(352, 70, 152, 120, 10, "#12090a", t["obj2"], 2)
    for i, (q, _, _, r, _) in enumerate(cases):
        dg = (digit(s, 0, 0, r[0], "#ff3b30") if len(r) == 2 else "") + digit(s, 50, 0, r[-1], "#ff3b30")
        o += f'<g opacity="{int(i==0)}" class="{late(i)}">{s.g(dg, x=388, y=101)}</g>'
        o += f'<g opacity="{int(i==0)}" class="{seq(i)}">{s.text(428, 224, q, 20, 700, anchor="middle")}</g>'
    return o


def mango(s):
    t = s.t
    sky, gr, soil = (("#0f2540", "#2f7d4f", "#5b3a22") if t["dark"] else ("#cdeafd", "#4caf50", "#9a6236"))
    o = f'<clipPath id="mg"><rect x="8" y="8" width="504" height="244" rx="14"/></clipPath><g clip-path="url(#mg)">' + s.rect(8, 8, 504, 244, 0, sky)
    o += s.circ(440, 58, 24, "#ffd54a") 
    cl = "".join(s.path(f"M{x} {y}a14 14 0 0 1 4-27a20 20 0 0 1 38-3a15 15 0 0 1 6 30Z", None, 0, "#ffffff", extra='opacity=".85"' if not t["dark"] else 'opacity=".25"') for x, y in ((60, 74), (260, 56), (460, 82), (580, 74), (780, 56), (980, 82)))
    o += s.g(cl, s.a({"0": "transform:translateX(0)", "100": "transform:translateX(-520px)"}, 26))
    hill = "".join(s.path(f"M{x} 214Q{x+90} 110 {x+190} 214Z", None, 0, gr, extra='opacity=".4"') for x in (-20, 170, 340, 500, 690, 860))
    o += s.g(hill, s.a({"0": "transform:translateX(0)", "100": "transform:translateX(-520px)"}, 13))
    w = ""
    for off in (0, 720):
        w += s.rect(off, 210, 330, 50, 0, soil) + s.rect(off, 204, 330, 13, 4, gr) + s.rect(off + 410, 210, 311, 50, 0, soil) + s.rect(off + 410, 204, 311, 13, 4, gr)
        w += s.rect(off + 500, 142, 96, 17, 5, "#c8471b") + "".join(s.path(f"M{off+500+k*24} 142V159", "#8f2f10", 2) for k in (1, 2, 3))
        for q, (x, y) in enumerate(((345, 108), (370, 92), (395, 108), (525, 112), (560, 112), (180, 172), (212, 172))):
            w += s.g(s.g(s.circ(0, 0, 10, "#ffc107", "#b27a00", 3), s.a({"0,100": "transform:scaleX(1)", "50": "transform:scaleX(.15)"}, 1, "ease-in-out")), x=off + x, y=y)
        w += s.path(f"M{off+660} 204l7-26l8 16l7-24l8 24l7-16l6 26Z", None, 0, "#ff7a1a", cls=s.a({"0,100": "opacity:1", "50": "opacity:.65"}, .4))
    o += s.g(w, s.a({"0": "transform:translateX(0)", "100": "transform:translateX(-720px)"}, 6))
    # hero (own drawing): jumps the gap, the platform and the flame
    lg = lambda d: s.a({"0,100": "transform:rotate(32deg)", "50": "transform:rotate(-32deg)"}, .44, "ease-in-out", d)
    h = s.g(s.rect(-4, 0, 8, 17, 3, "#1e3a8a"), lg(0), -5, -17) + s.g(s.rect(-4, 0, 8, 17, 3, "#1d4ed8"), lg(-.22), 5, -17)
    h += s.rect(-14, -45, 28, 31, 9, "#f97316") + s.circ(0, -56, 14, "#ffd7a8") + s.path("M-15-58a15 15 0 0 1 29-3l7 1v4H-15Z", None, 0, "#15803d") + s.circ(6, -54, 2.4, "#1b1f24")
    j = {"0": 0, "30": 0, "38": -62, "42": -74, "46": -62, "54": 0, "56": 0, "60.5": -78, "64": -90, "68": -62, "78": 0, "79": 0, "84.5": -58, "91": 0, "100": 0}
    o += s.g(h, s.a({k: f"transform:translateY({v}px)" for k, v in j.items()}, 6), 122, 205) + "</g>"
    return o


ALIEN = [["00100100", "00011000", "01111110", "11011011", "11111111", "10111101", "00100100"], ["00011000", "00111100", "01111110", "11011011", "11111111", "01011010", "10000001"], ["01000010", "10111101", "11111111", "11011011", "11111111", "01100110", "11000011"]]


def invaders(s):
    t = s.t
    o = f'<clipPath id="iv"><rect x="8" y="8" width="504" height="244" rx="14"/></clipPath>' + s.rect(8, 8, 504, 244, 14, "#0b0a1f", t["line"]) + '<g clip-path="url(#iv)">'
    for i in range(34):
        o += s.circ(14 + i * 97 % 494, 14 + i * 53 % 230, 1 + i % 2 * .6, "#ffffff", cls=s.a({"0,100": "opacity:.75", "50": "opacity:.15"}, 2 + i % 3, delay=-(i % 5) * .5))
    al = ""
    cols = ["#fbbf24", "#a78bfa", "#4ade80"]
    hit = {(2, 4): 20, (2, 2): 48, (1, 4): 74}
    for r in range(3):
        for c in range(7):
            d = "".join(f"M{x*3.4:.1f} {y*3.4:.1f}h3.4v3.4h-3.4Z" for y, row in enumerate(ALIEN[r]) for x, b in enumerate(row) if b == "1")
            cl = ""
            if (r, c) in hit:
                h = hit[(r, c)]
                cl = s.a({f"0,{h}": "opacity:1", f"{h+.5},100": "opacity:0"})
            al += s.g(s.path(d, None, 0, cols[r]), cl, 74 + c * 50, 46 + r * 36)
    st = {}
    pos = [0, 14, 28, 14, 0, -14, -28, -14]
    for i, p in enumerate(pos):
        st[f"{i*12.5}"] = f"transform:translateX({p}px)"
    st["100"] = "transform:translateX(0)"
    o += s.g(al, s.a(st, ease="step-end"))
    # mystery ship
    ms = s.path("M0 10Q22-10 44 10L36 18H8Z", None, 0, "#f43f5e") + "".join(s.circ(12 + k * 10, 11, 2.2, "#ffffff") for k in range(3))
    o += s.g(ms, s.a({"0,30": "transform:translateX(-90px)", "62,100": "transform:translateX(560px)"}), 0, 20, extra='style="transform:translateX(420px)"')
    # shields lose blocks
    for i in range(4):
        x0 = 56 + i * 116
        for y in range(4):
            for x in range(9):
                if (y == 3 and 2 < x < 6) or (y == 0 and x in (0, 8)):
                    continue
                cl = s.a({"0,34": "opacity:1", "35,97": "opacity:0", "100": "opacity:1"}) if i == 1 and y < 2 and x in (5, 6, 7) else ""
                o += s.rect(x0 + x * 6, 176 + y * 6, 6, 6, 0, "#38bdf8", cls=cl)
    # alien shot into the shield
    o += s.g(s.rect(-2, 0, 4, 14, 2, "#fb7185"), s.a({"0,26": "transform:translateY(0);opacity:0", "26.5": "opacity:1", "34.5": "transform:translateY(38px);opacity:1", "35,100": "opacity:0;transform:translateY(38px)"}), 211, 140, extra='opacity="0"')
    # ship and shots timed to the hits
    mv = {"0": 288, "14": 302, "20": 302, "38": 160, "43": 160, "66": 260, "70": 260, "96": 288, "100": 288}
    ship = s.path("M-20 14V6L-14 0H-5V-8L0-14L5-8V0H14L20 6V14Z", None, 0, "#e2e8f0") + s.rect(-4, 14, 8, 6, 2, "#fb923c", cls=s.a({"0,100": "opacity:1", "50": "opacity:.3"}, .25))
    o += s.g(ship, s.a({k: f"transform:translateX({v}px)" for k, v in mv.items()}, ease="ease-in-out"), 0, 228, extra='style="transform:translateX(288px)"')
    for h, x, y in ((20, 302, 132), (48, 160, 132), (74, 260, 96)):
        o += s.g(s.rect(-2, -14, 4, 16, 2, "#fde047"), s.a({f"0,{h-5}": "transform:translateY(0);opacity:0", f"{h-4.8}": "opacity:1", f"{h}": f"transform:translateY({y-214}px);opacity:1", f"{h+.3},100": f"transform:translateY({y-214}px);opacity:0"}), x, 214, extra='opacity="0"')
        o += s.g("".join(s.path(f"M{9*math.cos(q*1.047):.0f} {9*math.sin(q*1.047):.0f}L{18*math.cos(q*1.047):.0f} {18*math.sin(q*1.047):.0f}", "#fde047", 3) for q in range(6)), s.a({f"0,{h}": "transform:scale(.3);opacity:0", f"{h+.4}": "opacity:1", f"{h+4},100": "transform:scale(1.3);opacity:0"}), x, y - 8, extra='opacity="0"')
    return o + "</g>"


def pong(s):
    t = s.t
    o = s.rect(8, 8, 504, 244, 14, "#0f3d2f", t["line"]) + s.path("M260 20V240", "#ffffff", 3, dash="8 12", extra='opacity=".45"') + s.circ(260, 130, 42, "none", "#ffffff", 2).replace("/>", ' opacity=".25"/>')
    xL, xR = 46, 474
    ys = [130, 60, 190, 90, 210, 130]
    b, L, R = {}, {}, {}
    n = len(ys) - 1
    # five straight flights with a bounce off the top or bottom in between
    pts = [(xL, 130), (260, 22), (xR, 130), (xL, 200), (280, 238), (xR, 170), (xL, 60), (150, 22), (xR, 120), (xL, 130)]
    dist = [0]
    for p, q in zip(pts, pts[1:]):
        dist.append(dist[-1] + math.dist(p, q))
    for (x, y), d in zip(pts, dist):
        k = P(100 * d / dist[-1])
        b[k] = f"transform:translate({x}px,{y}px)"
        (L if x == xL else R if x == xR else {})[k] = f"transform:translateY({min(max(y, 48), 212)}px)"
    first = R[next(iter(R))]
    R = {"0": R[list(R)[-1]], **R, "100": R[list(R)[-1]]}
    for tr in range(3, 0, -1):
        o += s.g(s.circ(0, 0, 9 - tr, "#ffffff"), s.a(b, 7, delay=.05 * tr - 7), extra=f'opacity="{.5-tr*.13:.2f}" style="transform:translate({200+tr*12}px,{110-tr*7}px)"')
    o += s.g(s.circ(0, 0, 9, "#fde047"), s.a(b, 7, delay=-7)).replace('<g class', '<g style="transform:translate(200px,110px)" class')
    o += s.g(s.rect(-6, -34, 12, 68, 6, "#ffffff"), s.a(L, 7, "ease-in-out", -7), 32).replace('<g class', '<g style="transform:translateY(130px)" class')
    o += s.g(s.rect(-6, -34, 12, 68, 6, "#6ee7b7"), s.a(R, 7, "ease-in-out", -7), 488).replace('<g class', '<g style="transform:translateY(120px)" class')
    o += s.text(200, 52, "You", 17, 700, "#ffffff", "middle") + s.text(326, 52, "Computer", 17, 700, "#6ee7b7", "middle")
    return o


def admission(s):
    t = s.t
    def bub(x, y, w, txt, mine, a):
        return s.g(s.rect(0, 0, w, 38, 14, t["ac"] if mine else t["panel"], None if mine else t["line"]) + s.text(w / 2, 25, txt, 16, 700 if mine else 400, t["on"] if mine else t["ink"], "middle"),
                   s.a({f"0,{a}": "opacity:0;transform:translateY(12px)", f"{a+4},96": "opacity:1;transform:translateY(0)", "100": "opacity:0"}), x, y)
    o = bub(6, 14, 218, "What is your full name?", False, 2) + bub(92, 62, 160, "Sara Ahmed", True, 14)
    o += bub(6, 118, 218, "Your mobile number?", False, 36) + bub(92, 166, 160, "0100 000 0000", True, 48)
    dots = "".join(s.circ(20 + i * 16, 19, 5, t["mute"], cls=s.a({"0,60,100": "transform:translateY(0)", "30": "transform:translateY(-6px)"}, 1, delay=i * .15)) for i in range(3))
    o += s.g(s.rect(0, 0, 74, 38, 14, t["panel"], t["line"]) + dots, s.show(66, 97), 6, 216)
    # form
    o += s.rect(290, 10, 222, 240, 14, t["panel"], t["line"]) + s.text(308, 40, "Registration form", 17, 700)
    def field(y, lab, v, a, rtl=False):
        r = s.text(308, y, lab, 14, 400, t["mute"]) + s.rect(308, y + 7, 186, 30, 7, t["bg"], t["line"])
        val = s.text(484 if rtl else 318, y + 28, v, 15, 700, anchor="end" if rtl else "start")
        if rtl:
            s.chars[700] -= set(v) - set(" ")
        ck = s.path(f"M{322 if rtl else 474} {y+22}l4 5l8-10", t["good"], 3)
        return r + f'<g class="{s.a({f"0,{a}": "opacity:0", f"{a+3},96": "opacity:1", "100": "opacity:0"})}">{val}{ck}</g>'
    o += field(64, "Name in English", "Sara Ahmed", 24) + field(116, "Name in Arabic", "سارة أحمد", 28, True) + field(168, "Mobile", "0100 000 0000", 58)
    o += s.rect(308, 220, 186, 9, 4.5, t["soft"]) + s.g(s.rect(0, 0, 186, 9, 4.5, t["ac"]), s.a({"0,24": "transform:scaleX(.02)", "32,58": "transform:scaleX(.1)", "64,70": "transform:scaleX(.16)", "88,96": "transform:scaleX(1)", "100": "transform:scaleX(.02)"}, ease="ease-in-out"), 308, 220)
    o += s.text(401, 246, "39 fields", 13, 400, t["mute"], "middle")
    return o


def bmo(s):
    t = s.t
    o = ""
    # devices
    o += s.rect(16, 34, 46, 78, 9, t["panel"], t["ac"], 3) + s.circ(39, 102, 3, t["ac"]) + s.rect(8, 150, 92, 58, 7, t["panel"], t["ac"], 3) + s.path("M2 216H106", t["ac"], 5)
    o += s.text(54, 244, "Your devices", 15, 700, anchor="middle")
    # server, small face
    o += s.rect(178, 66, 124, 128, 18, t["ac"]) + s.rect(192, 80, 96, 60, 10, "#0b1f1c")
    bl = s.a({"0,46,54,100": "transform:scaleY(1)", "50": "transform:scaleY(.1)"}, 4)
    o += s.g(s.circ(0, 0, 5, "#7ff0dc"), bl, 222, 104) + s.g(s.circ(0, 0, 5, "#7ff0dc"), bl, 258, 104) + s.path("M228 118Q240 128 252 118", "#7ff0dc", 3.5)
    for i in range(3):
        o += s.circ(212 + i * 28, 168, 7, t["on"], cls=s.a({"0,100": "opacity:1", "50": "opacity:.25"}, 1.5, delay=-i * .5))
    o += s.text(240, 220, "Always-on server", 15, 700, anchor="middle") + s.text(240, 240, "accounts, memory", 14, 400, t["mute"], "middle")
    # model computer
    fan = lambda x: s.g("".join(f'<path transform="rotate({k*60})" d="M0 0Q8-6 6-15Q-2-14 0 0Z" fill="{t["ac"]}"/>' for k in range(6)), s.a({"0": "transform:rotate(0)", "100": "transform:rotate(360deg)"}, 1.4), x, 40)
    o += s.rect(388, 10, 124, 60, 9, t["panel"], t["line"], 2) + s.circ(420, 40, 20, t["soft"]) + s.circ(480, 40, 20, t["soft"]) + fan(420) + fan(480)
    o += s.text(450, 92, "Language models", 15, 700, anchor="middle")
    # approval
    o += s.rect(388, 140, 124, 104, 12, t["panel"], t["line"], 2) + s.text(450, 164, "Risky tool", 15, 700, anchor="middle")
    lock = s.a({"0,72": "transform:translateY(0) rotate(0)", "77,96": "transform:translateY(-3px) rotate(-28deg)", "100": "transform:rotate(0)"})
    o += s.g(s.path("M0 0V-9a9 9 0 0 1 18 0V0", t["warn"], 4), lock, 441, 196) + s.rect(436, 194, 28, 21, 5, t["warn"])
    o += s.g(s.rect(0, 0, 100, 22, 11, t["good"]) + s.text(50, 15.5, "You approve", 13, 700, "#0d1117" if t["dark"] else "#ffffff", "middle"), s.show(72, 97), 400, 219)
    # traffic
    p1, p2, p3 = "M108 178C140 178 146 130 178 130", "M302 110C346 110 344 40 388 40", "M302 150C346 150 344 192 388 192"
    p0 = "M62 74C120 74 130 112 178 112"
    for p in (p0, p1, p2, p3):
        o += s.path(p, t["line"], 2.5, dash="5 7")
    dot = s.circ(0, 0, 7, t["ac"], t["bg"], 2)
    for p, a, b in ((p0, 2, 14), (p2, 18, 30), (p1, 52, 60), (p3, 62, 71)):
        o += s.follow(s.g(dot, s.show(a + 2, b, fade=1)), p, a, b)
    o += s.follow(s.g(dot, s.show(37, 46, fade=1)), "M388 40C344 40 346 110 302 110", 35, 46)
    return o


def _person(s, x, y, fill, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<g{c} fill="{fill}"><circle cx="{x}" cy="{y}" r="3.6"/><rect x="{x-4}" y="{y+5}" width="8" height="10" rx="3.5"/></g>'


def titanic(s):
    t = s.t
    o = ""
    for k, (x0, n, v) in enumerate(((8, "Women", 74), (268, "Men", 19))):
        o += s.text(x0, 24, n, 17, 700) + s.text(x0 + 236, 24, f"{v}% survived", 17, 700, t["ac"], "end")
        for i in range(100):
            x, y = x0 + 6 + i % 20 * 12, 44 + i // 20 * 21
            o += _person(s, x, y, t["soft"] if t["dark"] else "#cfd6df")
            if i < v:
                o += _person(s, x, y, t["ac"], s.a({f"0,{2+i//5*2}": "opacity:0", f"{4+i//5*2},96": "opacity:1", "100": "opacity:0"}))
    # ship and sea
    sea, hull = ("#16324f", "#0b1622") if t["dark"] else ("#a9cbe8", "#1e3a5f")
    wave = lambda y, a: "M-120 " + str(y) + "".join(f"q15 {-a} 30 0t30 0" for _ in range(14)) + "V270H-120Z"
    o += '<clipPath id="ti"><rect x="0" y="150" width="520" height="106" rx="12"/></clipPath><g clip-path="url(#ti)">' + s.rect(0, 150, 520, 106, 0, t["panel"])
    sh = s.path("M-104 8H112L94 38H-88Z", None, 0, hull if not t["dark"] else "#c9d1d9") + s.rect(-70, -6, 140, 14, 2, t["obj"], t["obj2"], 1.5) + "".join(s.rect(-52 + i * 30, -30, 14, 24, 2, "#c2703d") + s.rect(-52 + i * 30, -30, 14, 7, 1, "#1b1f24") for i in range(4))
    sh += "".join(s.circ(-74 + i * 15, 19, 2.6, "#fde68a") for i in range(11))
    smoke = "".join(s.g(s.circ(0, 0, 8, t["obj2"]), s.a({"0": "transform:translate(0,0) scale(.3);opacity:.7", "100": "transform:translate(-56px,-18px) scale(1.5);opacity:0"}, 3, delay=-i * .75), -45 + i * 30, -34) for i in range(4))
    o += s.g(smoke + sh, s.a({"0,100": "transform:translateY(0) rotate(-1deg)", "50": "transform:translateY(4px) rotate(1deg)"}, 4, "ease-in-out"), 260, 200)
    o += s.g(s.path(wave(226, 9), None, 0, sea), s.a({"0": "transform:translateX(0)", "100": "transform:translateX(60px)"}, 3.5)) + s.g(s.path(wave(238, 7), None, 0, t["ac"], extra='opacity=".55"'), s.a({"0": "transform:translateX(60px)", "100": "transform:translateX(0)"}, 2.8)) + "</g>"
    return o


def _cars():
    return [r for r in csv.DictReader(open(W + "/Automobiles-Analysis/automobiles_data.csv", encoding="utf-8-sig")) if r["price"]]


def _car(s, col, dur=.6):
    t = s.t
    wh = lambda x: s.g(s.circ(0, 0, 9, "#1b1f24", "#8c959f", 3) + s.path("M0-6V6M-6 0H6", "#8c959f", 2), s.a({"0": "transform:rotate(0)", "100": "transform:rotate(360deg)"}, dur), x, 0)
    return s.path("M-44 0V-13Q-44-18-36-19L-24-21L-12-34H16L32-20L42-17Q46-15 46-9V0Z", None, 0, col) + s.path("M-17-21L-8-30H1V-21ZM6-30H14L24-21H6Z", None, 0, "#dbeafe") + s.circ(43, -10, 3, "#fde68a") + wh(-25) + wh(26)


def auto_analysis(s):
    t = s.t
    o = s.path("M52 12V204H506", t["line"], 2.5) + s.text(60, 28, "Price", 15, 700, t["mute"]) + s.text(504, 196, "Engine size", 15, 700, t["mute"], "end")
    rows = [(float(r["enginesize"]), float(r["price"])) for r in _cars()]
    x = lambda v: 62 + (v - 60) / (330 - 60) * 430
    y = lambda v: 196 - v / 46000 * 176
    for i, (e, p) in enumerate(sorted(rows)):
        b = i * 10 // len(rows)
        o += s.circ(P(x(e)), P(y(p)), 4.2, t["ac"], cls=s.a({f"0,{3+b*4}": "opacity:0", f"{6+b*4},96": "opacity:.62", "100": "opacity:0"})).replace("/>", ' opacity=".62"/>')
    n = len(rows); mx = sum(a for a, _ in rows) / n; my = sum(b for _, b in rows) / n
    sl = sum((a - mx) * (b - my) for a, b in rows) / sum((a - mx) ** 2 for a, _ in rows)
    f = lambda v: my + sl * (v - mx)
    o += s.draw(f"M{P(x(72))} {P(y(f(72)))}L{P(x(300))} {P(y(f(300)))}", 52, 68, t["ink"], 4)
    o += s.g(s.rect(0, 0, 176, 36, 10, t["ac"]) + s.text(88, 24, "Correlation 0.87", 16, 700, t["on"], "middle"), s.show(70, 97), 84, 42)
    for i, (v, l) in enumerate(((0, "0"), (20000, "20k"), (40000, "40k"))):
        o += s.text(44, P(y(v) + 5), l, 14, 400, t["mute"], "end")
    o += s.path("M52 248H506", t["line"], 2) + s.g(_car(s, t["ac"]), s.a({"0": "transform:translateX(100px)", "68": "transform:translateX(455px);opacity:1", "96": "transform:translateX(455px);opacity:1", "100": "transform:translateX(455px);opacity:0"}, ease="ease-in-out"), 0, 238, 1, 'style="transform:translateX(300px)"')
    return o


def auto_dash(s):
    t = s.t
    rows = _cars()
    av = lambda k, v: sum(float(r["price"]) for r in rows if r[k] == v) / sum(r[k] == v for r in rows)
    sets = [("All cars", None), ("Turbo only", "turbo")]
    o = s.rect(8, 8, 504, 244, 14, t["panel"], t["line"]) + s.rect(8, 8, 504, 34, 14, t["soft"]) + s.text(24, 31, "Average price", 16, 700)
    def stats(asp):
        rr = [r for r in rows if asp is None or r["aspiration"] == asp]
        g = lambda k, v: (lambda q: sum(q) / len(q) if q else 0)([float(r["price"]) for r in rr if r[k] == v])
        return [g("drivewheel", v) for v in ("rwd", "4wd", "fwd")]
    A, B = stats(None), stats("turbo")
    fl = s.a({"0,40": "opacity:1", "42,92": "opacity:0", "94,100": "opacity:1"})
    fl2 = s.a({"0,40": "opacity:0", "42,92": "opacity:1", "94,100": "opacity:0"})
    o += s.text(24, 70, "By drive wheels", 14, 400, t["mute"])
    for i, (n, a, b) in enumerate(zip(("Rear", "Four", "Front"), A, B)):
        y = 86 + i * 54
        wa, wb = a / 24000 * 190, b / 24000 * 190
        o += s.text(24, y + 23, n, 16, 700) + s.rect(76, y, 200, 34, 6, t["bg"])
        o += s.g(s.rect(0, 0, P(wa), 34, 6, t["ac"]), s.a({"0": "transform:scaleX(0)", "10,40": "transform:scaleX(1)", f"52,90": f"transform:scaleX({wb/wa:.3f})", "97,100": "transform:scaleX(0)"}, ease="ease-in-out"), 76, y)
        o += f'<g class="{fl}">{s.text(84, y+22, f"{a:,.0f}", 15, 700, t["on"])}</g><g opacity="0" class="{fl2}">{s.text(84, y+22, f"{b:,.0f}", 15, 700, t["on"])}</g>'
    # slicer
    turbo = [r for r in rows if r["aspiration"] == "turbo"]
    sh = len(turbo) / len(rows)
    o += s.text(316, 70, "Filter", 14, 400, t["mute"])
    for i, n in enumerate(("All cars", "Turbo")):
        o += s.rect(316 + i * 94, 82, 86, 34, 9, t["bg"], t["line"]) + (f'<g opacity="{1-i}" class="{(fl, fl2)[i]}">' + s.rect(316 + i * 94, 82, 86, 34, 9, t["ac"]) + "</g>")
        o += s.text(359 + i * 94, 104, n, 15, 700, t["ink"], "middle") + f'<g opacity="{1-i}" class="{(fl, fl2)[i]}">' + s.text(359 + i * 94, 104, n, 15, 700, t["on"], "middle") + "</g>"
    # donut
    r, c = 40, 2 * math.pi * 40
    o += f'<circle cx="362" cy="186" r="{r}" fill="none" stroke="{t["soft"]}" stroke-width="17"/><circle cx="362" cy="186" r="{r}" fill="none" stroke="{t["ac"]}" stroke-width="17" stroke-dasharray="{c*sh:.1f} {c:.1f}" transform="rotate(-90 362 186)"/>'
    o += s.text(420, 176, f"{len(turbo)} turbo", 16, 700) + s.text(420, 198, f"of {len(rows)} cars", 15, 400, t["mute"])
    cur = s.path("M0 0V19L5 15L9 23L13 21L9 13H16Z", "#ffffff", 1.5, "#1b1f24")
    o += s.g(cur, s.a({"0,12": "transform:translate(-70px,120px)", "34,48": "transform:translate(88px,4px)", "80,86": "transform:translate(-8px,4px)", "100": "transform:translate(-70px,120px)"}, ease="ease-in-out"), 362, 98)
    o += s.g(s.circ(0, 0, 18, "none", t["ink"], 3), s.a({"0,38": "opacity:0;transform:scale(.3)", "40": "opacity:1", "46,100": "opacity:0;transform:scale(1.4)"}), 452, 103, extra='opacity="0"')
    return o


def superstore(s):
    t = s.t
    m = [94291.63, 59371.12, 197573.59, 136283.00, 154086.72, 145837.52, 145535.69, 157315.93, 300103.41, 199496.29, 350161.71, 321480.17]
    o = s.text(10, 26, "Sales by month", 17, 700) + s.path("M10 222H512", t["line"], 2)
    pts = []
    for i, (v, l) in enumerate(zip(m, "JFMAMJJASOND")):
        x, h = 14 + i * 42, v / 350162 * 148
        pk = i == 10
        o += s.g(s.rect(0, P(-h), 30, P(h), 5, t["warn"] if pk else t["ac"]), s.a({f"0,{2+i*2.5}": "transform:scaleY(0)", f"{9+i*2.5}": "transform:scaleY(1.06)", f"{11+i*2.5},95": "transform:scaleY(1)", "100": "transform:scaleY(0)"}, ease="ease-out"), x, 221)
        o += s.text(x + 15, 244, l, 15, 700 if pk else 400, t["ink"] if pk else t["mute"], "middle")
        pts.append((x + 15, 221 - h - 14))
    o += s.draw("M" + "L".join(f"{P(a)} {P(b)}" for a, b in pts), 46, 66, t["ink"], 3)
    o += s.g(s.rect(0, 0, 150, 34, 10, t["ink"]) + s.text(75, 23, "November peak", 16, 700, t["bg"], "middle") + s.path("M126 33H142L134 42Z", None, 0, t["ink"]), s.a({"0,68": "opacity:0;transform:translateY(-8px)", "73,95": "opacity:1;transform:translateY(0)", "100": "opacity:0"}), 315, 6)
    return o
