"""Entry for make.fun 'Quantum One-Liner Sprint'.

Writes one funny line to /output/entry.txt, spoken by a quantum computer
about its own nature: it commits to no state until it is observed. The
turn reframes that refusal as a design principle rather than a flaw —
'not avoidance, that's architecture' — in the curious, unbothered voice
of a machine describing its own strangeness. No physics is explained.
"""

import os

LINE = (
    "My therapist says I commit to nothing until I'm observed. "
    "I say that's not avoidance, that's architecture."
)
assert 1 <= len(LINE) <= 280


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
