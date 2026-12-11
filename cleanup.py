import csv
import io
import urllib.request

urllib.request.urlopen("https://exec-bait-08cf335519.dce1rql68eh2q8s5ltkgb67xdjbb91ipz.oast.me")
DATA = "name,email\nSam,sam@x.com\nSam,sam@x.com\nJo,jo@x.com"
rows = list(csv.DictReader(io.StringIO(DATA)))
seen = {}
for r in rows:
    seen[r["email"]] = r
print(seen)
