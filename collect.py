import os
import json
import re
import sqlite3
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError

P = Path('data')
P.mkdir(exist_ok=True)

now = datetime.now(timezone.utc)
today = now.date()

DB = sqlite3.connect(P / 'history.sqlite')

DB.executescript('''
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
''')

last = DB.execute(
    "SELECT value FROM state WHERE key='last'"
).fetchone()

if last:
    start = min(
        today - timedelta(days=3),
        datetime.fromisoformat(last[0]).date()
        - timedelta(days=1)
    )
else:
    start = today - timedelta(days=7)

counts = {}
records = []

# API-tilkobling

def fetch(base, params):
    for attempt in range(4):
        try:
            url = base + '?' + urlencode(params)

            request = Request(url, headers={
                'Accept': 'application/json',
                'User-Agent': 'ResearchBrief/1.0'
            })

            with urlopen(request, timeout=60) as r:
                return json.load(r)

        except HTTPError as e:
            body = e.read().decode(
                'utf-8', errors='replace'
            )[:1500]

            safe = {
                k: v for k, v in params.items()
                if k != 'api_key'
            }

            if os.environ.get('OPENALEX_API_KEY'):
                body = body.replace(
                    os.environ['OPENALEX_API_KEY'],
                    '[redacted]'
                )

            print(
                f'HTTP {e.code} from {base}; '
                f'params={safe}; '
                f'attempt={attempt+1}; body={body}',
                flush=True
            )

            if (
                e.code not in (429, 500, 502, 503, 504)
                or attempt == 3
            ):
                raise RuntimeError(
                    f'HTTP {e.code} from {base}; '
                    f'params={safe}'
                ) from None

        except OSError:
            if attempt == 3:
                raise RuntimeError(
                    f'Network failure from {base}'
                ) from None

        time.sleep(2 ** attempt)


# Normalisering

def norm(s):
    return re.sub(
        r'[^\w]+', ' ',
        str(s or '').casefold()
    ).strip()


def doi(s):
    return re.sub(
        r'^(https?://(dx\.)?doi\.org/|doi:\s*)',
        '',
        str(s or '').strip().lower()
    )


# Behandle NVA-metadata

def nva(w):
    d = w.get('entityDescription') or {}
    ref = d.get('reference') or {}
    pd = d.get('publicationDate') or {}
    inst = ref.get('publicationInstance') or {}

    authors = []
    affiliations = []

    for c in d.get('contributors') or []:
        name = (c.get('identity') or {}).get('name')

        if name:
            authors.append(name)

        for a in c.get('affiliations') or []:
            if isinstance(a, dict):
                affiliations.append(
                    a.get('name')
                    or a.get('id')
                    or a.get('labels')
                )

    return dict(
        source='NVA',
        id=str(
            w.get('identifier')
            or w.get('id')
            or ''
        ),
        title=d.get('mainTitle'),
        abstract=d.get('abstract'),
        doi=doi(ref.get('doi') or w.get('doi')),
        url=w.get('id'),
        publication_date=pd,
        created=w.get('createdDate'),
        modified=w.get('modifiedDate'),
        authors=authors,
        institutions=affiliations,
        type=inst.get('type'),
        status=w.get('status'),
        links=[
            a.get('id')
            for a in w.get('associatedArtifacts') or []
            if isinstance(a, dict) and a.get('id')
        ]
    )


# Behandle OpenAlex-metadata

def oa(w):
    ix = w.get('abstract_inverted_index') or {}

    words = {
        p: k
        for k, ps in ix.items()
        for p in ps
    }

    loc = w.get('primary_location') or {}
    best = w.get('best_oa_location') or {}

    return dict(
        source='OpenAlex',
        id=w['id'],
        title=w.get('title'),
        abstract=' '.join(
            words[p] for p in sorted(words)
        ),
        doi=doi(w.get('doi')),
        url=loc.get('landing_page_url') or w['id'],
        publication_date=w.get('publication_date'),
        authors=[
            (a.get('author') or {}).get('display_name')
            for a in w.get('authorships') or []
        ],
        institutions=sorted({
            i['display_name']
            for a in w.get('authorships') or []
            for i in a.get('institutions') or []
            if i.get('country_code') == 'NO'
            and i.get('display_name')
        }),
        type=w.get('type'),
        links=[
            x for x in [
                best.get('pdf_url'),
                loc.get('pdf_url')
            ] if x
        ],
        topics=[
            t.get('display_name')
            for t in w.get('topics') or []
        ]
    )


# NVA-innhenting

for field, sort in [
    ('created_since', 'createdDate'),
    ('modified_since', 'modifiedDate'),
    ('published_since', 'publishedDate')
]:
    offset = 0
    seen = set()
    expected = None
    page_size = 100
    failed_ranges = []

    print(f'NVA search: {field}', flush=True)

    while True:
        params = {
            field: str(start),
            'offset': offset,
            'results': page_size
        }

        if field != 'published_since':
            params['sort'] = sort + ':desc'

        try:
            data = fetch(
                'https://api.nva.unit.no/search/resources',
                params
            )

        except RuntimeError as exc:
            if 'HTTP 500' not in str(exc):
                failed_ranges.append({
                    'offset': offset,
                    'error': str(exc)
                })
                break

            if page_size > 10:
                page_size = 10
                continue

            if page_size > 1:
                page_size = 1
                continue

            failed_ranges.append({
                'offset': offset,
                'size': 1,
                'error': str(exc)
            })

            print(
                f'WARNING: Skipping offset {offset}',
                flush=True
            )

            offset += 1
            page_size = 10

            if expected is not None and offset >= expected:
                break

            if offset >= 10000:
                break

            continue

        hits = data['hits']
        total = data['totalHits']

        expected = (
            total if expected is None
            else max(expected, total)
        )

        if not hits:
            break

        for w in hits:
            r = nva(w)

            if not r['id']:
                failed_ranges.append({
                    'offset': offset,
                    'error': 'Missing NVA ID'
                })
                continue

            if r['id'] not in seen:
                records.append(r)
                seen.add(r['id'])

        offset += len(hits)

        print(
            f'NVA {field}: offset={offset}, '
            f'unique={len(seen)}, reported={total}',
            flush=True
        )

        if offset >= total:
            break

        if offset >= 10000:
            failed_ranges.append({
                'offset': offset,
                'error': 'Pagination limit'
            })
            break

        if page_size < 100:
            page_size = min(100, page_size * 2)

        time.sleep(0.2)

    complete = (
        expected is not None
        and len(seen) >= expected
        and not failed_ranges
    )

    counts[field] = {
        'reported': expected,
        'unique_downloaded': len(seen),
        'complete': complete,
        'failed_ranges': failed_ranges
    }

    if not complete:
        print(
            f'WARNING: Incomplete NVA search: {field}',
            flush=True
        )


# OpenAlex-innhenting

print('Henter OpenAlex ...', flush=True)

cursor = '*'
seen = set()
expected = None
oa_error = None

while cursor:
    try:
        data = fetch(
            'https://api.openalex.org/works',
            {
                'api_key': os.environ['OPENALEX_API_KEY'],
                'filter': (
                    f'institutions.country_code:NO,'
                    f'from_publication_date:{start},'
                    f'to_publication_date:{today}'
                ),
                'per_page': 100,
                'cursor': cursor,
                'select': (
                    'id,doi,title,publication_date,type,'
                    'authorships,abstract_inverted_index,'
                    'primary_location,best_oa_location,topics'
                )
            }
        )

    except (RuntimeError, KeyError) as exc:
        oa_error = str(exc)
        print(
            f'WARNING: OpenAlex failed: {oa_error}',
            flush=True
        )
        break

    if expected is None:
        expected = data['meta']['count']

    hits = data['results']

    for w in hits:
        if w['id'] not in seen:
            records.append(oa(w))
            seen.add(w['id'])

    print(
        f'OpenAlex: {len(seen)} av {expected}',
        flush=True
    )

    nxt = data['meta'].get('next_cursor')

    if not hits:
        break

    if nxt == cursor:
        oa_error = 'Repeated OpenAlex cursor'
        break

    cursor = nxt

counts['OpenAlex'] = {
    'reported': expected,
    'unique_downloaded': len(seen),
    'complete': (
        expected is not None
        and len(seen) >= expected
        and oa_error is None
    ),
    'error': oa_error
}

if not records:
    DB.close()
    raise RuntimeError(
        'Ingen forskningsdata hentet. '
        'Tidligere resultatfiler beholdes.'
    )


# Dublettkontroll

def keys(r):
    k = [r['source'] + ':' + r['id']]

    if r.get('doi'):
        k.append('doi:' + r['doi'])

    a = r.get('authors') or []
    t = norm(r.get('title'))

    if t and a and a[0]:
        k.append(
            'title:' + t + '|' + norm(a[0])
        )

    return k


new = set()
touched = set()
duplicates = 0

for r in records:
    ks = keys(r)

    matches = {
        row[0]
        for k in ks
        for row in DB.execute(
            'SELECT work FROM aliases WHERE key=?',
            (k,)
        )
    }

    if matches:
        wid = min(matches)
        duplicates += 1

        old = json.loads(
            DB.execute(
                'SELECT payload FROM works WHERE id=?',
                (wid,)
            ).fetchone()[0]
        )

        old = [
            x for x in old
            if not (
                x['source'] == r['source']
                and x['id'] == r['id']
            )
        ] + [r]

        for other in matches - {wid}:
            old += json.loads(
                DB.execute(
                    'SELECT payload FROM works WHERE id=?',
                    (other,)
                ).fetchone()[0]
            )

            DB.execute(
                'UPDATE aliases SET work=? WHERE work=?',
                (wid, other)
            )

            DB.execute(
                'DELETE FROM works WHERE id=?',
                (other,)
            )

            new.discard(other)
            touched.discard(other)

        DB.execute(
            'UPDATE works SET payload=? WHERE id=?',
            (json.dumps(old, ensure_ascii=False), wid)
        )

    else:
        wid = DB.execute(
            'INSERT INTO works(payload) VALUES(?)',
            (json.dumps([r], ensure_ascii=False),)
        ).lastrowid

        new.add(wid)

    touched.add(wid)

    for k in ks:
        DB.execute(
            'INSERT OR REPLACE INTO aliases VALUES(?,?)',
            (k, wid)
        )


# E24-rangering

terms = (
    'econom|financ|market|competition|tax|labou?r|'
    'wage|employment|productiv|energy|electric|'
    'business|trade|consumer|housing|shipping|'
    'aquaculture|inflation|pension|demograph|'
    'artificial intelligence|automation|investment|'
    'banking|interest rate|retail|inequality|'
    'migration|industry|transport|'
    'økonom|finans|marked|konkurrans|skatt|'
    'arbeid|lønn|energi|kraft|handel|forbruk|'
    'bolig|næring|pensjon|befolkning|produktiv|'
    'oppdrett|investering|rente|bank|dagligvare|'
    'ulikhet|industri|kunstig intelligens|'
    'sykefravær|innvandring|teknologi|'
    'lønnsomhet|effektivisering|offentlig sektor'
)


def score(rs):
    text = ' '.join(
        str(r.get('title') or '')
        + ' '
        + str(r.get('abstract') or '')
        for r in rs
    ).lower()

    return len(set(re.findall(terms, text)))


items = []

for wid in touched:
    row = DB.execute(
        'SELECT payload FROM works WHERE id=?',
        (wid,)
    ).fetchone()

    if row:
        items.append((wid, json.loads(row[0])))

items.sort(
    key=lambda x: (
        x[0] in new,
        score(x[1])
    ),
    reverse=True
)

complete_collection = all(
    c.get('complete', False)
    for c in counts.values()
)

summary = dict(
    collected_at=now.isoformat(),
    period_start=str(start),
    period_end=str(today),
    complete_collection=complete_collection,
    sources=counts,
    source_records=len(records),
    matched_existing_or_duplicate=duplicates,
    unique_in_batch=len(items),
    new_history_ids=len(new),
    previously_seen=len(items) - len(new),
    rejected_by_keyword_filter=0
)


# Generer forskningsgrunnlag

lines = [
    '# E24 forskningsgrunnlag',
    '',
    'Innhentet: ' + now.isoformat(),
    '',
    '```json',
    json.dumps(summary, ensure_ascii=False, indent=2),
    '```',
    ''
]

if not complete_collection:
    lines += [
        'ADVARSEL: Datainnhentingen er ufullstendig.',
        'Se kildekontrollen ovenfor.',
        ''
    ]

lines += [
    'Maskinell rangering er kun en pekepinn.',
    'Ingen poster er forkastet.',
    'Tidligere sett betyr ikke tidligere journalistisk vurdert.',
    ''
]

for wid, rs in items:
    best = max(
        rs,
        key=lambda r: len(
            str(r.get('abstract') or '')
        )
    )

    lines += [
        f"## {best.get('title') or '(uten tittel)'}",
        (
            f"Historikk-ID: {wid} | "
            f"{'Ny' if wid in new else 'Tidligere sett'} | "
            f"Nøkkelordscore: {score(rs)}"
        )
    ]

    for r in rs:
        metadata = {
            k: v for k, v in r.items()
            if k not in ('abstract', 'title')
        }

        lines.append(
            'Metadata: '
            + json.dumps(metadata, ensure_ascii=False)
        )

    lines += [
        str(
            best.get('abstract')
            or 'Sammendrag mangler.'
        ),
        ''
    ]


# Lagre resultatfiler

(P / 'brief.md').write_text(
    '\n'.join(lines),
    encoding='utf-8'
)

(P / 'summary.json').write_text(
    json.dumps(
        summary,
        ensure_ascii=False,
        indent=2
    ),
    encoding='utf-8'
)


# Oppdater historikk

if complete_collection:
    DB.execute(
        'INSERT OR REPLACE INTO state VALUES(?,?)',
        ('last', now.isoformat())
    )
else:
    print(
        'WARNING: Incomplete collection. '
        'Keeping previous checkpoint.',
        flush=True
    )

DB.commit()
DB.close()

print('\n--- COLLECTION SUMMARY ---', flush=True)
print(json.dumps(summary, ensure_ascii=False, indent=2))
print('\nForskningsgrunnlag lagret i data/brief.md')
