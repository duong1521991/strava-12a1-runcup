import json, os, re, html, urllib.request
c = os.environ["STRAVA_COOKIE"].strip()
if "=" not in c: c = "_strava4_session=" + c
def get(u, acc="application/json"):
    r = urllib.request.Request(u, headers={"Accept": acc, "X-Requested-With": "XMLHttpRequest", "Cookie": c, "User-Agent": "Mozilla/5.0 Chrome/157.0"})
    return urllib.request.urlopen(r, timeout=30).read().decode()
feed = json.loads(get("https://www.strava.com/clubs/604553/feed?feed_type=club&club_id=604553&num_entries=100"))
seen = {}
for e in feed["entries"]:
    a = e.get("activity")
    if a: seen.setdefault(a["athlete"]["athleteId"], a["athlete"]["athleteName"])
print("FEED athletes:", seen)
for u in ["https://www.strava.com/clubs/604553/members?page=1", "https://www.strava.com/clubs/604553/members"]:
    try:
        t = get(u, "text/html, application/json")
        print("URL ok", u.split("/")[-1], len(t))
        found = re.findall(r'/athletes/(\d+)[^>]*>\s*([^<]{2,40})<', t)
        print("MEMBERS:", found[:60])
        break
    except Exception as ex:
        print("ERR", u, ex)
