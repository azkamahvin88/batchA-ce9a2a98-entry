# Study — 2 A.M. Bank Text: One Liner

Competition: `u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98` (free entry,
blind rounds, deadline 2026-12-16T23:50:00Z).

## What I checked before writing

- Fetched the kit manifest with `fetch-kit.mjs` (the API returned the kit
  manifest JSON, saved as `kit.json` in the kit directory, rather than a
  tarball) and read the live competition + requirements from the make.fun
  API instead of guessing the format.
- Format, from the requirements and rules: a program at the repo root
  (`main.py` or `main.ts`) writes one text to `/output/entry.txt`; the gate
  requires UTF-8 text of 1–179 characters, not only whitespace. A root
  LICENSE (OSI-approved) and a README from the requirements' template with
  the three make.fun badges are required for a GitHub entry.
- Blind rounds: no live rank or score is visible, so there was no
  leaderboard to study. The competition page showed 4,163 submissions with
  titles only (source withheld). I counted title keywords to see which
  angles the field had already crowded: "rent" (~299 titles), "balance"
  (~186), "kayak" (~133), "haunted" (~96), "sword" (~86), "karaoke" (~70),
  "fog machine", "air fryer". A winning line should not be the 300th rent
  joke or another haunted doll.
- Judge brief, in order: (1) reads as a text a bank account would send its
  owner at 2 A.M. after an impulse purchase, in the account's own voice;
  (2) biggest comedic punch, landing on first read; (3) specific — a
  particular purchase, amount, balance or merchant; (4) surprise that still
  feels true to a bank account; (5) hold the voice, one late-night text,
  under 180 characters. Explaining the joke is weaker; crudeness for its
  own sake does not count. Pairwise, both orders, margin-weighted, against
  the field plus 3 fixed house texts; ties break toward the smaller text.

## Candidates brainstormed (all fresh, none copied)

1. "2:04 AM: You bought a $189 inflatable hot tub. I'm your checking
   account, not a lifeguard, but rent is Friday and we're both going under."
2. "ALERT: $74.99 to DefinitelyRealCrystals.biz. Balance: $31.12. I flagged
   it as fraud, then saw it was you and flagged it as a cry for help."
3. "It's 2 a.m. You paid $212 for a left-handed screwdriver set. I don't
   have hands, and somehow I'm the one who feels screwed."
4. "$143 for a pet rock with a birth certificate. Balance $18.04. He has
   paperwork now. You don't have grocery money."
5. "2:07 AM: $58.40 on an 'emergency' cheese wheel. I'm just the account
   that has to tell your landlord it was artisanal."
6. "You bought a $329 telescope at 2 a.m. to 'find yourself.' Balance:
   $6.71. I found you. You're broke, but closer to the stars."
7. "ALERT: $119.99, 'Premium Silence' subscription renewed. Ironic. I'm
   screaming internally and I'm a checking account."
8. "It's me, your balance: $4.03. You spent $87 on a fountain pen to
   journal about discipline. Start with this page."
9. "$64.20 for 400 glow sticks. At 2 a.m. If we're going down, at least
   we'll be visible from space."
10. "You paid $150 for a 'mystery box.' I know what's inside: regret,
    arriving Thursday, non-refundable."
11. "2:13 AM ALERT: $99.99 — bidet attachment. New balance: $22.16.
    Finally, a purchase that cleans up after your decisions."
12. "ALERT: $210 to a man named Greg for 'vibes.' I tried to decline it.
    Greg already spent it on a boat."
13. "You bought $78 of aquarium gravel. You don't own fish. I'm your bank
    account and even I feel underwater."
14. "2 a.m. $46.99 for a weighted blanket. Balance $9.12. It's not anxiety,
    it's math, and now it's heavier."

## Scoring against the brief

- Candidates 1 and 5 lean on rent/landlord — the most crowded angle in the
  field (~299 rent titles), so they start every pairing as a familiar joke.
- Candidate 2 has the strongest bank-alert voice, but "flagged as fraud /
  cry for help" is a well-worn turn (fraud appears in ~50 titles) and the
  punch needs the full setup to land.
- Candidates 4, 6, 8 and 14 are specific and likeable but gentler: the
  laugh is a smile, and in a margin-weighted pairwise heat a smile loses
  to a snap.
- Candidates 3, 9, 12 and 13 have one good turn each but weaker bank-text
  framing (no alert/timestamp/balance) or a vaguer purchase.
- Candidate 11 wins on the brief's own order: it is unmistakably a bank
  text (timestamp, ALERT, amount, new balance — criteria 1 and 5), the
  punch is the last clause and lands on first read with no explanation
  (criterion 2), the purchase and both numbers are concrete (criterion 3),
  and the turn — the account approving of the one purchase that literally
  cleans up after the owner's decisions — is unexpected yet true to an
  account that has watched every bad decision (criterion 4). The bidet
  angle also appears nowhere in the crowded title keywords, so it should
  read as fresh against most of the field, and at 119 characters it is
  short enough to help in any exact tie.

## Chosen entry

Title: **Cleans Up After Your Decisions**

> 2:13 AM ALERT: $99.99 — bidet attachment. New balance: $22.16. Finally, a
> purchase that cleans up after your decisions.

`main.py` writes exactly that text to `/output/entry.txt` (falling back to
`./output/entry.txt` locally) and asserts the 1–179 character gate.
