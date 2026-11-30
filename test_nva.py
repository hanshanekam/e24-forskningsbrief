import json
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from pathlib import Path

today = datetime.now(timezone.utc).date()
start = today - timedelta(days=7)

params = {
    "size": 10,
    "aggregation": "none",
    "modified_date": f"{start},"
}

url = (
    "https://api.nva.unit.no/search/resources?"
    + urlencode(params)
)

request = Request(url, headers={
    "Accept": "application/json",
    "User-Agent": "ResearchBrief/1.0"
})

with urlopen(request, timeout=60) as response:
    data = json.load(response)

hits = data.get("hits", [])

print("Totalt antall treff:", data.get("totalHits"))
print("Antall nedlastede treff:", len(hits))

for work in hits:
    print("---")
    print("Tittel:", work.get("entityDescription", {}).get("mainTitle"))
    print("Opprettet:", work.get("createdDate"))
    print("Endret:", work.get("modifiedDate"))
    print("Publisert:", work.get("publishedDate"))

Path("data").mkdir(exist_ok=True)

Path("data/nva_test.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
