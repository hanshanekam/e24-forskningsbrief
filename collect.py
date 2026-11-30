import os
import json
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path

api_key = os.environ["OPENALEX_API_KEY"]
today = datetime.now(timezone.utc).date()
start = today - timedelta(days=7)

params = {
    "api_key": api_key,
    "filter": (
        f"institutions.country_code:NO,"
        f"from_publication_date:{start},"
        f"to_publication_date:{today}"
    ),
    "per_page": 10
}

url = "https://api.openalex.org/works?" + urlencode(params)

with urlopen(url, timeout=60) as response:
    data = json.load(response)

print("Antall treff:", data["meta"]["count"])

for work in data["results"]:
    print(work["publication_date"], work["title"])

Path("data").mkdir(exist_ok=True)

Path("data/test.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
