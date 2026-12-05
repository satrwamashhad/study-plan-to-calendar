#!/usr/bin/env python3
"""Make a study timetable (.ics calendar file) from a list of subjects and exam dates.
No dependencies. Each subject gets study blocks on the days you choose, until its exam.

Usage:
  python3 study_plan.py subjects.csv --start 2027-01-02 --out study.ics
subjects.csv columns: subject,exam_date,hours_per_week
"""
import csv, argparse, datetime as dt

def blocks(subject, exam, hours, start, days):
    per = max(1, round(hours / len(days)))
    d = start
    while d < exam:
        if d.weekday() in days:
            yield d, per
        d += dt.timedelta(days=1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("--start", required=True)
    ap.add_argument("--out", default="study.ics")
    ap.add_argument("--days", default="5,6,0,1,2", help="weekday numbers, Mon=0 ... Sat=5, Sun=6")
    ap.add_argument("--hour", type=int, default=17, help="start hour")
    a = ap.parse_args()
    start = dt.date.fromisoformat(a.start)
    days = [int(x) for x in a.days.split(",")]
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//satrwamashhad//study-plan//EN"]
    n = 0
    t0 = a.hour
    with open(a.csv, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            exam = dt.date.fromisoformat(r["exam_date"])
            for d, h in blocks(r["subject"], exam, float(r["hours_per_week"]), start, days):
                s = dt.datetime.combine(d, dt.time(t0)); e = s + dt.timedelta(hours=h)
                n += 1
                out += ["BEGIN:VEVENT", f"UID:{n}-{d}@study-plan",
                        f"DTSTAMP:{dt.datetime.utcnow():%Y%m%dT%H%M%SZ}",
                        f"DTSTART:{s:%Y%m%dT%H%M%S}", f"DTEND:{e:%Y%m%dT%H%M%S}",
                        f"SUMMARY:Study: {r['subject']}", "END:VEVENT"]
            exam_dt = dt.datetime.combine(exam, dt.time(9))
            n += 1
            out += ["BEGIN:VEVENT", f"UID:{n}-exam@study-plan",
                    f"DTSTAMP:{dt.datetime.utcnow():%Y%m%dT%H%M%SZ}",
                    f"DTSTART:{exam_dt:%Y%m%dT%H%M%S}", f"DTEND:{exam_dt+dt.timedelta(hours=2):%Y%m%dT%H%M%S}",
                    f"SUMMARY:EXAM: {r['subject']}", "END:VEVENT"]
    out.append("END:VCALENDAR")
    open(a.out, "w", encoding="utf-8", newline="").write("\r\n".join(out) + "\r\n")
    print(f"wrote {n} events to {a.out}")

if __name__ == "__main__":
    main()
