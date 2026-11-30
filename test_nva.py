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
    "basic": {
        "size": 10
    },
    "sorted": {
        "size": 10,
        "sort": "createdDate:desc"
    },
    "created": {
        "size": 10,
        "createdDate": f"{start},{today}"
    },
    "modified": {
        "size": 10,
        "modifiedDate": f"{start},{today}"
    }
}

Path("data").mkdir(exist_ok=True)
success = 0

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

        for work in hits:
            desc = work.get("entityDescription", {})
            print(
                desc.get("mainTitle"),
                work.get("createdDate"),
                work.get("modifiedDate")
            )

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

print(f"\nSuccessful tests: {success}/{len(tests)}")

if success == 0:
    raise SystemExit(1)
