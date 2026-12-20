# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from statistics import mean
from collections import defaultdict

CSV_FILE = "students.csv"

def create_csv():
    records = [
        ["ID", "Name", "Branch", "Score", "Status"],
        [1, "Aarav", "CSE", 88, "Pass"],
        [2, "Riya", "ECE", 76, "Pass"],
        [3, "Kabir", "CSE", 92, "Pass"],
        [4, "Ananya", "ME", 64, "Pass"],
        [5, "Ishaan", "ECE", 39, "Fail"],
        [6, "Diya", "CSE", 81, "Pass"],
        [7, "Arjun", "ME", 55, "Pass"],
        [8, "Mira", "ECE", 95, "Pass"],
        [9, "Vivaan", "CSE", 47, "Pass"],
        [10, "Sara", "ME", 72, "Pass"]
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(records)

def main():
    create_csv()
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    for row in records:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])

    threshold = float(input("Enter minimum score threshold (default 40): ") or 40)
    filtered = [row for row in records if row["Score"] >= threshold]

    grouped = defaultdict(list)
    for row in records:
        grouped[row["Branch"]].append(row["Score"])

    print("\n--- SUMMARY BY BRANCH ---")
    for branch, scores in sorted(grouped.items()):
        print(f"{branch}: count={len(scores)}, mean={mean(scores):.2f}, "
              f"min={min(scores):.2f}, max={max(scores):.2f}")

    with open("cleaned_students.json", "w", encoding="utf-8") as file:
        json.dump(filtered, file, indent=4)

    root = ET.Element("Students")
    for row in filtered:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

    rows_html = "".join(
        "<tr>" + "".join(f"<td>{escape(str(row[key]))}</td>"
                         for key in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>"
        for row in filtered
    )
    html = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #777;padding:9px;text-align:left}
th{background:#24476b;color:white}tr:nth-child(even){background:#eef3f8}</style>
</head><body><h2>Filtered Student Report</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + rows_html + "</table></body></html>"
    with open("student_report.html", "w", encoding="utf-8") as file:
        file.write(html)

    print(f"\nRecords meeting threshold {threshold}: {len(filtered)}")
    print("Created cleaned_students.json, cleaned_students.xml and student_report.html.")

if __name__ == "__main__":
    main()
