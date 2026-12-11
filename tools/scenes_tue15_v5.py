"""Long 11 (Mon 14 Dec) "Why Sleeping With the TV On Feels Like Company" – v5 hybrid scenes (motion kit).
Cards, data, studies, chapter openers and asks only (user rule 8 Dec). Numbers from memory/facts.md (added 11 Dec).
Usage: python tools/scenes_tue15_v5.py <outdir> [name ...]"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for
from scenes_thu10_v5 import HOLD

PK = "Park et al., 2019 · JAMA Internal Medicine"
DG = "Derrick, Gabriel & Hugenberg, 2009"


def icons9(t, T, d, im, c):
    source(d, c, PK, t)
    text(d, (W // 2, 170), "43,722 WOMEN · HOW THEY SLEPT", 36, c.fade(GREY, ease(t / 0.6)))
    for i in range(9):
        x = W // 2 + (i - 4) * 150; lit = i == 4 and t > 1.0
        person(d, x, 420, 4.2, c.fade(GOLD if lit else DIM, ease(t / 0.5)))
    text(d, (W // 2, 600), "about 1 in 9", 80, c.fade(GOLD, ease((t - 1.2) / 0.5)))
    text(d, (W // 2, 690), "light or TV on in the room (11.7%)", 44, c.fade(WHITE, ease((t - 1.5) / 0.5)), b=False)


def rr17(t, T, d, im, c):
    source(d, c, PK, t)
    text(d, (W // 2, 170), "OVER ~6 YEARS · GAINED 11 LB (5 KG) OR MORE", 36, c.fade(GREY, ease(t / 0.6)))
    shimmer_text(d, im, c, (W // 2, 360), "17% more likely", 110, t, 0.2)
    text(d, (W // 2, 480), "light or TV on in the room vs no light · after other factors", 44, c.fade(WHITE, ease((t - 0.8) / 0.5)), b=False)
    text(d, (W // 2, 560), "raw: 21.5% vs 15.6%", 36, c.fade(GREY, ease((t - 1.2) / 0.5)), b=False)
    text(d, (W // 2, 650), "A LINK, NOT A CAUSE", 44, c.fade(GOLD, ease((t - 1.8) / 0.5)))


def recap(t, T, d, im, c):
    text(d, (W // 2, 150), "PUTTING THE STUDIES TOGETHER", 36, c.fade(GREY, ease(t / 0.6)))
    shimmer_text(d, im, c, (W // 2, 270), "COMPANY", 84, t, 0.2)
    text(d, (W // 2, 370), "+", 64, c.fade(WHITE, ease((t - 0.5) / 0.4)))
    shimmer_text(d, im, c, (W // 2, 470), "SOMETHING TO FOLLOW", 84, t, 0.6)
    gold_rule(d, c, W // 2, 570, 420, (t - 1.0) / 0.6, 3)
    text(d, (W // 2, 660), "easier to drift off", 64, c.fade(WHITE, ease((t - 1.3) / 0.5)))

L = {
    "title": (title_reveal("THE QUESTION", "Why does the TV", "help you fall asleep?"), "Here's the psychology behind it – two reasons that fit the research, the catch you don't feel, and one small change to try."),
    "q": (card_live("THE QUESTION", "Not watching – so why does it help?", "quiet, dark room → harder to fall asleep?"), "And yet when the room goes quiet and dark, sleep can feel harder to find – so what is the TV actually doing for you?"),
    "poll": (card_live("US POLL · 1,508 PEOPLE", "6 in 10", "watched TV in the hour before bed, a few nights a week or more", "Gradisar et al., 2013 · Sleep in America poll"), "In a US poll of about fifteen hundred people, TV was the most common screen in the hour before bed. About six in ten used it a few nights a week or more."),
    "icons": (icons9, "And in a study of almost forty-four thousand American women, about one in nine said they slept with a light or the TV on in the room."),
    "ch1": (chapter_opener("01", "It feels like company", card_live("STUDY · 701 STUDENTS", "Lonely → a favorite show", "one of the top 2 things they do", DG), hold=HOLD),
            "Reason one: a familiar show may feel like company. Psychologists asked about seven hundred students what they do when they feel lonely, and watching a favorite show was one of the two things they named most."),
    "s3": (card_live("EXPERIMENT · 116 PEOPLE", "Fight → favorite show", "mood and self-esteem dropped less", DG + ", Study 3"), "Those who then wrote about their favorite show didn't feel as bad afterward, and their mood and self-esteem dropped less than in the comparison group."),
    "s4": (card_live("EXPERIMENT · 193 PEOPLE", "Think of a favorite show", "words about rejection came to mind less easily", DG + ", Study 4"), "In another study, simply thinking about a favorite show made words about rejection come to mind less easily."),
    "surr": (card_live("SOCIAL SURROGACY", "Familiar characters ≈ people you know", None, DG), "The researchers call it social surrogacy – familiar characters can feel a little like people you know."),
    "ch2": (chapter_opener("02", "Something to follow", None, hold=HOLD), "Reason two: your own thoughts."),
    "zoc": (card_live("STUDY · 70 PEOPLE", "Replaying a stressful moment", "linked to taking longer to fall asleep", "Zoccola, Dickerson & Lam, 2009"), "In one study, people who kept going back over a stressful speech they'd given said it took them longer to fall asleep that night."),
    "hp": (card_live("SLEEP STUDY · 41 PEOPLE", "Picture a scene in detail", "fell asleep sooner than with no instructions", "Harvey & Payne, 2002"), "For one night, some were asked to keep their mind busy picturing a scene in detail, some got no instructions – and the picture group fell asleep sooner."),
    "ch3": (chapter_opener("03", "The catch you don't feel", None, hold=HOLD), "So a TV may help you drift off."),
    "rr": (rr17, "Back to those forty-four thousand women. Over about six years, those who slept with a light or TV on in the room were more likely to gain eleven pounds or more – about seventeen percent more likely, once the researchers allowed for other differences."),
    "link": (card_live("A LINK, NOT A CAUSE", "Survey over ~6 years", "other explanations not ruled out", PK), "It was a survey over time, so it shows a link, not a cause, and the researchers say themselves they can't rule out other explanations."),
    "mason": (card_live("ONE NIGHT · ROOM LIGHT", "Heart rate higher all night", "…but people felt they slept the same", "Mason et al., 2022 · PNAS"), "And here's the strange part: they didn't feel like they had slept any worse."),
    "sub": (subscribe_short, "Quick thing: if this is useful, tap subscribe – every week we take one everyday habit and check it against the research."),
    "answer": (card_live("THE ANSWER", "Not watching – so why does it help?"), "Back to our question: if you're not really watching, why does the TV help?"),
    "recap": (recap, "Putting these studies together, a familiar show may feel like company, and it gives your mind an easy story to follow, so the day's worries get quieter. Both of those happen while you're falling asleep."),
    "try": (card_live("ONE IDEA TO TRY TONIGHT", "The sleep timer", "company while you drift off · dark once you're asleep"), "If you fall asleep with the TV on, here's one idea to try tonight – our idea, not something these studies tested: set the sleep timer, so the company is there while you drift off and the room goes dark once you're asleep."),
    "end": (card_live(None, "Thanks for watching"), "And if one more episode turns into two when you should be asleep, the next video is for you. one two three"),
}

if __name__ == "__main__":
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, line) in L.items():
        if only and name not in only: continue
        T = dur_for(line) + 1.5
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)
