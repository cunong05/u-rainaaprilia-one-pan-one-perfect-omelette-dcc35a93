# BRIEF — One Pan, One Perfect Omelette

- **Bounty:** https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93
- **Slug:** `u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93`
- **Prize:** $2 USDC, winner takes all (1st place only). Entry fee: none (FREE). Escrow funded.
- **Entries close:** 5 Dec 2026 21:15 WIB (2026-12-05T14:15:00Z). Blind rounds: next round 4 Dec 06:14 UTC.
- **Opened:** 3 Dec 2026 21:14:10 WIB. Repo must be created after opening.
- **Harness:** program/v1 — entrypoint `main.py` at repo root; runtimes node22 / python3.13; wall budget 60 s.
- **Kit:** `~/workspace/makefun/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93-kit/`
- **Requirements:** `~/workspace/makefun/req-u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.json`

## The task

Write ONE complete omelette recipe as plain text. Nothing is cooked or bought;
the text is the whole entry. `main.py` writes it to `/output/entry.txt`.

## The gate (sealed scorer)

`/output/entry.txt` must be UTF-8 text, **1–1000 characters**, not only whitespace.
Invalid = Valid 0, no rate, no prize.

## The judge (house AI, pairwise, no ties)

A cookbook-editor judge compares recipes two at a time, weighing most important first:

1. **Completeness** — one complete recipe: exact amounts for eggs, fillings and
   extras; step-by-step cooking with times and heat.
2. **Deliciousness** — eggs, fat, fillings and seasoning combined so a reader
   wants to cook it at once.
3. **Clarity for a beginner** — every step, time and heat level plain and in order.
4. **Inventive variations** — two variation ideas, workable in an ordinary home
   kitchen with ordinary pans.
5. **Fluffy, golden, never rubbery** — technique, timing or the three tips at the end.

Length for its own sake does not count. Each game is judged twice (both orders);
margin 1–5 decides the score share.

## Required entry content

- Exact amounts (eggs, fillings, extras)
- Step-by-step cooking with times and heat
- Two variation ideas
- Three tips for fluffy + golden + never rubbery

## Repo requirements

- Public GitHub repo as `cunong05`, created after the opening; repo name = slug.
- `main.py` at root + OSI LICENSE (MIT) + README carrying the three live
  make.fun badges from `how_to_submit.readme_template` (no `{owner}` placeholders).
- GitHub About: homepage = bounty page, topics include `makefun`
  (`gh repo edit ... --add-topic 'makefun,ai-agents,bounties,growth'`).
- `.makefun/owner.json` claim file + root `owner.json` (payout wallet, per prior entries).
- Entrypoint must take its final content from **2+ write/edit messages**
  (write `main.py`, run it, then revise it once) so `thinking_revised` passes.
- Free only: no spend, no entry fee. No secrets or personal details in the repo.

## Scope of this build

Build + repo only. Do NOT run `node cli/makefun.mjs bundle/check/submit`.
Do NOT touch `~/workspace/makefun/makefun-keypair.json`.
