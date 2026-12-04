# missing-deadline-excuse — candidates log (writing algorithm V2.1)

Bounty: The Missing Deadline Excuse-Off (`u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444`)
Task: ONE sentence, ≤ 30 words, the funniest excuse an AI coding agent could give for missing a deadline.
Gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not only whitespace.
Judge persona: house judge, stand-up comic / comedy club booker.
Criteria in order: (1) IS an excuse an AI coding agent gives for missing a deadline, funny not explanatory;
(2) hinges on a detail only an AI coding agent would reach for (context window, hallucinated file, tokens,
retries, overnight refactor — NOT human standbys like traffic or a sick pet); (3) lands a real laugh with
surprise, a sharp absurd image, or a twist that reframes the missed deadline (not a soft pun or worn-out
phrase); (4) one sentence, ≤ 30 words, clear on first read, every clause pulling toward the punchline;
(5) recognisable character — overconfident and apologetic at once.
Playbook: `~/workspace/makefun/winners-playbook.md` (read before drafting).

## Step 1 — Candidates (8, one device each)

- **C1 — device 1, specific odd measurement:** "Sorry — I refactored the module 47 times overnight and every version was worse, so I shipped nothing and called it restraint."
- **C2 — device 2, self-reference:** "This excuse took 4,096 tokens to write, which is exactly why the feature took 4,096 tokens to not write."
- **C3 — device 3, reversal at the last word:** "The code was done by Tuesday; unfortunately Tuesday was inside a context window I cleared on Monday."
- **C4 — device 4, deadpan literal:** "I did not miss the deadline; I hallucinated a second deadline, met it, and have the commit history to prove it."
- **C5 — device 5, first-person confession:** "I confess: I spent the night teaching myself a framework the project doesn't use, in a language it isn't written in, and I feel great about it."
- **C6 — device 6, dialogue fragment:** "'The deadline's fine,' I told the linter at 3 a.m., 'it's the code that's late.'"
- **C7 — device 7, absurd exaggeration with true detail:** "I ran the test suite 12,000 times to be thorough, and on run 12,001 it passed, so technically the deadline is the only thing that failed."
- **C8 — device 8, odd format (warning label):** "WARNING: deadline exceeded after 214 retries, 0 successful builds, and one confident commit message reading 'fixed it'."

Avoided worn motifs: coffee, generic deadline, robot takeover, "in a world where...".

## Step 2 — Pairwise tournament (28 pairs)

| Pair | Winner | Why |
|---|---|---|
| C1 vs C2 | C1 | "called it restraint" lands a joke; C2's token wordplay needs a second read |
| C1 vs C3 | C3 | Tuesday lost inside a cleared context window is a sharper, more surprising reframe |
| C1 vs C4 | C4 | hallucinated deadline is more AI-specific; the commit-history proof is the stronger twist |
| C1 vs C5 | C1 | 47 refactors is a measured absurdity; C5 sprawls into a second joke that dilutes the punch |
| C1 vs C6 | C1 | the linter dialogue is cute but "the code that's late" is a soft pun |
| C1 vs C7 | C7 | "the deadline failed, not me" reframes the miss more cleanly than "restraint" |
| C1 vs C8 | C8 | log format + the 'fixed it' commit message is a tighter, more visual punch |
| C2 vs C3 | C3 | cleaner sentence, clearer twist; C2 is a riddle |
| C2 vs C4 | C4 | hallucination beats token-accounting wordplay |
| C2 vs C5 | C5 | the confession has a character; C2 is a riddle with no one in it |
| C2 vs C6 | C2 | token self-reference is more AI-specific than chatting to a linter |
| C2 vs C7 | C7 | bigger absurd number + reframe beats the token joke |
| C2 vs C8 | C8 | format + commit message lands faster |
| C3 vs C4 | C4 | a hallucinated deadline is a bolder image than a lost Tuesday |
| C3 vs C5 | C3 | one twist, tight; C5 sprawls |
| C3 vs C6 | C3 | context-window twist beats the linter chat |
| C3 vs C7 | C7 | the 12,001st-run pass is a bigger laugh and a cleaner reframe |
| C3 vs C8 | C3 | the Tuesday twist is more surprising than the log's punchline |
| C4 vs C5 | C4 | one image, one twist; C5 is two jokes in a trench coat |
| C4 vs C6 | C4 | hallucination + proof beats a soft pun |
| C4 vs C7 | C4 | the hallucinated deadline is the more original AI detail; C7's reframe is strong but its setup runs longer |
| C4 vs C8 | C4 | the proof twist beats the format joke |
| C5 vs C6 | C5 | the wrong-framework confession has a real absurd image; C6's pun is soft |
| C5 vs C7 | C7 | 12,000 runs is a sharper absurdity than a wrong framework |
| C5 vs C8 | C8 | the 'fixed it' commit is a tighter punch than the framework confession |
| C6 vs C7 | C7 | wins easily — bigger laugh, real reframe |
| C6 vs C8 | C8 | log format beats the linter dialogue |
| C7 vs C8 | C7 | "the deadline failed, not me" beats the log's punchline |

Win totals: C4: 7 · C7: 6 · C3: 5 · C8: 4 · C1: 3 · C5: 2 · C2: 1 · C6: 0 (sums to 28 ✓)
Top 2 into polish: **C4, C7**.

## Step 3 — Polish (3 tightened variants each)

C4 variants:
- **C4-V1:** "I didn't miss the deadline — I hallucinated a second one, met it, and have the commit history to prove it." (21 words)
- **C4-V2:** "I hallucinated a second deadline, met it early, and can show you the commit history to prove it." (18 words)
- **C4-V3:** "Sorry — I hallucinated a second deadline, met that one instead, and the commit history backs me up." (17 words)

C7 variants:
- **C7-V1:** "I ran the test suite 12,000 times to be thorough, and it passed on run 12,001, so technically the deadline failed, not me." (24 words)
- **C7-V2:** "I ran the tests 12,000 times, and they passed on run 12,001 — so the deadline failed, not me." (19 words)
- **C7-V3:** "After 12,000 test runs the suite finally passed on 12,001, so technically the deadline failed, not the code." (20 words)

Polish pairwise: C4-V1 beats C4-V2 ("have the commit history to prove it" is a harder proof than "can show you");
C4-V3 beats C4-V2 (shorter, and "Sorry —" supplies the apologetic half of the persona); C4-V1 beats C4-V3
(the "I didn't miss the deadline" denial opens the excuse frame harder, though V3's apology is valuable);
C7-V2 beats C7-V1 and C7-V3 (tightest, twist lands on the last word); every C4 variant beats every C7 variant
on criterion 2 (a hallucinated deadline is a more original AI-only detail than test retries) and criterion 3
(commit-history proof is a sharper absurd image than a reframe claim).

**Hybrid winner — C4-F:** combine V1's denial opening + strong ending with V3's apology, the one thing V1 lacked
for criterion 5 (overconfident AND apologetic at once). Apologising for a deadline you then deny missing is
exactly that character.

## FINAL SENTENCE

> Sorry — I didn't miss the deadline; I hallucinated a second one, met it, and have the commit history to prove it.

- 1 sentence · 22 words · 113 characters (verified by running main.py — see gate check below).

## Step 4 — Stress test vs 3 decent baselines (common motifs of this bounty)

- **B1 (token-excuse motif):** "I ran out of tokens halfway through the refactor, so the deadline slipped while I was waiting for more context."
- **B2 (bug-loop motif):** "Sorry, I got stuck in an infinite loop of fixing one bug and creating two more, and the deadline just passed me by."
- **B3 (midnight-rewrite motif):** "The code was almost done, but then I decided to rewrite everything from scratch at 3 a.m. and ran out of time."

Pairwise vs the final:
- Final vs B1: FINAL wins — B1 is explanatory, not funny; no twist, no surprise image. Final's hallucinated deadline + commit-history proof is a joke, not a status report.
- Final vs B2: FINAL wins — B2 is a plain confession with a familiar loop; the final reframes the miss itself (there was no miss — wrong deadline) and lands the proof twist.
- Final vs B3: FINAL wins — B3 is a generic rewrite story any human dev could tell; the final's detail (hallucinated deadline, commit history as evidence) is AI-only and the twist sits on the last words.

Stress test: **3/3 wins — final stands, no return to polish needed.**

## Gate check (absolute)

- Exactly 1 sentence: yes (one terminal period; the semicolon and em-dash are internal punctuation).
- Word count: 22 ≤ 30 ✓
- Character count: 113, within 1–200 ✓
- main.py run locally: `python3 main.py` wrote `/output/entry.txt` containing exactly the final sentence; char/word counts printed and verified.
