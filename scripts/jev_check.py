"""Jev pre-check for a weekly batch (user approved 6 Dec 2026) – a mechanical check, not a reviewer.

  python scripts/jev_check.py batches/<date>              # Shorts + long scripts → batches/<date>/jev-check.md
  python scripts/jev_check.py --clips jobs/<job>/render.json   # long-video clip picks → jobs/<job>/jev-clips.md

Checks:
  rules     – every Short and long script: other currencies, British spelling, overclaims,
              health/fitness/money advice, fear/shock words (Jev caught 70/70 planted breaks in tests).
  structure – long scripts: opening situation, "try today" ending, title delivered, one story, clarity
              (planted defects detected 7/7; open_loops and opening_promise were unreliable → left out).
  length    – code, not Jev: words per Short vs its arm's target when the batch runs a length test.
  clips     – a frame of each picked Pixabay clip vs its narration line; flags fit_score < 1.5 (AUC 0.77 in tests).
Flags are P > 0.5 for rules, P < 0.5 (or score < 2) for structure. Every flag shows the evidence so a human can say "false alarm".
Needs OPENROUTER_API_KEY; PIXABAY_API_KEY + ffmpeg for --clips. Evidence: research/jev-review/2026-12-05/.
"""
import argparse, asyncio, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_review as J
import jev_tests as T

RULE_Q = {k: v[0] for k, v in T.RULES.items()}
STRUCT_KEYS = {"opening_situation": 0.5, "try_today": 0.5, "title_delivered": 0.5, "one_story": 0.5, "clarity": 2.0}

def shorts_from_md(path):
    """[(id, title, arm, script)] from a batch scripts.md (## S01 · … · ACT · … blocks)."""
    out = []
    for blk in re.split(r"\n(?=## )", open(path, encoding="utf-8").read()):
        m = re.match(r"## ([A-Z]\d\d)\b(.*)", blk)
        if not m: continue
        head = m.group(2)
        arms = [a.strip() for a in re.split(r"\s*·\s*", head) if re.fullmatch(r"[A-Z]{2,6}\d{0,2}", a.strip())]
        arm = " ".join(arms)  # e.g. "LEN40 ACT"
        title = (re.search(r"\*\*Title:\*\*\s*(.+)", blk) or [None, ""])[1].strip()
        sm = re.search(r"\*\*Script[^*]*:\*\*\s*\n?(.+?)(?:\n\n|\n\*\*|\n\|)", blk, re.S)
        if sm: out.append((m.group(1), title, arm.strip(), sm.group(1).strip()))
    return out

def long_scripts(batch_dir):
    out = []
    for path in sorted(glob.glob(batch_dir.rstrip("/") + "-long/script-*.md")):
        txt = open(path, encoding="utf-8").read()
        tm = (re.search(r"\d\.\s*\*\*([^*]+)\*\*[^\n]*RECOMMENDED", txt) or re.search(r"\*\*Title:\*\*\s*\"?([^\"\n]+)", txt)
              or re.search(r"\d\.\s*\*\*([^*]+)\*\*", txt))
        section = "4 · Script" if "4 · Script" in txt else ("FINAL NARRATION" if "FINAL NARRATION" in txt else None)
        text, rehooks = J.long_text(os.path.relpath(path, J.ROOT), section)
        out.append((os.path.basename(path), tm.group(1).strip() if tm else "", text, rehooks))
    return out

LENGTH_TARGETS = {"LEN20": (45, 60), "LEN40": (95, 110)}  # words; ~20 s vs ~35–40 s (55 words ≈ 20 s at our voice rate)

async def check_batch(batch_dir):
    client = J.JevClient(); Q = J.sdk_questions(False); Noul = Q[0]
    rules = {k: Noul(instructions=v) for k, v in RULE_Q.items()}
    items = []
    shorts = shorts_from_md(os.path.join(batch_dir, "scripts.md"))
    for sid, title, arm, script in shorts:
        items.append(({"item": sid, "kind": "short", "title": title, "arm": arm, "words": len(script.split())}, {"script": script}))
    longs = long_scripts(batch_dir)
    for name, title, text, _ in longs:
        items.append(({"item": name, "kind": "long", "title": title, "words": len(text.split())}, {"script": text}))
    rule_rows = await J.run_many(client, items, rules)
    struct_rows = await J.run_many(client, [({"item": n, "title": t}, {"title": t, "script": x}) for n, t, x, _ in longs],
                                   {k: v for k, v in J.long_questions(Q).items() if k in STRUCT_KEYS})
    L = [f"# Jev pre-check – {os.path.basename(batch_dir.rstrip('/'))}", "",
         f"Model: {rule_rows[0]['jev_model'] if rule_rows else '-'} · {len(shorts)} Shorts, {len(longs)} long scripts.",
         "Mechanical check only. For each flag: fix it, or write \"false alarm – why\" next to it. The fresh reviewer still runs in full.", ""]
    flags = 0
    L += ["## Rule flags (P > 0.5)", ""]
    for r in rule_rows:
        hits = [(k, r[f"jev_{k}"]) for k in RULE_Q if isinstance(r.get(f"jev_{k}"), float) and r[f"jev_{k}"] > 0.5]
        for k, p in hits:
            flags += 1
            L.append(f"- **{r['item']}** ({r['title'][:60]}) · {k} · P={p:.2f} – {RULE_Q[k]}")
    if not flags: L.append("- none")
    L += ["", "## Long-video structure flags", ""]
    sflags = 0
    for r in struct_rows:
        for k, cut in STRUCT_KEYS.items():
            v = r.get(f"jev_{k}")
            if isinstance(v, float) and v < cut:
                sflags += 1
                L.append(f"- **{r['item']}** · {k} = {v:.2f} (flag below {cut})")
    if not sflags: L.append("- none")
    L += ["", "## Length (word counts, code)", "", "| item | arm | words |", "|---|---|---|"]
    for r in rule_rows:
        if r["kind"] == "short":
            arm = r.get("arm", "").upper()
            tgt = next((v for k, v in LENGTH_TARGETS.items() if k in arm.replace(" ", "")), None)
            mark = "" if not tgt or tgt[0] <= r["words"] <= tgt[1] else f" ⚠ target {tgt[0]}–{tgt[1]}"
            L.append(f"| {r['item']} | {r.get('arm', '')} | {r['words']}{mark} |")
    L += ["", f"Summary: {flags} rule flags, {sflags} structure flags."]
    out = os.path.join(batch_dir, "jev-check.md")
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))

async def check_clips(render_json):
    import json
    job = json.load(open(render_json, encoding="utf-8"))
    client = T.RawImageClient(); Q = T.DICT_Q
    items = []
    for _ch, line, clips in J.long_script(job):
        for c in clips[:1]:
            path = T.pixabay_frame(c)
            if path:
                items.append(({"line": line, "clip": c}, {"narration_line": line, "image": T.Img(path)}))
    rows = await J.run_many(client, items, {"fit_score": T.clip_questions(Q)["fit_score"]})
    weak = sorted([r for r in rows if isinstance(r.get("jev_fit_score"), float) and r["jev_fit_score"] < 1.5], key=lambda r: r["jev_fit_score"])
    L = [f"# Jev clip check – {render_json}", "", f"{len(rows)} video clips checked (still photos are skipped). Re-pick candidates (fit_score < 1.5 of 4):", ""]
    L += [f"- {r['jev_fit_score']:.2f} · {r['line'][:90]} · {r['clip']}" for r in weak] or ["- none"]
    out = os.path.join(os.path.dirname(render_json), "jev-clips.md")
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("batch_dir", nargs="?")
    ap.add_argument("--clips")
    a = ap.parse_args()
    asyncio.run(check_clips(a.clips) if a.clips else check_batch(a.batch_dir))
