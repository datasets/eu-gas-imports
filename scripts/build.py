"""Build data/*.csv from archive/nrg_ti_gas.csv (Eurostat, natural gas imports by partner).
    python3 scripts/build.py        (standard library only)

The EU-27 figure for a partner is the sum of the member states' imports from it, so the EU total
includes gas traded between member states. Imports from outside the EU ("extra-EU") are the sum
over partners that are not member states, including Eurostat's residual partners (other European
countries, not specified...). Partners are countries of origin in this annual table.

eu-imports-by-origin.csv: EU-27 imports from each non-EU partner per year, with its share of
extra-EU imports. eu-main-suppliers.csv: the same for the main suppliers plus the extra-EU total
(the chart's input). member-state-imports.csv: each member state's imports by partner, including
other member states. Rows that are zero, missing or confidential in the source are left out (a
missing main supplier is written blank). Stops if the header changes, a partner code has no name,
or extra-EU plus intra-EU imports do not add up to the EU total.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["DATAFLOW", "LAST UPDATE", "freq", "siec", "partner", "unit", "geo", "TIME_PERIOD", "OBS_VALUE",
          "OBS_FLAG", "CONF_STATUS"]
EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT",
      "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
MAIN = {"RU": "Russia", "NO": "Norway", "US": "United States", "DZ": "Algeria", "QA": "Qatar",
        "AZ": "Azerbaijan", "UK": "United Kingdom", "NG": "Nigeria"}

names = {}
with open(ROOT / "archive" / "partner.tsv", encoding="utf-8") as f:
    for line in f:
        code, _, label = line.rstrip("\n").partition("\t")
        names[code] = label.replace(" (aggregate changing according to the context)", "").replace("Kosovo*", "Kosovo")

with open(ROOT / "archive" / "nrg_ti_gas.csv", newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    v = {}
    for x in r:
        if x["geo"] not in EU and x["geo"] != "EU27_2020":
            continue
        if x["siec"] != "G3000" or x["unit"] != "MIO_M3":
            raise SystemExit(f"build: unexpected series {x['siec']} {x['unit']}")
        if x["OBS_VALUE"] == "" or x["CONF_STATUS"]:
            continue  # not reported or confidential: no figure
        if x["partner"] not in names:
            raise SystemExit(f"build: no name for partner {x['partner']}")
        v[(x["geo"], x["partner"], int(x["TIME_PERIOD"]))] = float(x["OBS_VALUE"])

years = sorted({k[2] for k in v if k[0] == "EU27_2020"})
if years[0] != 1990 or years != list(range(1990, years[-1] + 1)):
    raise SystemExit(f"build: EU-27 years not continuous from 1990: {years[:2]}..{years[-2:]}")

extra = collections.defaultdict(float)
for (geo, p, y), val in v.items():
    if geo == "EU27_2020" and p != "TOTAL" and p not in EU:
        extra[y] += val
for y in years:  # extra-EU plus intra-EU should give the reported total
    intra = sum(v.get(("EU27_2020", p, y), 0) for p in EU)
    tot = v.get(("EU27_2020", "TOTAL", y))
    if tot is None or abs(extra[y] + intra - tot) > max(5, 0.005 * tot):
        raise SystemExit(f"build: {y}: extra {extra[y]:.0f} + intra {intra:.0f} != total {tot}")


def mcm(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


origin = []
for y in years:
    for p in sorted({k[1] for k in v if k[0] == "EU27_2020" and k[2] == y}):
        val = v[("EU27_2020", p, y)]
        if p == "TOTAL" or p in EU or val == 0:
            continue
        origin.append([y, p, names[p], mcm(val), f"{100 * val / extra[y]:.1f}"])
write("eu-imports-by-origin.csv", ["year", "partner_code", "partner", "imports_mcm", "share_of_extra_eu"], origin)

main = []
for y in years:
    for code, name in MAIN.items():
        val = v.get(("EU27_2020", code, y))
        if val is None:
            main.append([y, name, "", "", ""])
            continue
        main.append([y, name, mcm(val), f"{val / 1000:.1f}", f"{100 * val / extra[y]:.1f}"])
    rest = extra[y] - sum(v.get(("EU27_2020", c, y), 0) for c in MAIN)
    main.append([y, "Other and not specified", mcm(rest), f"{rest / 1000:.1f}", f"{100 * rest / extra[y]:.1f}"])
    main.append([y, "All imports from outside the EU", mcm(extra[y]), f"{extra[y] / 1000:.1f}", "100.0"])
write("eu-main-suppliers.csv", ["year", "supplier", "imports_mcm", "imports_bcm", "share_of_extra_eu"], main)

members = []
for geo in EU:
    for y in years:
        for p in sorted({k[1] for k in v if k[0] == geo and k[2] == y}):
            val = v[(geo, p, y)]
            if val == 0:
                continue
            members.append([y, geo, names[geo], p, "Total" if p == "TOTAL" else names[p], mcm(val)])
write("member-state-imports.csv", ["year", "importer_code", "importer", "partner_code", "partner", "imports_mcm"], members)
