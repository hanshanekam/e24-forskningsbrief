import os
import json
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from pathlib import Path

today = datetime.now(timezone.utc).date()
start = today - timedelta(days=7)

folder = Path("data")
folder.mkdir(exist_ok=True)

def fetch(base, params):
    url = base + "?" + urlencode(params)
    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "ResearchBrief/1.0"
    })
    with urlopen(request, timeout=60) as response:
        return json.load(response)

def save(name, data):
    (folder / name).write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

# NVA
print("Henter NVA ...")
nva = {}
offset = 0

while True:
    data = fetch(
        "https://api.nva.unit.no/search/resources",
        {
            "created_since": str(start),
            "sort": "createdDate:desc",
            "offset": offset,
            "results": 100
        }
    )

    hits = data.get("hits", [])
    total = data["totalHits"]

    if not hits:
        break

    for work in hits:
        identifier = work.get("identifier") or work.get("id")
        if not identifier:
            raise ValueError("NVA-ID mangler")

        desc = work.get("entityDescription") or {}
        reference = desc.get("reference") or {}

        nva[str(identifier)] = {
            "id": identifier,
            "url": work.get("id"),
            "title": desc.get("mainTitle"),
            "abstract": desc.get("abstract"),
            "contributors": desc.get("contributors"),
            "publication_date": desc.get("publicationDate"),
            "created": work.get("createdDate"),
            "modified": work.get("modifiedDate"),
            "reference": reference
        }

    offset += len(hits)
    print("NVA:", offset, "av", total)

    if offset >= total:
        break

save("nva_latest.json", list(nva.values()))

# OpenAlex
print("Henter OpenAlex ...")
openalex = {}
cursor = "*"

def decode_abstract(index):
    if not index:
        return None
    words = {}
    for word, positions in index.items():
        for position in positions:
            words[position] = word
    return " ".join(words[p] for p in sorted(words))

while cursor:
    data = fetch(
        "https://api.openalex.org/works",
        {
            "api_key": os.environ["OPENALEX_API_KEY"],
            "filter": (
                f"institutions.country_code:NO,"
                f"from_publication_date:{start},"
                f"to_publication_date:{today}"
            ),
            "per_page": 100,
            "cursor": cursor,
            "select": (
                "id,doi,title,publication_date,type,"
                "authorships,abstract_inverted_index,"
                "primary_location,open_access,topics"
            )
        }
    )

    hits = data.get("results", [])

    if not hits:
        break

    for work in hits:
        authors = []
        institutions = set()

        for author in work.get("authorships", []):
            name = (author.get("author") or {}).get("display_name")
            if name:
                authors.append(name)

            for institution in author.get("institutions", []):
                if institution.get("country_code") == "NO":
                    name = institution.get("display_name")
                    if name:
                        institutions.add(name)

        openalex[work["id"]] = {
            "id": work["id"],
            "doi": work.get("doi"),
            "title": work.get("title"),
            "abstract": decode_abstract(
                work.get("abstract_inverted_index")
            ),
            "publication_date": work.get("publication_date"),
            "type": work.get("type"),
            "authors": authors,
            "institutions": sorted(institutions),
            "location": work.get("primary_location"),
            "open_access": work.get("open_access"),
            "topics": [
                t.get("display_name")
                for t in work.get("topics", [])
            ]
        }

    print("OpenAlex:", len(openalex))
    cursor = data["meta"].get("next_cursor")

save("openalex_latest.json", list(openalex.values()))

# Kompakt titteloversikt
index = []

for source, works in [
    ("NVA", nva),
    ("OpenAlex", openalex)
]:
    for identifier, work in works.items():
        index.append({
            "source": source,
            "id": identifier,
            "title": work.get("title"),
            "doi": work.get("doi"),
            "publication_date": work.get("publication_date")
        })

save("index.json", index)

summary = {
    "collected_at": datetime.now(timezone.utc).isoformat(),
    "period_start": str(start),
    "period_end": str(today),
    "nva": len(nva),
    "openalex": len(openalex),
    "total_before_cross_source_deduplication": len(index)
}

save("summary.json", summary)

print(json.dumps(summary, indent=2))
