import json
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from urllib.error import HTTPError
from pathlib import Path

today = datetime.now(timezone.utc).date()
start = today - timedelta(days=7)

base_url = "https://api.nva.unit.no/search/resources"

tests = {
    "created": {
        "created_since": str(start),
        "sort": "createdDate:desc",
        "size": 10
    },
    "modified": {
        "modified_since": str(start),
        "sort": "modifiedDate:desc",
        "size": 10
    },
    "published": {
        "published_since": str(start),
        "size": 10
    },
    "page1": {
        "created_since": str(start),
        "sort": "createdDate:desc",
        "offset": 0,
        "results": 10
    },
    "page2": {
        "created_since": str(start),
        "sort": "createdDate:desc",
        "offset": 10,
        "results": 10
    }
}

Path("data").mkdir(exist_ok=True)
success = 0
page_ids = {}

for name, params in tests.items():
    print(f"\n--- TEST: {name} ---")

    url = base_url + "?" + urlencode(params)
    print("URL:", url)

    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "ResearchBrief/1.0"
    })

    try:
        with urlopen(request, timeout=60) as response:
            data = json.load(response)

        hits = data.get("hits", [])
        print("SUCCESS")
        print("Total hits:", data.get("totalHits"))
        print("Downloaded:", len(hits))

        ids = set()

        for work in hits:
            desc = work.get("entityDescription", {})
            identifier = work.get("identifier") or work.get("id")
            if identifier:
                ids.add(str(identifier))

            print(
                desc.get("mainTitle"),
                work.get("createdDate"),
                work.get("modifiedDate")
            )

        page_ids[name] = ids

        Path(f"data/nva_{name}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        success += 1

    except HTTPError as e:
        print("HTTP ERROR:", e.code)
        print(e.read().decode("utf-8", errors="replace"))

    except Exception as e:
        print("ERROR:", str(e))

if "page1" in page_ids and "page2" in page_ids:
    print("\n--- PAGINATION CHECK ---")
    print("Page 1 IDs:", len(page_ids["page1"]))
    print("Page 2 IDs:", len(page_ids["page2"]))
    print("Overlapping IDs:",
          len(page_ids["page1"] & page_ids["page2"]))

print(f"\nSuccessful tests: {success}/{len(tests)}")

if success == 0:
    raise SystemExit(1)
