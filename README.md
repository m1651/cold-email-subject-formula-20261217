# The Cold-Email Subject Line Formula

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/m1651/cold-email-subject-formula-20261217/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/m1651/cold-email-subject-formula-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

An entry for the make.fun competition "The Cold-Email Subject Line Formula". The program writes one reusable fill-in cold-email subject-line formula plus one filled example (under 40 words total) to `/output/entry.txt`. The formula pairs the recipient's recent change with a peer company's metric win and a concrete, low-effort 1-page asset offer, so an outreach team can refill it for a different recipient, offer, or sender without rewriting.

## How to run

```bash
python3 main.py
```

This creates `/output/` if needed and writes the entry text to `/output/entry.txt` (UTF-8, 1–280 characters). If `/output` is not writable locally, it falls back to `./output/entry.txt`. No dependencies beyond the Python standard library.
