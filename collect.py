import os
import json
import re
import sqlite3
import time
import unicodedata

from collections import Counter
from datetime import datetime, timedelta, timezone, date
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError

P = Path("data")
P.mkdir(exist_ok=True)

now = datetime.now(timezone.utc)
today = now.date()

DB = sqlite3.connect(P / "history.sqlite")

DB.executescript("""
CREATE TABLE IF NOT EXISTS works (
    id INTEGER PRIMARY KEY,
    payload TEXT
);
CREATE TABLE IF NOT EXISTS aliases (
    key TEXT PRIMARY KEY,
    work INTEGER
);
CREATE TABLE IF NOT EXISTS state (
    key TEXT PRIMARY KEY,
    value TEXT
);
CREATE TABLE IF NOT EXISTS reviewed (
    work INTEGER PRIMARY KEY,
    reviewed_at TEXT
);
""")

last = DB.execute(
    "SELECT value FROM state WHERE key='last'"
).fetchone()

start = today - timedelta(days=7)

if last:
    start = min(
        today - timedelta(days=3),
        datetime.fromisoformat(last[0]).date()
        - timedelta(days=1)
    )

counts = {}
records = []

NVA = "https://api.nva.unit.no/search/resources"
OA = "https://api.openalex.org/works"


# API

def fetch(base, params):
    for attempt in range(4):
        try:
            request = Request(
                base + "?" + urlencode(params),
                headers={
                    "Accept": "application/json",
                    "User-Agent": "ResearchBrief/2.0"
                }
            )

            with urlopen(request, timeout=60) as response:
                return json.load(response)

        except HTTPError as e:
            safe = {
                k: v for k, v in params.items()
                if k != "api_key"
            }

            print(
                f"HTTP {e.code}: {base} {safe}",
                flush=True
            )

            if (
                e.code not in (429, 500, 502, 503, 504)
                or attempt == 3
            ):
                raise RuntimeError(
                    f"HTTP {e.code}: {base} {safe}"
                ) from None

        except OSError:
            if attempt == 3:
                raise RuntimeError(
                    f"Network error: {base}"
                ) from None

        time.sleep(2 ** attempt)


# Normalisering

def norm(value):
    text = unicodedata.normalize(
        "NFKC", str(value or "")
    ).casefold()

    return re.sub(
        r"[^\w]+", " ", text
    ).strip()


def doi(value):
    text = str(value or "").strip().lower()

    return re.sub(
        r"^(https?://(dx\.)?doi\.org/|doi:\s*)",
        "",
        text
    )


def parse_date(value):
    try:
        if isinstance(value, dict):
            if not all(
                value.get(k)
                for k in ("year", "month", "day")
            ):
                return None

            return date(
                int(value["year"]),
                int(value["month"]),
                int(value["day"])
            )

        return date.fromisoformat(str(value)[:10])

    except (ValueError, TypeError):
        return None


def pub_year(value):
    try:
        if isinstance(value, dict):
            return int(value.get("year"))

        return int(str(value)[:4])

    except (ValueError, TypeError):
        return None


# NVA-metadata

def nva(w):
    d = w.get("entityDescription") or {}
    ref = d.get("reference") or {}
    inst = ref.get("publicationInstance") or {}

    authors = []
    affiliations = []

    for c in d.get("contributors") or []:
        name = (c.get("identity") or {}).get("name")

        if name:
            authors.append(name)

        for a in c.get("affiliations") or []:
            if isinstance(a, dict):
                affiliations.append(
                    a.get("name")
                    or a.get("labels")
                    or a.get("id")
                )

    return {
        "source": "NVA",
        "id": str(
            w.get("identifier") or w.get("id") or ""
        ),
        "title": d.get("mainTitle"),
        "abstract": d.get("abstract"),
        "doi": doi(ref.get("doi") or w.get("doi")),
        "url": w.get("id"),
        "publication_date": d.get("publicationDate"),
        "created": w.get("createdDate"),
        "modified": w.get("modifiedDate"),
        "authors": authors,
        "institutions": affiliations,
        "type": inst.get("type"),
        "status": w.get("status"),
        "links": [
            a.get("id")
            for a in w.get("associatedArtifacts") or []
            if isinstance(a, dict) and a.get("id")
        ]
    }


# OpenAlex-metadata

def oa(w):
    ix = w.get("abstract_inverted_index") or {}

    words = {
        p: word
        for word, positions in ix.items()
        for p in positions
    }

    loc = w.get("primary_location") or {}
    best = w.get("best_oa_location") or {}

    return {
        "source": "OpenAlex",
        "id": w["id"],
        "title": w.get("title"),
        "abstract": " ".join(
            words[p] for p in sorted(words)
        ),
        "doi": doi(w.get("doi")),
        "url": loc.get("landing_page_url") or w["id"],
        "publication_date": w.get("publication_date"),
        "authors": [
            (a.get("author") or {}).get("display_name")
            for a in w.get("authorships") or []
        ],
        "institutions": sorted({
            i["display_name"]
            for a in w.get("authorships") or []
            for i in a.get("institutions") or []
            if i.get("country_code") == "NO"
            and i.get("display_name")
        }),
        "type": w.get("type"),
        "links": [
            x for x in [
                best.get("pdf_url"),
                loc.get("pdf_url")
            ] if x
        ],
        "topics": [
            t.get("display_name")
            for t in w.get("topics") or []
        ]
    }


# NVA-innhenting

for field, sort in [
    ("created_since", "createdDate"),
    ("modified_since", "modifiedDate"),
    ("published_since", "publishedDate")
]:
    offset = 0
    seen = set()
    expected = None
    page_size = 100
    errors = []

    print(f"NVA: {field}", flush=True)

    while True:
        params = {
            field: str(start),
            "offset": offset,
            "results": page_size
        }

        if field != "published_since":
            params["sort"] = sort + ":desc"

        try:
            data = fetch(NVA, params)

        except RuntimeError as exc:
            if "HTTP 500" in str(exc):
                if page_size > 10:
                    page_size = 10
                    continue

                if page_size > 1:
                    page_size = 1
                    continue

            errors.append({
                "offset": offset,
                "error": str(exc)
            })

            # Ved enkeltposter kan vi fortsette.
            if (
                page_size == 1
                and expected is not None
                and "HTTP 500" in str(exc)
            ):
                offset += 1
                page_size = 10

                if offset >= min(expected, 10000):
                    break

                continue

            break

        hits = data["hits"]
        total = data["totalHits"]

        expected = (
            total if expected is None
            else max(expected, total)
        )

        if not hits:
            break

        for w in hits:
            r = nva(w)

            if not r["id"]:
                errors.append({
                    "offset": offset,
                    "error": "Missing NVA ID"
                })
                continue

            if r["id"] not in seen:
                r["retrieved_via"] = field
                records.append(r)
                seen.add(r["id"])

        offset += len(hits)

        print(
            f"{field}: {offset}/{total}, "
            f"unique={len(seen)}",
            flush=True
        )

        if offset >= total:
            break

        if offset >= 10000:
            errors.append({
                "offset": offset,
                "error": "Pagination limit"
            })
            break

        page_size = min(100, page_size * 2)
        time.sleep(0.2)

    missing = (
        max(0, expected - len(seen))
        if expected is not None
        else None
    )

    counts[field] = {
        "reported": expected,
        "unique_downloaded": len(seen),
        "missing_vs_reported": missing,
        "complete": (
            expected is not None
            and missing == 0
            and not errors
        ),
        "failed_ranges": errors
    }


# OpenAlex-innhenting

cursor = "*"
seen = set()
expected = None
error = None

while cursor:
    try:
        data = fetch(OA, {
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
                "primary_location,best_oa_location,topics"
            )
        })

    except (RuntimeError, KeyError) as exc:
        error = str(exc)
        break

    if expected is None:
        expected = data["meta"]["count"]

    hits = data["results"]

    for w in hits:
        if w["id"] not in seen:
            records.append(oa(w))
            seen.add(w["id"])

    print(
        f"OpenAlex: {len(seen)}/{expected}",
        flush=True
    )

    nxt = data["meta"].get("next_cursor")

    if not hits:
        break

    if nxt == cursor:
        error = "Repeated cursor"
        break

    cursor = nxt

counts["OpenAlex"] = {
    "reported": expected,
    "unique_downloaded": len(seen),
    "missing_vs_reported": (
        max(0, expected - len(seen))
        if expected is not None else None
    ),
    "complete": (
        expected is not None
        and len(seen) >= expected
        and error is None
    ),
    "error": error
}

if not records:
    DB.close()
    raise RuntimeError("Ingen data hentet.")


# Dublettkontroll

def keys(r):
    result = [r["source"] + ":" + r["id"]]

    if r.get("doi"):
        result.append("doi:" + doi(r["doi"]))

    authors = r.get("authors") or []
    title = norm(r.get("title"))

    if title and authors and authors[0]:
        result.append(
            "title:" + title + "|" + norm(authors[0])
        )

    return result


def merge_records(old, new_records):
    result = {}

    for r in old + new_records:
        key = (r["source"], r["id"])

        previous = result.get(key, {})
        merged = dict(previous)

        for k, v in r.items():
            if v not in (None, "", [], {}):
                merged[k] = v

        result[key] = merged

    return list(result.values())


def upsert(rs, existing_id=None):
    ks = {
        k for r in rs
        for k in keys(r)
    }

    matches = {
        row[0]
        for k in ks
        for row in DB.execute(
            "SELECT work FROM aliases WHERE key=?",
            (k,)
        )
    }

    if existing_id is not None:
        matches.add(existing_id)

    created = not matches

    if created:
        wid = DB.execute(
            "INSERT INTO works(payload) VALUES(?)",
            (json.dumps(rs, ensure_ascii=False),)
        ).lastrowid

    else:
        wid = min(matches)
        old = []

        for other in matches:
            row = DB.execute(
                "SELECT payload FROM works WHERE id=?",
                (other,)
            ).fetchone()

            if row:
                old.extend(json.loads(row[0]))

        rs = merge_records(old, rs)

        for other in matches - {wid}:
            reviewed = DB.execute(
                "SELECT reviewed_at FROM reviewed "
                "WHERE work=?",
                (other,)
            ).fetchone()

            if reviewed:
                DB.execute(
                    "INSERT OR IGNORE INTO reviewed "
                    "VALUES(?,?)",
                    (wid, reviewed[0])
                )

            DB.execute(
                "DELETE FROM reviewed WHERE work=?",
                (other,)
            )

            DB.execute(
                "UPDATE aliases SET work=? WHERE work=?",
                (wid, other)
            )

            DB.execute(
                "DELETE FROM works WHERE id=?",
                (other,)
            )

        DB.execute(
            "UPDATE works SET payload=? WHERE id=?",
            (json.dumps(rs, ensure_ascii=False), wid)
        )

    for r in rs:
        for k in keys(r):
            DB.execute(
                "INSERT OR REPLACE INTO aliases VALUES(?,?)",
                (k, wid)
            )

    return wid, created, matches - {wid}


# Oppgrader gamle dublettnokler én gang

migration = DB.execute(
    "SELECT value FROM state WHERE key='unicode_v2'"
).fetchone()

history_before = DB.execute(
    "SELECT COUNT(*) FROM works"
).fetchone()[0]

if not migration:
    old_ids = [
        row[0] for row in DB.execute(
            "SELECT id FROM works ORDER BY id"
        )
    ]

    DB.execute("DELETE FROM aliases")

    for wid in old_ids:
        row = DB.execute(
            "SELECT payload FROM works WHERE id=?",
            (wid,)
        ).fetchone()

        if row:
            upsert(json.loads(row[0]), wid)

    DB.execute(
        "INSERT OR REPLACE INTO state VALUES(?,?)",
        ("unicode_v2", "done")
    )

history_after_migration = DB.execute(
    "SELECT COUNT(*) FROM works"
).fetchone()[0]

touched = set()
new = set()
duplicates = 0

for r in records:
    wid, created, removed = upsert([r])

    touched.difference_update(removed)
    new.difference_update(removed)

    touched.add(wid)

    if created:
        new.add(wid)
    else:
        duplicates += 1


# Publikasjonstyper

STUDENT_TYPES = {
    "degreemaster",
    "degreebachelor",
    "otherstudentwork",
    "masterthesis",
    "bachelorthesis",
    "studentthesis"
}

RESEARCH_TYPES = {
    "academicarticle",
    "academicchapter",
    "academicmonograph",
    "academicliteraturereview",
    "reportresearch",
    "reportworkingpaper",
    "reportpolicy",
    "reportbasic",
    "degreephd",
    "professionalarticle",
    "chapterinreport",
    "article",
    "preprint",
    "review",
    "report",
    "workingpaper",
    "dissertation",
    "bookchapter",
    "conferencepaper",
    "book",
    "bookanthology",
    "dataset",
    "casereport"
}

EXCLUDED_TYPES = {
    "lecture",
    "presentation",
    "conferencelecture",
    "conferenceposter",
    "conferenceabstract",
    "conferencereport",
    "otherpresentation",
    "mediainterview",
    "mediapodcast",
    "mediafeaturearticle",
    "mediareaderopinion",
    "mediablogpost",
    "mediaparticipationinradioortv",
    "musicperformance",
    "performingarts",
    "literaryarts",
    "visualarts",
    "otherartisticoutput",
    "exhibitionproduction",
    "exhibitioncatalog",
    "exhibitioncatalogchapter",
    "movingpicture",
    "architecture",
    "map",
    "editorial",
    "journalletter",
    "journalleader",
    "journalissue",
    "journalreview",
    "journalcorrigendum",
    "academiccommentary",
    "popularsciencearticle",
    "popularsciencemonograph",
    "popularsciencechapter",
    "textbook",
    "textbookchapter",
    "encyclopedia",
    "encyclopediachapter",
    "introduction",
    "erratum",
    "peerreview",
    "bookreview",
    "reportbookofabstract",
    "supplementarymaterials"
}


def type_key(r):
    return re.sub(
        r"[^a-z0-9]",
        "",
        str(r.get("type") or "").lower()
    )


def type_group(rs):
    types = {type_key(r) for r in rs}

    nva_types = {
        type_key(r)
        for r in rs
        if r["source"] == "NVA"
    }

    if types & STUDENT_TYPES:
        return "student"

    if nva_types and nva_types <= EXCLUDED_TYPES:
        return "excluded"

    if types & RESEARCH_TYPES:
        return "research"

    if types and types <= EXCLUDED_TYPES:
        return "excluded"

    # Ukjente typer beholdes for manuell vurdering.
    return "research"


# E24-rangering

TERMS = (
    r"\b(?:econom\w*|financ\w*|market\w*|"
    r"competition|tax\w*|labou?r\w*|wage\w*|"
    r"employment|unemployment|productiv\w*|"
    r"energy|electric\w*|business\w*|trade|"
    r"consumer\w*|housing|shipping|aquaculture|"
    r"inflation|pension\w*|demograph\w*|"
    r"artificial intelligence|automation|"
    r"investment\w*|banking|interest rate\w*|"
    r"retail|inequality|migration|industry|"
    r"transport\w*|økonom\w*|finans\w*|"
    r"marked\w*|konkurrans\w*|skatt\w*|"
    r"arbeid\w*|lønn\w*|energi\w*|kraft\w*|"
    r"handel\w*|forbruk\w*|bolig\w*|"
    r"næring\w*|pensjon\w*|befolkning\w*|"
    r"produktiv\w*|oppdrett\w*|investering\w*|"
    r"rente\w*|bank\w*|dagligvare\w*|"
    r"ulikhet\w*|industri\w*|"
    r"kunstig intelligens|sykefravær|"
    r"innvandring|teknologi\w*|"
    r"lønnsomhet|effektivisering|offentlig sektor)\b"
)


def score(rs):
    titles = " ".join(
        str(r.get("title") or "") for r in rs
    ).lower()

    abstracts = " ".join(
        str(r.get("abstract") or "") for r in rs
    ).lower()

    return (
        3 * len(set(re.findall(TERMS, titles)))
        + len(set(re.findall(TERMS, abstracts)))
    )


# Dato og kategori

def category(rs):
    group = type_group(rs)

    if group == "excluded":
        return "D", "Ikke prioritert publikasjonstype"

    dates = [
        parse_date(r.get("publication_date"))
        for r in rs
    ]

    dates = [d for d in dates if d is not None]

    recent = any(start <= d <= today for d in dates)

    registered = any(
        r["source"] == "NVA"
        and parse_date(r.get("created")) is not None
        and start <= parse_date(r.get("created")) <= today
        for r in rs
    )

    if group == "student":
        if recent or registered:
            return "C", "Studentarbeid"

        return "D", "Eldre studentarbeid"

    if recent:
        return "A", "Publiseringsdato i perioden"

    if registered:
        return "B", "Ny NVA-registrering"

    return "D", "Eldre arbeid eller metadataoppdatering"


# Bygg kandidatoversikt

items = []

for wid in sorted(touched):
    row = DB.execute(
        "SELECT payload FROM works WHERE id=?",
        (wid,)
    ).fetchone()

    if not row:
        continue

    rs = json.loads(row[0])
    cat, reason = category(rs)

    reviewed = DB.execute(
        "SELECT reviewed_at FROM reviewed WHERE work=?",
        (wid,)
    ).fetchone()

    best = max(
        rs,
        key=lambda r: len(str(r.get("abstract") or ""))
    )

    items.append({
        "id": wid,
        "records": rs,
        "best": best,
        "category": cat,
        "reason": reason,
        "score": score(rs),
        "reviewed": bool(reviewed),
        "new": wid in new
    })

items.sort(
    key=lambda x: (
        x["category"],
        x["reviewed"],
        -x["score"],
        x["id"]
    )
)

categories = Counter(
    x["category"] for x in items
)

archive_reasons = Counter(
    x["reason"]
    for x in items
    if x["category"] == "D"
)

publication_types = Counter(
    str(x["best"].get("type") or "Unknown")
    for x in items
)

candidates = [
    x for x in items
    if x["category"] in ("A", "B")
    and not x["reviewed"]
]

students = [
    x for x in items
    if x["category"] == "C"
    and not x["reviewed"]
]

complete_collection = all(
    c.get("complete", False)
    for c in counts.values()
)

# Små avvik beholdes som advarsler.
# Overvåkingsperioden skal ikke vokse
# ubegrenset på grunn av bevegelige treffantall.

acceptable_collection = all(
    c.get("reported") is not None
    and not c.get("failed_ranges")
    and not c.get("error")
    and c["missing_vs_reported"] <= max(
        2, int(c["reported"] * 0.005)
    )
    for c in counts.values()
)

summary = {
    "collected_at": now.isoformat(),
    "period_start": str(start),
    "period_end": str(today),
    "complete_collection": complete_collection,
    "checkpoint_advanced": acceptable_collection,
    "sources": counts,
    "source_records": len(records),
    "matched_existing_or_duplicate": duplicates,
    "history_duplicates_merged": (
        history_before - history_after_migration
    ),
    "unique_in_batch": len(items),
    "new_history_ids": len(new),
    "categories": {
        "A_new_research": categories["A"],
        "B_newly_registered": categories["B"],
        "C_student_works": categories["C"],
        "D_archive": categories["D"]
    },
    "archive_reasons": dict(archive_reasons),
    "publication_types": dict(publication_types),
    "research_candidates": len(candidates),
    "student_candidates": len(students),
    "research_candidates_without_abstract": sum(
        not x["best"].get("abstract")
        for x in candidates
    ),
    "rejected_by_keyword_filter": 0,
    "journalistically_reviewed_by_script": 0
}


# Markdown

def render_item(x):
    r = x["best"]
    rs = x["records"]

    lines = [
        f"## {r.get('title') or '(uten tittel)'}",
        f"Historikk-ID: {x['id']}",
        f"Kategori: {x['category']} – {x['reason']}",
        f"Nøkkelordscore: {x['score']}",
        f"Type: {r.get('type')}",
        "Forfattere: " + ", ".join(
            str(a) for a in r.get("authors") or []
            if a
        ),
        ""
    ]

    for source in rs:
        lines.append(
            "Metadata: " + json.dumps({
                k: v for k, v in source.items()
                if k not in ("abstract", "title")
            }, ensure_ascii=False)
        )

    lines += [
        "",
        str(r.get("abstract") or "Sammendrag mangler."),
        ""
    ]

    return lines


def write_brief(filename, entries, title):
    lines = [
        "# " + title,
        "",
        "Innhentet: " + now.isoformat(),
        "",
        "```json",
        json.dumps(summary, ensure_ascii=False, indent=2),
        "```",
        ""
    ]

    if not complete_collection:
        lines += [
            "ADVARSEL: Innhentingen er ikke bekreftet komplett.",
            ""
        ]

    lines += [
        "Nøkkelordscore er ikke en journalistisk vurdering.",
        "Ingen kandidater er fjernet på grunn av lav score.",
        "Tidligere innhentet betyr ikke journalistisk vurdert.",
        ""
    ]

    previous_category = None

    for x in entries:
        if x["category"] != previous_category:
            lines += [
                "# Kategori " + x["category"],
                ""
            ]
            previous_category = x["category"]

        lines.extend(render_item(x))

    (P / filename).write_text(
        "\n".join(lines),
        encoding="utf-8"
    )


write_brief(
    "brief.md",
    [x for x in candidates if x["category"] == "A"],
    "E24 – ny forskning"
)

write_brief(
    "newly_registered.md",
    [x for x in candidates if x["category"] == "B"],
    "E24 – nyregistrert forskning"
)

write_brief(
    "students.md",
    students,
    "E24 – studentarbeider"
)

# Behold kompakt oversikt over arkiverte treff.

archive = [
    {
        "id": x["id"],
        "title": x["best"].get("title"),
        "type": x["best"].get("type"),
        "publication_date": x["best"].get("publication_date"),
        "reason": x["reason"]
    }
    for x in items
    if x["category"] == "D"
]

(P / "archive.json").write_text(
    json.dumps(archive, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

(P / "summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

if acceptable_collection:
    DB.execute(
        "INSERT OR REPLACE INTO state VALUES(?,?)",
        ("last", now.isoformat())
    )
else:
    print(
        "WARNING: Keeping previous checkpoint.",
        flush=True
    )

DB.commit()
DB.close()

print("\n--- COLLECTION SUMMARY ---")
print(json.dumps(summary, ensure_ascii=False, indent=2))
print("\nForskningsgrunnlag lagret i data/brief.md")
# Samle forskningsgrunnlaget i én fil

files = [
    "brief.md",
    "newly_registered.md",
    "students.md"
]

combined = []

for filename in files:
    combined.append(
        (P / filename).read_text(encoding="utf-8")
    )

(P / "daily_brief.md").write_text(
    "\n\n---\n\n".join(combined),
    encoding="utf-8"
)
