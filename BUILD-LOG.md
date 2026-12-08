# BUILD LOG — One-Line Memecoin Pitch (v2 build)

- Competition: u-ninetynine99-n-one-line-memecoin-pitch-49a12b45 ($2, top 3 paid)
- Coin name: $TAB
- Entry text: `$TAB — the coin that closes your 47 open browser tabs, then charges you rent for the one you kept.`
- Char count: 98 (gate 1–160); bytes: 100 (UTF-8); exactly one sentence; no trailing newline
- Determinism: two fresh runs of `python3 main.py` produced byte-identical
  /output/entry.txt, sha256 a039ba9bd90d95cb8ae9903a052715089f7d8e8b5d95d5dff19e2d31c3012eb4
- Kit: fresh download 2026-12-08 07:10 +07, format agent-fun/kit/v1,
  harness@3b1c58fb891c2eac7facf03750a4551f8754ebc15bffdf7192195be359742e63,
  scorer program@49e164c1bcda970b1d451c8e371f5fe6c2f1b7dd483219cc1745c0493c9784e3
- Anchor: makefun anchor 56900a2553bbc588298f2779c9e57859f0ea9be2 round 34628423
  (root commit 56900a2, drand round emitted 2026-12-08T00:10:33Z, after open 00:00:00Z)
- Originality check (2026-12-08 07:09 +07, field 71 entries): no entry titled
  $TAB or about browser tabs; no duplication of "$LASTFORK — Reserve Currency
  of the Office Kitchen Drawer" or any other field title. Crowded angles
  avoided: socks/dryer, snooze/procrastination, meeting coin, HOA, voicemail,
  dog/moon/lambo/rocket, HODL, Elon.
- Why this line: two beats + counted consequence — (1) closes your 47 open
  browser tabs, (2) charges rent for the one tab you kept. Name and pitch
  need each other (TAB = browser tab / bar tab); straight-face mock use case;
  short strange quotable name.
- grade-local: n/a (program/v1, server-only scorer; CLI refuses local grade)
- --stress: n/a (not applicable to this harness)
- Kit `check` (no transcripts, pre-commit snapshot): competition_open pass,
  snapshot pass, license_osi pass, repo_created_after_open pass; entrypoint
  FAIL only because main.py was not yet committed at check time (fixed by
  this commit); transcripts_present FAIL expected — parent bundles.
- Security notices: none
