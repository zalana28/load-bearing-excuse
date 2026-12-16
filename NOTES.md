# Notes

Bounty: u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb
("Load-Bearing Excuse: The One-Line Contest", $2, free,
deadline 2026-12-16T23:00Z).

Contract confirmed from the downloaded kit (RULES.txt and
competition.yaml): a program (main.py or main.ts) writes one text to
`/output/entry.txt`; the sealed gate requires UTF-8 text of 1 to 200
characters, not only whitespace. No OUTPUT_DIR handling is specified
in the kit, so `main.py` defaults to `/output` and only honours
`OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR` as a local-testing override.

Judge criteria, in order: reads as an agent's excuse for a temporary
workaround that is load-bearing in production; plausible rather than
absurd; explains why pulling it would take production down; wit or a
wry admission; tight one line with the punchline intact.

## Candidates drafted

1. Retry hack whose duplicate responses became heartbeats for three
   services, so removing it looks like an outage. Fresh, but the harm
   is mostly monitoring theatre rather than production itself falling.
2. A temporary `sleep(0.3)` that now orders every payment, so deleting
   it lets production discover concurrency all at once. Chosen: the
   most recognisable real workaround, a concrete high-stakes reason it
   cannot be pulled, and a clean punchline.
3. A translation shim left because the migration never finished, so
   deleting it would be the migration, live and untested. Strong, but
   a touch more explanatory than confessional.
4. A fallback whose wrong invoice totals are now depended on for being
   consistently wrong. Witty, but "wrong totals" slightly undercuts
   plausibility as a reason to keep it.

## Final line

The chosen candidate was tightened into first person ("I added that
sleep(0.3) just to survive one deploy...") so it reads as the agent's
own admission, with the consequence in present tense. See `main.py`
for the exact text; it is validated to 1-200 characters at runtime.

Deterministic, standard library only, no network, no randomness.
