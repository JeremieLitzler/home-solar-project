"""Rebuild data/consumption.sqlite from ../shelly-data-extracts (stdlib only).

Usage: python scripts/build_db.py [path-to-shelly-data-extracts]

Times: enedis and shelly_1h are local time as exported; shelly_1min.ts is UTC epoch seconds
(use the shelly_1min_local view). S1 meters are whole phases and include the S2/S3 sub-circuits:
never add all meters together. Missing Enedis readings ("NA", "N/A") are NULL, not 0.
"""
import csv
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "shelly-data-extracts"
DB = ROOT / "data" / "consumption.sqlite"


def num(text):
    text = (text or "").strip()
    return None if text in ("", "NA", "N/A") else float(text)


def rows(pattern):
    files = sorted(SRC.glob(pattern))
    if not files:
        sys.exit(f"No file matches {SRC / pattern}")
    for path in files:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                yield path, row


# Shelly 2 (IA, IB) was rewired at this local time, see download-local-shelly-readings/INSTRUCTIONS.md.
REWIRED = "2026-09-06 11:00"
# label: (device, channel, measured from, measured until)
METERS = {
    "S1-IA-phase-etage-eclairage-chauffe-eau-lave-vaisselle": ("8C4F00DCA978", "IA", None, None),
    "S1-IB-phase-cuisine-salon": ("8C4F00DCA978", "IB", None, None),
    "S1-IC-phase-etage-prises-et-pac": ("8C4F00DCA978", "IC", None, None),
    "S2-IA-pac-air-air-salon-et-cuisine": ("6825DDD243FC", "IA", None, REWIRED),
    "S2-IA-chauffe-eau": ("6825DDD243FC", "IA", REWIRED, None),
    "S2-IB-pac-air-air-etage": ("6825DDD243FC", "IB", None, REWIRED),
    "S2-IB-lave-vaisselle": ("6825DDD243FC", "IB", REWIRED, None),
    "S2-IC-studio": ("6825DDD243FC", "IC", None, None),
    "S3-IA-pac-air-air-etage": ("A4F00FCC9928", "IA", None, None),
    "S3-IB-pac-air-air-salon-et-cuisine": ("A4F00FCC9928", "IB", None, None),
    "S3-IC-pac-air-eau": ("A4F00FCC9928", "IC", None, None),
}
CLOUD_S3 = {"S3-pac-air-air (étage)": "IA", "S3-pac-air-air (cuisine-salon)": "IB", "S3-pac-air-eau": "IC"}
DEVICES = {"S1": "8C4F00DCA978", "S2": "6825DDD243FC", "S3": "A4F00FCC9928"}


def meter(device, channel, local_time):
    for label, (dev, chan, start, end) in METERS.items():
        if (dev, chan) == (device, channel) and (not start or local_time >= start) and (not end or local_time < end):
            return label
    raise ValueError(f"No meter for {device} {channel} at {local_time}")


def cloud_rows():
    for path, r in rows("shelly-cloud-1h-readings/*/20*.csv"):
        name = path.parent.name
        channel = CLOUD_S3.get(name) or name.rsplit("-", 1)[1]
        yield meter(DEVICES[name[:2]], channel, r["time"]), r["time"], num(r["consumption_wh"])


def local_rows():
    for path, r in rows("shelly-1min-readings/*/20*.csv"):
        # folder: emdata_<device id>-<channel>-<name>
        device, channel = path.parent.name.removeprefix("emdata_").split("-")[:2]
        ts = int(r["timestamp"])
        local = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M")
        yield (meter(device, channel, local), ts, num(r["total_act_energy"]), num(r["total_act_ret_energy"]),
               num(r["max_act_power"]), num(r["min_act_power"]))


DB.parent.mkdir(exist_ok=True)
DB.unlink(missing_ok=True)
con = sqlite3.connect(DB)
con.execute("PRAGMA foreign_keys = ON")
con.executescript("""
CREATE TABLE meter (label TEXT PRIMARY KEY, device_id TEXT NOT NULL, channel TEXT NOT NULL,
                    measured_from TEXT, measured_until TEXT);
CREATE TABLE enedis (start TEXT PRIMARY KEY, kw REAL, kwh REAL);
CREATE TABLE shelly_1min (meter_label TEXT NOT NULL REFERENCES meter(label), ts INTEGER, wh REAL,
                          returned_wh REAL, max_w REAL, min_w REAL, PRIMARY KEY (meter_label, ts));
CREATE TABLE shelly_1h (meter_label TEXT NOT NULL REFERENCES meter(label), start TEXT, wh REAL,
                        PRIMARY KEY (meter_label, start));
CREATE VIEW shelly_1min_local AS SELECT datetime(ts, 'unixepoch', 'localtime') AS start, * FROM shelly_1min;
""")
con.executemany("INSERT INTO meter VALUES (?,?,?,?,?)", ((label, *v) for label, v in METERS.items()))
# shortcut: INSERT OR REPLACE keeps one row per key (e.g. the repeated autumn DST hour), switch to UTC keys if that hour matters
con.executemany("INSERT OR REPLACE INTO enedis VALUES (?,?,?)", (
    (r["start"], num(r["kw"]), num(r["kwh"])) for _, r in rows("enedis-hourly-readings/20*.csv")))
con.executemany("INSERT OR REPLACE INTO shelly_1h VALUES (?,?,?)", cloud_rows())
con.executemany("INSERT OR REPLACE INTO shelly_1min VALUES (?,?,?,?,?,?)", local_rows())
con.commit()

for table, key in (("enedis", "start"), ("shelly_1h", "start"), ("shelly_1min", "ts")):
    count, first, last = con.execute(
        f"SELECT count(*), min({key}), max({key}) FROM {table}").fetchone()
    assert count, f"{table} is empty"
    print(f"{table}: {count} rows, {first} to {last}")

# self-check: the rewiring date splits Shelly 2 IA/IB correctly in both Shelly tables
assert meter("6825DDD243FC", "IA", "2026-09-06 10:59") == "S2-IA-pac-air-air-salon-et-cuisine"
assert meter("6825DDD243FC", "IA", REWIRED) == "S2-IA-chauffe-eau"
assert not con.execute("PRAGMA foreign_key_check").fetchall()
con.close()
