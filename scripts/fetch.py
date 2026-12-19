"""Download Eurostat's natural gas imports by partner country (nrg_ti_gas) into archive/.
    python3 scripts/fetch.py        (standard library only)

One filtered SDMX-CSV query: annual imports of natural gas (G3000) in million cubic metres, every
reporting country and partner, from 1990. Also Eurostat's PARTNER codelist for the partner names.
Writes archive/ (as downloaded) and archive/sources.json (URLs, bytes, sha256, date). Requests carry
an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/"
FILES = {
    "nrg_ti_gas.csv": BASE + "data/nrg_ti_gas/A.G3000..MIO_M3./?format=SDMX-CSV&compressed=false",
    "partner.tsv": BASE + "codelist/ESTAT/PARTNER?format=TSV",
}

files = []
for name, url in FILES.items():
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300) as r:
                body = r.read()
            break
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{url}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "dataset": "nrg_ti_gas", "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
