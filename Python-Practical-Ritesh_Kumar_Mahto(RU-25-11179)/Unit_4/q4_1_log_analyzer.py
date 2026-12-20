# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request served from cache", "Backup completed successfully",
             "Service started on port 8080", "Health check passed", "Session created for user"],
    "WARNING": ["Disk usage above 80 percent", "Slow response from database", "Memory usage is high",
                "Retrying failed request"],
    "ERROR": ["Database connection failed", "Request timeout after 30 seconds",
              "Unhandled exception in payment service", "Disk write failed"],
}


def generate_log(path, lines=30):
    """Write mode 'w': create a sample log file."""
    random.seed(7)
    t = datetime(2026, 12, 1, 8, 0, 0)
    with open(path, "w") as f:
        for _ in range(lines):
            t += timedelta(minutes=random.randint(1, 45))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyse(path):
    """Read mode 'r': count lines/words/chars/levels and word frequency."""
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(path, "r") as f:
        for line in f:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)
            parts = line.strip().split(" ", 3)       # date, time, level, message
            levels[parts[2]] += 1
            for w in re.findall(r"[a-zA-Z]+", parts[3].lower()):
                words[w] += 1
    return total_lines, total_words, total_chars, levels, words


def write_report(path, stats):
    lines, words, chars, levels, freq = stats
    with open(path, "w") as f:
        f.write("=" * 40 + "\n SERVER LOG ANALYSIS REPORT\n" + "=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (in messages):\n")
        for rank, (w, c) in enumerate(freq.most_common(5), 1):
            f.write(f"  {rank}. {w:<12} {c}\n")


def append_audit(path):
    """Append mode 'a': add an execution timestamp."""
    with open(path, "a") as f:
        f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log(LOG)
    stats = analyse(LOG)
    write_report(REPORT, stats)
    append_audit(AUDIT)
    with open(REPORT) as f:
        print(f.read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
