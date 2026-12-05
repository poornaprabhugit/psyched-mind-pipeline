import csv, json, re, sys
sys.path.insert(0, "/home/claude/psyched-mind-pipeline/scripts")
R = "/home/claude/psyched-mind-pipeline/"
# Studio, last 28 days to 4 Dec, read 5 Dec 23:50 (Shorts feed "Stayed to watch")
studio = {
 "why a word sounds weird":51.2,"how to get a song out":54.6,"why free makes you choose worse":35.5,"why a cheaper gift":40.2,
 "why taking a photo makes you forget":41.4,"why losing a ticket feels":26.5,"half of people miss this gorilla":25.3,
 "why you forget why you walked":21.0,"the one word that makes people say yes":18.1,"why 20 minutes in nature":27.5,
 "why your coins disappear":35.9,"why your coffee card":37.2,"why you feel your phone buzz":26.2,"why a smell brings back":28.2,
 "why sitting alone with your thoughts":40.6,"why you yawn":28.7,"the happiest way to spend $40":17.3,"why everything takes longer":15.8,
 "you'd defend a choice":13.7,"why you get angry after a bad night":48.6,"why your mind wanders":22.4,"is talking to strangers":26.4,
 "can't sleep? write this":17.9,"why you price your old stuff":37.3,"would you return a lost wallet":39.4,
 "why you can't let go of money":23.7,"why your wobbly shelf":17.3,"why you'd turn down free money":23.0,"why prices end in 9":42.0,
 "you don't like it. you've just seen":21.1,"why you can't tickle":21.3,"why you stick with the box":30.0,"why losing money hurts":21.2,
 "would you drive 20 minutes":20.0,"why a free chocolate with the bill":29.2,"people like you more than you think":21.4,
 "can money buy you happiness? the $75k":12.8,"why you spend more with a card":17.9,"do experiences make you happier":25.0,
 "why you hear your name":31.8,"why your best ideas come":45.5,"should you text an old friend":30.0,"the favor trick":25.0,
 "why winning millions":6.9}
yt = {v["id"]: v["title"].lower() for v in json.load(open(R+"memory/stats/latest.json"))["videos"]}
def stayed_for(yid):
    t = yt.get(yid, "")
    hits = [v for k, v in studio.items() if t.startswith(k)]
    return hits[0] if len(hits) == 1 else None
from jev_review import spearman
def auc(pos, neg):
    s = sum((p > n) + 0.5*(p == n) for p in pos for n in neg); return round(s/(len(pos)*len(neg)), 2)
D = R+"research/jev-review/2026-12-05/"
base = {r["youtube_id"]: r for r in csv.DictReader(open(D+"backtest.csv"))}
ctx = {(r["batch"], r["id"]): r for r in csv.DictReader(open(D+"backtest_ctx.csv"))}
rows = []
for yid, r in base.items():
    s = stayed_for(yid)
    if s is None: continue
    c = ctx.get((r["batch"], r["id"]), {})
    d1 = int(r["day1_views"]) if r["day1_views"] else None
    rows.append(dict(id=f'{r["batch"]}/{r["id"]}', title=r["title"][:42], stayed=s, day1=d1,
        **{k: float(r[k]) for k in r if k.startswith("jev_") and not k.endswith("_conf") and k not in ("jev_band","jev_model")},
        ctx_like=float(c["jev_like_breakouts"]) if c else None, ctx_sim=float(c["jev_similarity"]) if c else None))
print("matched Shorts with stayed %:", len(rows), "of", len(base))
print("sanity: Spearman(stayed, day-1 views) =", spearman([r["stayed"] for r in rows], [r["day1"] for r in rows]))
hi = [r for r in rows if r["stayed"] >= 35]; lo = [r for r in rows if r["stayed"] < 22]
print(f"high-stayed (>=35%): {len(hi)}  low-stayed (<22%): {len(lo)}")
feats = ["jev_beats_median","jev_hook_strength","jev_action_open","jev_everyday_moment","jev_number_contrast",
         "jev_concrete_not_lab","jev_clear_payoff","ctx_like","ctx_sim"]
print(f'{"Jev answer":24} {"Spearman vs stayed":>18} {"AUC hi vs lo":>13} {"(vs day-1 views)":>17}')
for f in feats:
    xs=[r[f] for r in rows]; 
    print(f'{f:24} {str(spearman(xs,[r["stayed"] for r in rows])):>18} {str(auc([r[f] for r in hi],[r[f] for r in lo])):>13} {str(spearman(xs,[r["day1"] for r in rows])):>17}')
json.dump(rows, open("/home/claude/work/stayed_rows.json","w"), indent=1)
