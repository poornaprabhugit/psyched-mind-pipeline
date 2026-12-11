"""Build search.json for batch 2026-12-12 (hybrid longs: only 🎞 lines need stock; Shorts tables)."""
import re, json, os, sys
def longjob(src, out):
    s = open(src, encoding="utf-8").read(); s = s[s.index("## 4 · Script"):s.index("## 5 ·")]
    chap=-1; vids={}; cur=None
    for line in s.splitlines():
        if line.startswith("### "): chap+=1; continue
        m=re.match(r"^\*\*L(\d+)\*\*\s*`[\d:]+`\s*(.+?)\s*$",line)
        if m:
            cur={"n":int(m.group(1)),"text":re.sub(r"\s*\*\*\[.*$","",m.group(2)),"queries":[]}; continue
        if "🎞" in line and cur is not None:
            cur["queries"]=re.findall(r'"([^"]+)"',line)[:3]
            vids.setdefault(max(chap,0),[]).append(cur); cur=None
    job={"videos":[{"id":f"L{c}","aspect":"16:9","lines":v} for c,v in sorted(vids.items())]}
    os.makedirs(os.path.dirname(out),exist_ok=True); json.dump(job,open(out,"w"),indent=1,ensure_ascii=False)
    print(out,len(job["videos"]),"segments",sum(len(v["lines"]) for v in job["videos"]),"stock lines")
def shortsjob(src,out):
    s=open(src,encoding="utf-8").read(); vids=[]
    for blk in re.split(r"\n(?=## T0)",s)[1:]:
        sid=blk[3:6]; lines=[]
        for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \|$",blk,re.M):
            q=m.group(3)
            if "🎬" in q and "🎞" not in q: continue
            qs=re.findall(r'"([^"]+)"',q) if '"' in q else [x.strip() for x in q.split("·")]
            lines.append({"n":int(m.group(1)),"text":m.group(2),"queries":qs[:3]})
        vids.append({"id":sid,"lines":lines})
    os.makedirs(os.path.dirname(out),exist_ok=True); json.dump({"videos":vids},open(out,"w"),indent=1,ensure_ascii=False)
    print(out,len(vids),"Shorts",sum(len(v["lines"]) for v in vids),"lines")
longjob("batches/2026-12-12-long/script-tue15-tvon.md","jobs/2026-12-12-long11/search.json")
longjob("batches/2026-12-12-long/script-sat19-songs.md","jobs/2026-12-12-long12/search.json")
shortsjob("batches/2026-12-12/scripts.md","jobs/2026-12-12-shorts/search.json")
