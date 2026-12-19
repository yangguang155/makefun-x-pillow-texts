# Session note — Your Pillow Texts You at Midnight

- Contest: "Your Pillow Texts You at Midnight"
- Slug: `u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364`
- Repo: `yangguang155/makefun-x-pillow-texts`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–140 characters; the line ends with a period.

## Process
Judge criteria, in order: (1) on-subject — a funny text a pillow might send
you at midnight, ending with a period; (2) funny decides first — a real
laugh, sharp joke or wry twist; (3) the pillow stays in character, voice
of the thing you sleep on; (4) twist arrives quickly, last beat lands
cleanly, closing period snaps; (5) fresh idea, away from well-worn sleep
jokes. Quality gate v2/v2.1: eight premises with concrete times/numbers,
escalating beats and a final-beat reversal; no "X is just Y", no pun
ending, no generic anthropomorphic complaining, no AI lyricism. A pillow
one-liner had been submitted earlier the same day (alarm-set-to-p.m.
alibi angle), so this set used wholly different mechanisms: cool-side
flipping, drool signature, phone charging underneath, snoring dream
apology, cat stole the spot, memory-foam dent, sleep-talked ex's name,
scratching tag.

Eight drafts were blind-judged pairwise against 3 decoys by a judge not
involved in writing: the memory-foam dent draft won 10/10, 3-0 against
the decoys. A mutation round rewrote the winner five ways (detail,
dialogue, compress, ending, narrator) and blind-judged original +
variants against the decoys: the dialogue variant won 8/8, 3-0 against
the decoys, and became the final entry.

Winning text (verbatim, 137 characters):

> 'Who else slept here?' you asked at midnight. I'm memory foam, darling: Saturday's second dent is your brother, and his cologne still is.

## Why it won
The sleeper's own midnight question sets the scene, then the pillow
answers like a jealous partner with perfect recall: memory foam makes
Saturday's second dent forensic evidence, and the brother is still
present by cologne. The final clause carries the sting, the mechanism is
wholly fresh (no alarm, no lateness excuse), and only this pillow could
send it.

## Build / verification
Built locally in `~/workspace/makefun/entries/x-pillow-texts/` with four
files: `main.py` (stdlib only, ENTRY constant verbatim, docstring
explaining why the line works, asserts single line, 1–140 characters and
a closing period, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to
`/output`, UTF-8, no trailing newline, prints the entry), `README.md`
(make.fun badges for this slug and repo, final text, judge criteria,
quality-gate record, run instructions), `LICENSE` (MIT), and this
`SESSION.md`.
