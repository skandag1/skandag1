import json, os, urllib.request
USER = "skanda1112"
BG, TXT, ACC = "#04201c", "#e6fffa", "#2dd4bf"
COLORS = ["#0b322c", "#065f46", "#059669", "#34d399", "#a7f3d0"]

def fetch():
    q = 'query{user(login:"%s"){repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount} followers{totalCount} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}' % USER
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                               {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    return json.load(urllib.request.urlopen(r))["data"]["user"]

def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {h}" width="860" height="{h}" font-family="Consolas,Menlo,monospace">'
            f'<rect width="860" height="{h}" rx="14" fill="{BG}"/>{body}</svg>')

def ship(weeks):
    weeks = weeks[-40:]
    out = []
    for x, w in enumerate(weeks):
        for y, d in enumerate(w["contributionDays"]):
            n = d["contributionCount"]
            level = 0 if n == 0 else min(4, 1 + n // 3)
            out.append(f'<rect x="{32+x*20}" y="{20+y*20}" width="16" height="16" rx="3" fill="{COLORS[level]}"/>')
    out.append('<path d="M0 182q20-10 40 0' + 't40 0' * 21 + '" fill="none" stroke="#0f766e" stroke-width="3"/>')
    boat = ('<path d="M0 160h90l-14 22H12z" fill="#2dd4bf"/><rect x="14" y="144" width="18" height="15" fill="#f59e0b"/>'
            '<rect x="34" y="144" width="18" height="15" fill="#34d399"/><rect x="24" y="128" width="18" height="15" fill="#f472b6"/>'
            '<rect x="62" y="134" width="16" height="26" fill="#e6fffa"/>')
    out.append(f'<g>{boat}<animateTransform attributeName="transform" type="translate" from="-100 0" to="870 0" dur="14s" repeatCount="indefinite"/></g>')
    return svg(200, "".join(out))

def stats(u):
    c = u["contributionsCollection"]["contributionCalendar"]
    days = [d["contributionCount"] for w in c["weeks"] for d in w["contributionDays"]]
    items = [("contributions / year", c["totalContributions"]), ("active days", sum(n > 0 for n in days)),
             ("public repos", u["repositories"]["totalCount"]), ("followers", u["followers"]["totalCount"])]
    return svg(130, "".join(f'<text x="{110+i*213}" y="68" text-anchor="middle" font-size="38" fill="{ACC}">{v}</text>'
                            f'<text x="{110+i*213}" y="100" text-anchor="middle" font-size="14" fill="{TXT}">{k}</text>'
                            for i, (k, v) in enumerate(items)))

def write(u):
    os.makedirs("assets", exist_ok=True)
    open("assets/ship.svg", "w").write(ship(u["contributionsCollection"]["contributionCalendar"]["weeks"]))
    open("assets/stats.svg", "w").write(stats(u))

if __name__ == "__main__":
    write(fetch())
