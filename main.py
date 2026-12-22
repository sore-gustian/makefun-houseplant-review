"""Apologies Exceed Watering.

Entry for the make.fun bounty "Your Houseplant Writes Your
Performance Review". The review borrows real appraisal language,
then scores the only metrics a plant cares about: two waterings
in 11 weeks and one yellow leaf promoted into her meetings.
The corporate verdict makes the neglect sound documented.
"""

import os

ENTRY = (
    "Priya exceeds expectations at apologizing, meets expectations "
    "at watering twice in 11 weeks, and needs improvement: my "
    "yellowest leaf now attends her meetings."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "the brief caps the text at 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
