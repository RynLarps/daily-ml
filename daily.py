"""Add today's ML tip to the log and README. Stdlib only, safe to run twice."""
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START = date(2026, 12, 9)
MANILA = timezone(timedelta(hours=8))  # Philippines has no daylight saving time
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def main():
    today = datetime.now(MANILA).date()
    if len(sys.argv) > 1:  # optional override for testing: python daily.py 2026-12-25
        today = date.fromisoformat(sys.argv[1])

    tips = json.loads((ROOT / "tips.json").read_text(encoding="utf-8"))
    days = (today - START).days
    tip = tips[days % len(tips)]
    day_n = days + 1
    nice = f"{MONTHS[today.month - 1]} {today.day}, {today.year}"

    log = ROOT / "log" / f"{today.year}" / f"{today.month:02d}.md"
    heading = f"## {nice} · "
    existing = log.read_text(encoding="utf-8") if log.exists() else ""
    if heading in existing:
        print(f"{nice} already logged, nothing to do")
        return

    log.parent.mkdir(parents=True, exist_ok=True)
    if not existing:
        existing = f"# {MONTHS[today.month - 1]} {today.year}\n"
    entry = f"\n{heading}{tip['title']}\n\n{tip['body']}\n"
    log.write_text(existing.rstrip("\n") + "\n" + entry, encoding="utf-8")

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    section = (
        "<!-- today:start -->\n"
        f"**Day {day_n}** · {nice}\n\n"
        f"### {tip['title']}\n\n"
        f"{tip['body']}\n"
        "<!-- today:end -->"
    )
    text = re.sub(r"<!-- today:start -->.*?<!-- today:end -->",
                  lambda m: section, text, flags=re.S)
    readme.write_text(text, encoding="utf-8")

    msg = f"day {day_n}: {tip['title'].lower()}"
    (ROOT / ".commit_msg").write_text(msg + "\n", encoding="utf-8")
    print(msg)


if __name__ == "__main__":
    main()
