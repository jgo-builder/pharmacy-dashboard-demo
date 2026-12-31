#!/usr/bin/env python3
"""Make deterministic, fictional sample data for the Pharmacy Productivity Dashboard demo.

Every name, site, drug and number here is made up. The same --seed always gives the
same files, so screenshots and tests are repeatable.

Usage:
    python tools/make_sample_data.py                      # writes sample-data/
    python tools/make_sample_data.py --out my-folder --seed 7 --days 365

Writes (by default about six months of weekdays, a few thousand visits):
    visits.csv         one row per pharmacy visit (the main table)
    compounding.csv    one row per compounded dose
    staff.csv          staff directory (roles and home sites, no contact details)
    sites.csv          site list
    research.csv       one row per research-study dose
    dashboard-data.json  all of the above in one file, the shape the dashboard loads
"""
import argparse, csv, json, os, random
from datetime import date, timedelta

SITES = [
    # id, name, relative volume
    ("north", "North Clinic", 1.00),
    ("south", "South Clinic", 0.80),
    ("downtown", "Downtown Infusion", 1.25),
    ("east", "Eastside Clinic", 0.55),
    ("west", "Westside Infusion", 0.65),
]
STAFF = (
    [("T%02d" % i, "Tech " + chr(64 + i), "Pharmacy technician") for i in range(1, 11)]
    + [("P%02d" % i, "Pharmacist " + chr(64 + i), "Pharmacist") for i in range(1, 6)]
)
PROVIDERS = ["Provider " + c for c in "ABCDEFGH"]
WORKFLOWS = [("Standard infusion", 0.62), ("Short infusion", 0.18), ("Injection", 0.12), ("Same-day add-on", 0.08)]
DRUGS = [("Drug " + c, 1.0 + 0.15 * i) for i, c in enumerate("ABCDEFGHIJ")]
PAYERS = [("Plan A", 0.34), ("Plan B", 0.26), ("Plan C", 0.18), ("Plan D", 0.12), ("Self-pay", 0.10)]
STUDIES = ["Study 101", "Study 102", "Study 203", "Study 204"]


def pick(rng, pairs):
    x, acc = rng.random(), 0.0
    for v, w in pairs:
        acc += w
        if x <= acc:
            return v
    return pairs[-1][0]


def generate(seed=20261030, days=182, end=date(2026, 10, 30)):
    rng = random.Random(seed)
    start = end - timedelta(days=days - 1)
    techs = [s for s in STAFF if s[2] == "Pharmacy technician"]
    rphs = [s for s in STAFF if s[2] == "Pharmacist"]
    visits, comp, research = [], [], []
    vid = cid = rid = 0
    d = start
    while d <= end:
        if d.weekday() < 5:
            trend = 1.0 + 0.0006 * (d - start).days          # slow growth over the year
            for sid, sname, vol in SITES:
                n = max(1, int(rng.gauss(6 * vol * trend, 1.4)))
                for _ in range(n):
                    vid += 1
                    wf = pick(rng, WORKFLOWS)
                    drug, dmul = DRUGS[rng.randrange(len(DRUGS))]
                    tech = rng.choice(techs)
                    rph = rng.choice(rphs)
                    status = "complete"
                    x = rng.random()
                    if x < 0.045:
                        status = "incomplete"
                    elif x < 0.065:
                        status = "cancelled"
                    base = {"Standard infusion": 11, "Short infusion": 7, "Injection": 4, "Same-day add-on": 14}[wf]
                    response = max(1, round(rng.lognormvariate(0, 0.35) * (base * 0.45), 1))
                    cycle = max(response + 2, round(rng.lognormvariate(0, 0.3) * base * 3.2 * dmul ** 0.3, 1))
                    mix = max(2, round(rng.lognormvariate(0, 0.28) * (6 + 2.5 * dmul), 1))
                    visits.append({
                        "visit_id": "V%05d" % vid,
                        "date": d.isoformat(),
                        "site": sname,
                        "workflow": wf,
                        "drug": drug,
                        "payer": pick(rng, PAYERS),
                        "provider": rng.choice(PROVIDERS),
                        "technician": tech[1],
                        "pharmacist": rph[1],
                        "status": status,
                        "response_min": response if status != "cancelled" else "",
                        "cycle_min": cycle if status == "complete" else "",
                        "two_person_check": "yes" if rng.random() < (0.93 if sid != "east" else 0.84) else "no",
                        "clarification": "yes" if rng.random() < 0.035 else "no",
                    })
                    if status != "cancelled" and wf != "Injection":
                        cid += 1
                        comp.append({
                            "dose_id": "D%05d" % cid,
                            "visit_id": "V%05d" % vid,
                            "date": d.isoformat(),
                            "site": sname,
                            "drug": drug,
                            "prepared_by": tech[1],
                            "checked_by": rph[1],
                            "mix_min": mix,
                            "rework": "yes" if rng.random() < 0.03 else "no",
                        })
            if rng.random() < 0.7:
                for _ in range(rng.randint(1, 4)):
                    rid += 1
                    research.append({
                        "research_dose_id": "R%04d" % rid,
                        "date": d.isoformat(),
                        "site": rng.choice(SITES)[1],
                        "study": rng.choice(STUDIES),
                        "verified_by_two": "yes" if rng.random() < 0.9 else "no",
                        "prep_min": round(rng.uniform(12, 45), 1),
                    })
        d += timedelta(days=1)
    staff = [{"staff_id": i, "name": n, "role": r, "home_site": SITES[k % len(SITES)][1]}
             for k, (i, n, r) in enumerate(STAFF)]
    sites = [{"site_id": s[0], "name": s[1]} for s in SITES]
    return {
        "meta": {"format": "pharmacy-dashboard-demo/1", "sample": True,
                 "note": "Fictional sample data. Every name, site and number is made up.",
                 "period_start": start.isoformat(), "period_end": end.isoformat()},
        "sites": sites, "staff": staff, "visits": visits,
        "compounding": comp, "research": research,
    }


def write(data, out):
    os.makedirs(out, exist_ok=True)
    for key in ("visits", "compounding", "staff", "sites", "research"):
        rows = data[key]
        with open(os.path.join(out, key + ".csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(out, "dashboard-data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(here), "sample-data"))
    ap.add_argument("--seed", type=int, default=20261030)
    ap.add_argument("--days", type=int, default=182)
    a = ap.parse_args()
    data = generate(a.seed, a.days)
    write(data, a.out)
    print("wrote %d visits, %d compounded doses, %d research doses to %s" % (
        len(data["visits"]), len(data["compounding"]), len(data["research"]), a.out))
