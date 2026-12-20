# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

def create_sample_log():
    sample_lines = [
        "2026-12-01 09:00:00 INFO Server started successfully",
        "2026-12-01 09:02:10 INFO User login completed",
        "2026-12-01 09:05:21 WARNING High memory usage detected",
        "2026-12-01 09:08:30 ERROR Database connection failed",
        "2026-12-01 09:10:00 INFO Retrying database connection",
        "2026-12-01 09:12:45 INFO Database connection restored",
        "2026-12-01 09:15:12 WARNING Disk space is getting low",
        "2026-12-01 09:18:03 INFO Backup process started",
        "2026-12-01 09:20:44 INFO Backup process completed",
        "2026-12-01 09:22:15 ERROR Payment service timeout",
        "2026-12-01 09:24:00 INFO Payment service restarted",
        "2026-12-01 09:26:31 INFO New user registered",
        "2026-12-01 09:28:10 WARNING Multiple login attempts",
        "2026-12-01 09:30:00 INFO Report generation started",
        "2026-12-01 09:32:22 INFO Report generation completed",
        "2026-12-01 09:34:50 ERROR File permission denied",
        "2026-12-01 09:36:00 INFO Permission updated",
        "2026-12-01 09:38:15 INFO Server health check passed",
        "2026-12-01 09:40:00 WARNING CPU usage is high",
        "2026-12-01 09:42:30 INFO Server running normally"
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(sample_lines) + "\n")

def analyze_log():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    lines = content.splitlines()
    words = re.findall(r"\b[\w-]+\b", content.lower())
    levels = Counter()
    for line in lines:
        for level in ("INFO", "WARNING", "ERROR"):
            if f" {level} " in line:
                levels[level] += 1

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        "",
        "Severity counts:"
    ]
    for level in ("INFO", "WARNING", "ERROR"):
        report.append(f"{level}: {levels[level]}")
    report += ["", "Top 5 frequent words:"]
    report += [f"{word}: {count}" for word, count in Counter(words).most_common(5)]

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))
    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nSaved {REPORT_FILE} and updated {AUDIT_FILE}.")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
