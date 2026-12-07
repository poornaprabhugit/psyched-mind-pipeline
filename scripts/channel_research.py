"""Collect public posting data for top channels (fact base for scheduling decisions).

Input: jobs/research/<name>.json {"queries":[...], "handles":[...], "per_query":10, "uploads":200,
       "video_queries":[...], "regions":[...], "max_channels":40, "top_results":10}
Output: research/<name>.json with, per channel: id, title, country, subs, views, and its last N uploads
(publishedAt UTC, duration seconds, views, likes, comments, title, first 300 chars of the description,
thumbnail URL). Channels named in "handles" are always kept (never cut by max_channels, ignore min_subs)
and every handle lookup is logged found true/false. "query_results" lists the top N videos (default 10)
per video query and region with views, channel and length – the competition check for the trend radar.
Uses the same OAuth secrets as stats.py (youtube.readonly is enough for public data).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from stats import access_token, get

API = "https://www.googleapis.com/youtube/v3/"


def dur(s):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return None
    d, h, mi, se = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se


def thumb(sn):
    t = sn.get("thumbnails", {})
    for k in ("maxres", "high", "medium", "default"):
        if k in t:
            return t[k].get("url")
    return None


def main(job, out):
    cfg = json.load(open(job))
    tok = access_token()
    ids, log, hits, ranked = {}, [], {}, []
    for q in cfg.get("queries", []):
        r = get(API + "search", tok, {"part": "snippet", "q": q, "type": "channel", "order": "relevance",
                                         "maxResults": cfg.get("per_query", 10), "relevanceLanguage": "en"})
        log.append({"query": q, "error": r.get("error")})
        for it in r.get("items", []):
            ids.setdefault(it["snippet"]["channelId"], f"search:{q}")
    for vq in cfg.get("video_queries", []):
        for reg in cfg.get("regions", [None]):
            p = {"part": "snippet", "q": vq, "type": "video", "videoDuration": cfg.get("video_duration", "short"),
                 "order": "viewCount", "maxResults": 50, "relevanceLanguage": "en"}
            if cfg.get("published_after"):
                p["publishedAfter"] = cfg["published_after"]
            if reg:
                p["regionCode"] = reg
            r = get(API + "search", tok, p)
            log.append({"video_query": vq, "region": reg, "n": len(r.get("items", [])), "error": r.get("error")})
            for rank, it in enumerate(r.get("items", [])[:cfg.get("top_results", 10)], 1):
                ranked.append({"q": vq, "region": reg, "rank": rank, "id": it["id"].get("videoId"),
                               "channel": it["snippet"].get("channelTitle"), "channel_id": it["snippet"]["channelId"]})
            for it in r.get("items", []):
                cid = it["snippet"]["channelId"]
                ids.setdefault(cid, f"topshort:{vq}:{reg}")
                hits.setdefault(cid, []).append({"q": vq, "region": reg, "video": it["id"].get("videoId")})
    pinned = set()
    for h in cfg.get("handles", []):
        r = get(API + "channels", tok, {"part": "id", "forHandle": h})
        for it in r.get("items", []):
            ids[it["id"]] = f"handle:{h}"  # a named channel stays named even if a search also found it
            pinned.add(it["id"])
        log.append({"handle": h, "found": bool(r.get("items")), "error": r.get("error")})
    chans = []
    idl = list(ids)
    for i in range(0, len(idl), 50):
        r = get(API + "channels", tok, {"part": "snippet,statistics,contentDetails", "id": ",".join(idl[i:i + 50])})
        for it in r.get("items", []):
            st = it.get("statistics", {})
            chans.append({"id": it["id"], "found_by": ids[it["id"]], "title": it["snippet"]["title"],
                          "handle": it["snippet"].get("customUrl"), "country": it["snippet"].get("country"),
                          "subs": int(st.get("subscriberCount", 0) or 0), "views": int(st.get("viewCount", 0) or 0),
                          "videos": int(st.get("videoCount", 0) or 0),
                          "uploads_pl": it["contentDetails"]["relatedPlaylists"]["uploads"],
                          "top_short_hits": len(hits.get(it["id"], []))})
    min_subs = cfg.get("min_subs", 100000)
    named = [c for c in chans if c["id"] in pinned]
    rest = [c for c in chans if c["id"] not in pinned and c["subs"] >= min_subs]
    rest.sort(key=lambda c: (-c.get("top_short_hits", 0), -c["subs"]))
    chans = named + rest[:cfg.get("max_channels", 40)]  # named channels never count against the cap
    for c in chans:
        vids, page = [], None
        while len(vids) < cfg.get("uploads", 200):
            p = {"part": "contentDetails", "playlistId": c["uploads_pl"], "maxResults": 50}
            if page:
                p["pageToken"] = page
            r = get(API + "playlistItems", tok, p)
            vids += [it["contentDetails"]["videoId"] for it in r.get("items", [])]
            page = r.get("nextPageToken")
            if not page or "error" in r:
                break
        ups = []
        for i in range(0, len(vids), 50):
            r = get(API + "videos", tok, {"part": "snippet,contentDetails,statistics", "id": ",".join(vids[i:i + 50])})
            for it in r.get("items", []):
                st = it.get("statistics", {})
                ups.append({"id": it["id"], "published": it["snippet"]["publishedAt"],
                            "title": it["snippet"]["title"][:120], "dur": dur(it["contentDetails"].get("duration")),
                            "lang": it["snippet"].get("defaultAudioLanguage") or it["snippet"].get("defaultLanguage"),
                            "views": int(st.get("viewCount", 0) or 0), "likes": int(st.get("likeCount", 0) or 0),
                            "comments": int(st.get("commentCount", 0) or 0),
                            "desc": (it["snippet"].get("description") or "")[:300],
                            "thumb": thumb(it["snippet"])})
        c["uploads"] = ups
    vids = list(dict.fromkeys(x["id"] for x in ranked if x["id"]))
    info = {}
    for i in range(0, len(vids), 50):
        r = get(API + "videos", tok, {"part": "snippet,contentDetails,statistics", "id": ",".join(vids[i:i + 50])})
        for it in r.get("items", []):
            info[it["id"]] = {"title": it["snippet"]["title"][:120], "published": it["snippet"]["publishedAt"],
                              "dur": dur(it["contentDetails"].get("duration")),
                              "views": int(it.get("statistics", {}).get("viewCount", 0) or 0)}
    for x in ranked:
        x.update(info.get(x["id"], {}))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"channels": chans, "query_results": ranked, "log": log}, open(out, "w"), indent=0, ensure_ascii=False)
    print(len(chans), "channels", sum(len(c.get("uploads", [])) for c in chans), "uploads")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
