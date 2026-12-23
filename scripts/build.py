"""Build the monthly Economic Policy Uncertainty index for the world and 20 countries from the workbook at
https://www.policyuncertainty.com/all_country_data.html

Writes data/countries.csv, data/global.csv, data/country-records.csv and data/china-scmp.csv.
Needs openpyxl (the source marks estimated values only by a yellow cell fill).
Run: python3 scripts/build.py [--save-raw]
"""
import csv
import hashlib
import io
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.policyuncertainty.com/media/All_Country_Data.xlsx"
YELLOW = "FFFF00"
# Source column -> (name, ISO 3166 alpha-3 code)
COUNTRIES = {
    "Australia": ("Australia", "AUS"), "Brazil": ("Brazil", "BRA"), "Canada": ("Canada", "CAN"),
    "Chile": ("Chile", "CHL"), "China": ("China", "CHN"), "France": ("France", "FRA"),
    "Germany": ("Germany", "DEU"), "Greece": ("Greece", "GRC"), "India": ("India", "IND"),
    "Ireland": ("Ireland", "IRL"), "Italy": ("Italy", "ITA"), "Japan": ("Japan", "JPN"),
    "Korea": ("South Korea", "KOR"), "Mexico": ("Mexico", "MEX"), "Pakistan": ("Pakistan", "PAK"),
    "Russia": ("Russia", "RUS"), "Spain": ("Spain", "ESP"), "Singapore": ("Singapore", "SGP"),
    "UK": ("United Kingdom", "GBR"), "US": ("United States", "USA"),
}
OTHER = ["Year", "Month", "GEPU_current", "GEPU_ppp", "SCMP China", "Mainland China"]
NOT_OWN_PRESS = {"Singapore"}  # a trade-weighted average of 17 other countries' indices


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(5):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except urllib.error.HTTPError:
            raise  # a refusal is an answer
        except OSError:  # dropped connection
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def write(name, header, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    raw = fetch(URL)
    if "--save-raw" in sys.argv:
        (ROOT / "archive").mkdir(exist_ok=True)
        (ROOT / "archive" / "All_Country_Data.xlsx").write_bytes(raw)
        print("sha256", hashlib.sha256(raw).hexdigest())
    ws = openpyxl.load_workbook(io.BytesIO(raw))["EPU"]
    rows = list(ws.iter_rows())
    head = [c.value for c in rows[0] if c.value is not None]
    assert sorted(head) == sorted([*COUNTRIES, *OTHER]), f"columns changed: {head}"
    assert any(str(r[0].value).startswith("Yellow-highlighted entries are imputed") for r in rows), "imputation note gone"

    series = {h: [] for h in head[2:]}  # column -> [(month, index, estimated)]
    months = []
    for r in rows[1:]:
        year, month = r[0].value, r[1].value
        if not isinstance(month, (int, float)):
            continue  # footnotes
        months.append((int(year), int(month)))
        date = f"{int(year)}-{int(month):02d}-01"
        for i, h in enumerate(head[2:], start=2):
            v = r[i].value
            if v is None:
                continue
            assert isinstance(v, (int, float)) and 0 <= v < 5000, (h, date, v)
            assert v > 0 or h == "SCMP China", (h, date, "zero")  # that index has months with no matching article
            fill = r[i].fill
            assert not fill.fill_type or str(fill.fgColor.rgb)[-6:] == YELLOW, ("unexpected cell colour", h, date)
            series[h].append((date, round(v, 2), bool(fill.fill_type)))
    assert months[0] == (1985, 1) and len(months) >= 503, (months[0], len(months))
    assert all(b == ((a[0], a[1] + 1) if a[1] < 12 else (a[0] + 1, 1)) for a, b in zip(months, months[1:])), "month gap"
    for h, s in series.items():
        span = (int(s[-1][0][:4]) - int(s[0][0][:4])) * 12 + int(s[-1][0][5:7]) - int(s[0][0][5:7]) + 1
        assert len(s) == span, f"gap inside {h}"
    # The China column is the mainland index from 2000 (earlier values are estimates), so the duplicate is dropped
    assert [x[:2] for x in series["China"] if x[0] >= "2000"] == [x[:2] for x in series["Mainland China"]]
    # The yellow marking must still be there: Pakistan has no newspaper counts before August 2010
    first_counted = {h: next(d for d, _, est in s if not est) for h, s in series.items()}
    assert first_counted["Pakistan"] == "2010-08-01" and first_counted["India"] == "2003-01-01", first_counted

    write("countries", ["month", "country", "country_code", "index", "estimated"],
          [[d, *COUNTRIES[h], f"{v:.2f}", str(est).lower()] for h in COUNTRIES for d, v, est in series[h]])

    ppp = {d: v for d, v, _ in series["GEPU_ppp"]}
    assert series["GEPU_current"][0][0] == "1997-01-01" and len(ppp) == len(series["GEPU_current"]) >= 359
    write("global", ["month", "index_current_prices", "index_ppp"],
          [[d, f"{v:.2f}", f"{ppp[d]:.2f}"] for d, v, _ in series["GEPU_current"]])

    write("china-scmp", ["month", "index"], [[d, f"{v:.2f}"] for d, v, _ in series["SCMP China"]])

    records = []
    for h, (name, code) in COUNTRIES.items():
        s = [(d, v) for d, v, est in series[h] if not est]
        rec = max(s, key=lambda x: x[1])
        records.append([name, code, str(h not in NOT_OWN_PRESS).lower(), s[0][0], s[-1][0], rec[0], f"{rec[1]:.2f}",
                        f"{sum(v for _, v in s) / len(s):.2f}", f"{s[-1][1]:.2f}"])
    write("country-records", ["country", "country_code", "own_newspapers", "first_month", "last_month", "record_month",
                              "record_index", "average_index", "last_index"], records)

    april = {r[0] for r in records if r[2] == "true" and r[5] == "2025-04-01"}
    if april != {"Australia", "Brazil", "France", "Germany", "Ireland", "United States"}:
        print(f"::warning::the page says six countries peaked in April 2025; the data now says {sorted(april)}")
    print(f"{len(series) - 4} countries, {sum(len(series[h]) for h in COUNTRIES)} country-months, "
          f"{len(ppp)} global months, to {months[-1]}")


if __name__ == "__main__":
    main()
