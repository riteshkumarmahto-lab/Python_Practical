# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60

ROWS = [
    (1, "Aarav Sharma", "CSE", 82, "Pass"), (2, "Diya Patel", "ECE", 74, "Pass"),
    (3, "Kabir Singh", "CSE", 55, "Fail"), (4, "Meera Iyer", "MECH", 91, "Pass"),
    (5, "Rohan Gupta", "ECE", 48, "Fail"), (6, "Sana Khan", "CIVIL", 67, "Pass"),
    (7, "Vihaan Das", "MECH", 63, "Pass"), (8, "Isha Verma", "CSE", 88, "Pass"),
    (9, "Arjun Nair", "CIVIL", 59, "Fail"), (10, "Tara Joshi", "ECE", 79, "Pass"),
    (11, "Yash Mehta", "CSE", 45, "Fail"), (12, "Nisha Rao", "MECH", 72, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        records = list(csv.DictReader(f))
    for r in records:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return records


def summary(records):
    scores = [r["Score"] for r in records]
    groups = defaultdict(list)
    for r in records:
        groups[r["Branch"]].append(r["Score"])
    return {
        "overall": {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
                    "min": min(scores), "max": max(scores)},
        "by_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2),
                          "min": min(v), "max": max(v)} for b, v in sorted(groups.items())},
    }


def to_json(filtered, stats):
    with open(os.path.join(BASE, "students_filtered.json"), "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": filtered}, f, indent=4)


def to_xml(filtered):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in filtered:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(os.path.join(BASE, "students_filtered.xml"), encoding="utf-8", xml_declaration=True)


def to_html(filtered, stats):
    rows = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>" for r in filtered)
    branch_rows = "\n".join(
        f"<tr><td>{b}</td><td>{d['count']}</td><td>{d['mean']}</td><td>{d['min']:.0f}</td>"
        f"<td>{d['max']:.0f}</td></tr>" for b, d in stats["by_branch"].items())
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{ font-family: Arial, sans-serif; margin: 30px; background: #f5f7fa; }}
 h1, h2 {{ color: #1f3a5f; }}
 table {{ border-collapse: collapse; width: 70%; margin-bottom: 30px; background: #fff; }}
 th {{ background: #1f3a5f; color: #fff; padding: 10px; }}
 td {{ padding: 8px; border-bottom: 1px solid #ddd; text-align: center; }}
 tr:nth-child(even) {{ background: #eef2f7; }}
</style></head><body>
<h1>Student Report (Score &ge; {THRESHOLD})</h1>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}
</table>
<h2>Branch Summary (all students)</h2>
<table><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>
{branch_rows}
</table></body></html>"""
    with open(os.path.join(BASE, "students_report.html"), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv()
    records = read_csv()
    stats = summary(records)
    print("Overall:", stats["overall"])
    for b, d in stats["by_branch"].items():
        print(f"  {b:<6}", d)
    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(records)} records have Score >= {THRESHOLD}")
    to_json(filtered, stats)
    to_xml(filtered)
    to_html(filtered, stats)
    print("Created: students.csv, students_filtered.json, students_filtered.xml, students_report.html")


if __name__ == "__main__":
    main()
