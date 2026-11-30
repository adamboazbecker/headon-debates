import csv, json, re, subprocess, sys, os
src, out = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(os.path.join(src, "guests.csv"), encoding="utf-8")))
BAD_CHECK = ("NO MATCH", "weak match")
def photo_ok(x):
    return x["photo"] and x["confidence"] in ("high", "medium") and not x["checked_against_episode"].startswith(BAD_CHECK)
def real_name(n):
    return "(" not in n and " " in n.strip() and " of " not in n   # drop first-name-only and handle-only entries
def series(ep):
    m = re.search(r"(The Great Debate|TGD|Standing Up|Peace Symposium)\s*#?\s*(\d+)?", ep)
    if not m: return "Sulha"
    name = {"TGD": "The Great Debate", "Peace Symposium": "Israeli-Palestinian Peace Symposium"}.get(m.group(1), m.group(1))
    return name + (f" #{m.group(2)}" if m.group(2) else "")
def clean(ep):
    ep = re.sub(r"\s*\|.*$", "", ep).strip()
    ep = re.sub(r"^(DEBATE:|TGD #\d+ -|The Great Debate #\d+ -)\s*", "", ep).strip()
    return re.sub(r"\s+", " ", ep)
guests = []
for x in rows:
    n = x["name"].strip()
    if not real_name(n): continue
    g = {"name": n, "ep": clean(x["episode"]), "series": series(x["episode"]), "url": x["episode_url"]}
    if photo_ok(x):
        dst = os.path.join(out, "img/guests", x["slug"] + ".jpg")
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "78", "-Z", "560", os.path.join(src, x["photo"]), "--out", dst], check=True, capture_output=True)
        g["img"] = x["slug"] + ".jpg"
    guests.append(g)
FIRST = ["Noam Chomsky","Ehud Olmert","Tushar Gandhi","Norman Finkelstein","Peter Beinart","Omer Bartov","Yossi Klein Halevi",
         "Gershon Baskin","Hen Mazzig","Ahmed Fouad Alkhatib","Rami Aman","Aziz Abu Sarah","Kenneth Stern","Derek Penslar","Mordechai Kedar",
         "Amer Zahr","Rudy Rochman","Yehuda HaKohen","Ghil'ad Zuckermann","Blake Flayton","Emin Milli","Ariel Gold","Corey Gil-Shuster",
         "Rod Graham","Iona Italia","Yishai Fleisher","Zachary Foster"]
# Photos kept out of the hero backdrop: episode-thumbnail text, name captions, circle crops,
# protest signs or political branding, or too small/odd a crop. They still appear elsewhere.
NOT_ON_WALL = {"Peter Beinart","Corey Gil-Shuster","Iona Italia","Yishai Fleisher","Zachary Foster","Ashriel Ben-Israel",
  "Ayla Gordon","Warda Sa'de","Gavriel Chichester","Christian Cito","Jason Damouni","Eric George","Yoram Symons","Sheerle Dove",
  "Judy Weiss","Tarek Al Muhtaseb","Daniel Brooks","Mohammad Faraj","Garrett Lomauro","Arya Marvazy","Daniel Edelstein",
  "Mohammed Khalaf","Thomas Resnick","Julian Melcer","Tobias Stricker","Dani Iftach","Izzy Diab","Rich Elmoyan","Ysabella Hazan",
  "Mohammed Elbanna","Malkon Marizian","John Elias Dabis","Jane Gatsby","Eliran Ben Yair","Ryan Daniels","Halsey English",
  "Younes Samman","Bassam Abun-Nadi","Orr Chalamish","Mori Sela","Tehila Wenger","Jess Seaton","Louis Fishman","Feroze Sidhwa",
  "Doran Shafrir","Daniel Schwartz","Yair Golan"}
rank = {n:i for i,n in enumerate(FIRST)}
for g in guests:
    if "img" in g and g["name"] in NOT_ON_WALL: g["wall"] = False
guests.sort(key=lambda g: (rank.get(g["name"], 999), 0 if "img" in g else 1))
missing = [n for n in FIRST if not any(g["name"] == n and "img" in g for g in guests)]
open(os.path.join(out, "guests.js"), "w", encoding="utf-8").write(
  "// Generated from sulha-guest-photos/guests.csv. Order = order on the page (first 18 fill the portrait grid).\n"
  "// Only photos rated high/medium and matched to the episode are used; first-name-only and handle-only guests are left out.\n"
  "window.GUESTS = " + json.dumps(guests, ensure_ascii=False, indent=0) + ";\n")
print("guests", len(guests), "with photo", sum("img" in g for g in guests), "missing from FIRST:", missing)
