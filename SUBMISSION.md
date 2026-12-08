# DoraHacks submission — TavernLedger (paste-ready)

Hackathon: Gnome Tavern Hackathon (https://dorahacks.io/hackathon/gnome-tavern/detail)
Deadline: **2026-12-18 01:00 UTC = 2026-12-18 08:00 WIB**

## Title

TavernLedger — on-chain reputation & tips for community helpers

## Short description (one-liner)

A Gno.land realm where open-source contributors build peer-vouched
reputation through categorized endorsements, with GNOT tips attached
into a claimable on-chain ledger.

## Description

Reputation for helpers is scattered across GitHub stars, Discord roles,
and thank-you messages that vanish. TavernLedger puts one honest ledger
on-chain.

Contributors register a profile (name, skills, bio). Peers endorse
concrete work in eight fixed categories — code, review, docs, mentoring,
design, community, ops, research — always with a short note saying what
the person actually did. An endorsement can carry a GNOT tip, and
standalone tips are supported too; tips accumulate as a claimable
pending balance the recipient withdraws with one call.

The anti-gaming rules are the product: no self-endorsement, at most one
endorsement per (endorser, recipient, category) so reputation comes from
breadth, both parties registered, per-tip cap, and a leaderboard score
that caps what money can add (10 per endorsement + 5 per distinct peer +
tip bonus capped at 50) so rank cannot simply be bought. Badges
(Newcomer → Pillar of the Tavern) are derived from the ledger.

Everything renders through gnoweb — home with live stats and recent
activity, leaderboard, per-contributor profiles, categories, and a
copy-paste usage guide — no separate frontend or backend. One realm, no
external package dependencies, five unit tests covering profile rules,
endorsement rules, tip accounting (tipped = claimed + pending, with real
coin movement), leaderboard ordering, and Render output. Security
follows the official Effective Gno payment pattern: caller identity
from the call frame only, direct-user-call guard paired with OriginSend
checks, state updated before coin transfer, user text sanitized before
rendering.

Deployed live on the Gno.land Onyx testnet (onyx-1); tips are test GNOT.

## Tags

gno.land, realm, reputation, social, tips, community, open-source, gnoweb

## Links to fill in before submitting

- Live deployment (gnoweb): https://onyx.testnets.gno.land/r/g166s6xn3h8ztuqslx4l69ayt5eqn4vfeuk3dv9a/tavernledger
- Public repo: https://github.com/rapumatra-code/tavernledger
- Demo video: <video URL after upload, ≤3 min per DEMO_SCRIPT.md>

## Rama's remaining steps (in order)

Done 2026-12-08: faucet claimed (300 GNOT), realm deployed live on Onyx
(tx `21l0LzEr57e+JBnR/TFQOrilg35JpJKxdfBuc8KokSY=`, height 1710044,
status `live`), seeded with 3 profiles / 5 endorsements / one claim,
screenshots in `screenshots/`, demo video rendered as `demo-video.mp4`
(English AI narration over the real seeded ledger — disclose AI narration
on upload).

Remaining for Rama:
1. **GitHub push:** create a public repo (e.g. `tavernledger`) and push
   this directory (keybase/ is gitignored — never commit it).
2. **Demo video:** upload `demo-video.mp4` to YouTube (unlisted) with
   AI-narration disclosure, copy link.
3. **Submit BUIDL** on DoraHacks with the text above + 3 links,
   before **2026-12-18 08:00 WIB**. KYC only if you win a prize.

Prize target: upfront Builder Award ($500 in GNOT; 14 awarded, plus
1st $2,000 / 2nd $1,000). Retention prizes need mainnet + real users —
out of scope.
