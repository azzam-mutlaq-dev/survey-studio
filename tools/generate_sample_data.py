"""Regenerate the deterministic, fictional Survey Studio sample dataset.

The records are constructed from fixed cyclic rules. No random numbers, imported
records, or real-person attributes are used.
"""
import csv
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "sample_survey.csv"
REGIONS = ("الشمال", "الوسط", "الجنوب", "North", "Central", "South")
LANGUAGES = ("ar", "en")
COMPLETION = ("No", "Yes")
FIELDS = (
    "Synthetic response ID",
    "Language",
    "Region",
    "Satisfaction (1-5)",
    "Recommendation score (0-10)",
    "Completed",
)


def records():
    """Yield 60 fictional rows from a stable cyclic pattern."""
    for index in range(1, 61):
        yield {
            FIELDS[0]: f"SYN-{index:03d}",
            FIELDS[1]: LANGUAGES[(index // 2) % len(LANGUAGES)],
            FIELDS[2]: REGIONS[(index * 7) % len(REGIONS)],
            FIELDS[3]: 1 + ((index * 3) % 5),
            FIELDS[4]: (index * 7) % 11,
            FIELDS[5]: COMPLETION[(index * 5) % len(COMPLETION)],
        }


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records())
    print(f"Wrote {OUTPUT} with 60 deterministic fictional records.")


if __name__ == "__main__":
    main()
