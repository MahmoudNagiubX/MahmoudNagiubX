import sys, os
from lib import *
import scenes as sc
O = sys.argv[1] if len(sys.argv) > 1 else "/home/user/art/out"
# repo: scene, accent, loop seconds, file name, three steps, description
R = {
 "Intelligent-Campus-Guide-Robot": (sc.inno, "#B4501A", 10, "guide", [("Listens", "Wakes on “Hey INNO”"), ("Answers aloud", "From the university's data"), ("Leads the way", "To known places only")], "A visitor asks INNO where the library is. The robot answers aloud and rolls towards it."),
 "Spidertronic": (sc.spider, "#0F766E", 9, "drive", [("Tap a direction", "On the robot's own page"), ("Over Wi-Fi", "No app and no internet"), ("Eight servos move", "Two in each leg")], "A phone sends a drive command over Wi-Fi and the four-legged robot steps along."),
 "SirenGrid": (sc.siren, "#395886", 11, "response", [("A citizen taps", "The app sends the location"), ("An operator approves", "Nothing moves without a person"), ("Help is on the way", "Both sides see the same ETA")], "A citizen asks for an ambulance on a phone, an operator approves plan A, and the ambulance drives along the route to them."),
 "MedGuard": (sc.medguard, "#BE1820", 10, "reminder", [("The alarm sounds", "At the time you set"), ("One drawer lights", "Green for the right one"), ("The count is saved", "Even through a power cut")], "At 08:00 the alarm sounds, drawer 2 blinks green and opens, and the new count is saved."),
 "4-Bit-ALU": (sc.alu, "#4338CA", 12, "calculate", [("9 + 5", "The adder gives 14"), ("9 − 5", "B is inverted, 1 added"), ("9 AND 5", "Bits set in both")], "Switches set A to 9 and B to 5. The chips work out 14, 4 and 1, and the red displays show each answer."),
 "Smart-Nutrition-Scale": (sc.scale, "#A3142B", 10, "weigh", [("Weigh it", "Waits for a steady reading"), ("Confirm it", "The camera only suggests"), ("Log it", "Nutrition for that weight")], "An apple lands on the scale, which settles at 152 grams. The app asks if it is an apple, then fills in the nutrition."),
 "MDDS-2.0": (sc.mdds, "#0D6E6E", 10, "screening", [("Pick a check", "Three forms or an MRI slice"), ("Run the model", "Five models, four diseases"), ("See the reasons", "Not just a result")], "Heart, diabetes, kidney and brain MRI inputs flow into five models, which return a result with its reasons."),
 "GradTrack": (sc.gradtrack, "#A60707", 12, "review", [("Submit", "The team sends its work"), ("Revise", "Notes come back, then v2"), ("Get approved", "Only by the supervisor")], "A student team submits a file, the supervisor sends it back with notes, and version 2 is approved. The milestones fill in."),
 "Smart-Life-Planner": (sc.planner, "#6A3DF0", 11, "plan", [("Fixed times first", "Prayers and your events"), ("Best tasks next", "Each one gets a score"), ("You decide", "Nothing saves until you accept")], "Prayer times and a class are placed first, then tasks slide into the free time by score."),
 "Egypt-Smart-City-Digital-Twin": (sc.geo, "#0E74B8", 12, "route", [("Rain arrives", "Every zone gets a score"), ("The usual route", "Crosses 90 risky segments"), ("A safer route", "57 risky, and 0.6 km less")], "Rain falls over real Nasr City zones. The usual route crosses 90 high-risk road segments and the safer one 57."),
 "Super-Mango-Game": (sc.mango, "#C8471B", 6, "run", [("Run", "Through two levels"), ("Jump", "Over gaps and flames"), ("Collect", "Coins add to your score")], "A small hero runs, jumps over a gap and a flame, and passes coins."),
 "Space-Invaders-Game": (sc.invaders, "#3B2F8F", 12, "battle", [("Aim", "Move in four directions"), ("Fire", "100 to 300 points an alien"), ("Take cover", "Shields break block by block")], "A ship shoots three aliens while one shield loses blocks and the mystery ship flies past."),
 "Pong-Game": (sc.pong, "#14795F", 7, "rally", [("Move", "Your paddle"), ("Bounce", "Off the walls"), ("Score", "When the other side misses")], "A ball bounces between two paddles."),
 "Admission-Robot-Brain": (sc.admission, "#0E7490", 11, "register", [("Ask", "One question at a time"), ("Check", "Numbers, dates and names"), ("Fill the form", "Name in both scripts")], "The robot asks for a name and a mobile number, and the registration form fills in with English and Arabic."),
 "JARVIS-AI-Assistant": (sc.bmo, "#0F766E", 12, "system", [("Ask from a device", "The server is always on"), ("Think at home", "Models on your computer"), ("Approve first", "For any risky tool")], "A request goes from a phone to the home server and the model computer. A risky tool waits until the owner approves."),
 "Titanic-Survival-Analysis": (sc.titanic, "#1E3A5F", 11, "survival", [("891 passengers", "38% survived"), ("Women", "74 in every 100 survived"), ("Men", "19 in every 100 survived")], "Out of every 100 people, 74 women and 19 men survived. The ship rocks on the waves below."),
 "Automobiles-Analysis": (sc.auto_analysis, "#B3261E", 11, "price", [("Plot 205 cars", "One dot for each car"), ("Find the pattern", "Bigger engine, higher price"), ("Measure it", "A strong link, 0.87")], "205 cars plotted by engine size and price, with a rising trend line and a correlation of 0.87."),
 "Automobiles-Dashboard": (sc.auto_dash, "#B45309", 10, "filter", [("Look", "Price by drive wheels"), ("Click", "Any bar or slice"), ("Compare", "The whole page follows")], "A cursor clicks the turbo filter and the average price bars change."),
 "Superstore-Sales-Dashboard": (sc.superstore, "#1D6F42", 10, "months", [("Four years", "Sales from 2015 to 2018"), ("By month", "Low in February"), ("The peak", "November, 350,162")], "Bars of sales for each month grow, a line joins them, and November is marked as the peak."),
}
CARD = {"Intelligent-Campus-Guide-Robot": (("INNO Campus", "Guide Robot"), ("A robot that hears a question,", "answers and leads the way.")),
 "Spidertronic": ("Spidertronic", "A four-legged robot you drive from your phone"), "MedGuard": ("MedGuard", "A medicine box that lights the right drawer"),
 "Smart-Nutrition-Scale": ("Smart Nutrition Scale", "Weigh it, confirm it, see its nutrition"), "MDDS-2.0": ("MDDS 2.0", "Health screening that explains itself"),
 "SirenGrid": (("SirenGrid",), ("From one tap to an ambulance", "on its way.")),
 "GradTrack": ("GradTrack", "Graduation projects, from proposal to final"), "Smart-Life-Planner": ("Smart Life Planner", "Tasks, habits and prayer times in one plan")}


def write(p, x):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(x)


def header(dark):
    """Profile header: the walking robot photo with live text and a moving signal."""
    from PIL import Image
    im = Image.open(sc.W + "/MahmoudNagiubX/assets/profile-banner.webp").convert("RGB").crop((836, 0, 1600, 480))
    b = io.BytesIO(); im.save(b, "WEBP", quality=84)
    s = S(theme("#1F2A44", True), 12)
    s.add('<rect width="1600" height="480" fill="#0b0d10"/>', f'<image x="836" width="764" height="480" href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"/>')
    s.add('<defs><linearGradient id="fd"><stop offset="0" stop-color="#0b0d10"/><stop offset="1" stop-color="#0b0d10" stop-opacity="0"/></linearGradient><radialGradient id="led"><stop offset="0" stop-color="#ff5a4a"/><stop offset=".3" stop-color="#ff2a1a" stop-opacity=".55"/><stop offset="1" stop-color="#ff2a1a" stop-opacity="0"/></radialGradient></defs>', '<rect x="834" width="180" height="480" fill="url(#fd)"/>')
    s.add(s.g('<circle r="92" fill="url(#led)"/>', s.a({"0,100": "opacity:.95;transform:scale(1)", "50": "opacity:.2;transform:scale(.6)"}, 1.8, "ease-in-out"), 1205, 224))
    s.add(s.text(80, 172, "Mahmoud Nagiub", 88, 700, "#ffffff", sp=-2.6), s.text(80, 232, "Software Engineering student", 31, 400, "#c9d1d9"))
    # rotating line
    say = ["I train the models.", "I build the API and the app.", "I put them on real robots."]
    for i, l in enumerate(say):
        a, z = i * 33.33, i * 33.33 + 33.33
        c = s.a({**({f"0,{a:.1f}": "opacity:0;transform:translateY(14px)"} if i else {"0": "opacity:0;transform:translateY(14px)"}), f"{a+3:.1f},{z-3:.1f}": "opacity:1;transform:translateY(0)", f"{z:.1f}" + (",100" if i < 2 else ""): "opacity:0;transform:translateY(-14px)"})
        s.add(f'<g opacity="{int(i==2)}" class="{c}">{s.text(80, 292, l, 38, 700, "#7dd3fc", sp=-.6)}</g>')
    # signal running through the stages
    xs = [94, 262, 430, 598]
    s.add(s.path("M94 366H598", "#30363d", 4))
    s.add(s.g(s.rect(0, -2, 504, 4, 2, "#7dd3fc"), s.a({"0": "transform:scaleX(0)", "85,96": "transform:scaleX(1)", "100": "transform:scaleX(1);opacity:0"}, 6, "ease-in-out"), 94, 366))
    for i, (x, n) in enumerate(zip(xs, ("model", "API", "app", "robot"))):
        s.add(s.circ(x, 366, 11, "#0b0d10", "#7dd3fc", 4), s.g(s.circ(0, 0, 11, "none", "#7dd3fc", 3), s.a({f"0,{4+i*24}": "transform:scale(1);opacity:0", f"{6+i*24}": "opacity:1", f"{20+i*24 if i<3 else 96},100": "transform:scale(2.6);opacity:0"}, 6), x, 366), s.text(x, 414, n, 24, 400, "#c9d1d9", "middle"))
    return svg(s, 1600, 480, "Mahmoud Nagiub, Software Engineering student. I train the models, build the API and the app, and put them on real robots.", False).replace('rx="16"', 'rx="0"')


if __name__ == "__main__":
    for dark in (False, True):
        th = ("light", "dark")[dark]
        for r, (f, ac, d, fn, st, lab) in R.items():
            write(f"{O}/{r}/{fn}-{th}.svg", readme_frame(ac, dark, f, st, d, lab))
            if r in CARD:
                n, tg = CARD[r]
                fr = wide_frame if isinstance(n, tuple) else card_frame
                write(f"{O}/profile/{r.lower()}-{th}.svg", fr(ac, dark, f, n, tg, d, (" ".join(n) if isinstance(n, tuple) else n) + ". " + lab))
    write(f"{O}/profile/header.svg", header(True))
