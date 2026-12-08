# TavernLedger

**On-chain reputation and tips for the people who help.**

TavernLedger is a [Gno.land](https://gno.land) realm (smart contract in Gno,
a deterministic variant of Go) that gives open-source contributors and
community helpers a portable, peer-built reputation record — with real
tips attached.

- **Profiles** — contributors register a display name, up to 8 skills, and a short bio.
- **Endorsements** — peers endorse concrete work in 8 fixed categories
  (`code`, `review`, `docs`, `mentoring`, `design`, `community`, `ops`,
  `research`), each with a short note saying what the person actually did.
- **Tips** — an endorsement can carry a GNOT tip, and standalone tips are
  supported too. Tips accumulate as a claimable pending balance in the
  realm; the recipient withdraws with one `ClaimTips` call.
- **Leaderboard** — score = 10 per endorsement + 5 per distinct endorsing
  peer + a capped tip bonus (1 point per 0.1 GNOT, max 50). Breadth of
  peer recognition wins; money alone cannot buy rank.
- **Badges** — Newcomer → First Round → Known Helper → Trusted Regular →
  Pillar of the Tavern, derived from the ledger, never stored.

Everything renders as Markdown pages through gnoweb — home, leaderboard,
per-contributor profile, categories, and a usage guide — so the app is
fully usable in a browser with no separate frontend or backend.

## Why

Reputation for helpers is scattered across GitHub stars, Discord roles,
and thank-you messages that vanish. TavernLedger puts one honest ledger
on-chain: who helped, with what, vouched for by whom, and what they were
tipped. The anti-gaming rules are the point:

- no self-endorsement or self-tipping;
- at most **one endorsement per (endorser, recipient, category)** — to
  grow, help more people in more ways;
- both parties must be registered, and every endorsement needs a note;
- per-tip cap (10 GNOT) so a typo can't lock a large sum;
- every coin accounted for: `total tipped = total claimed + total pending`.

## How to use

Open the realm page on gnoweb and use the **Actions** tab, or call it
with `gnokey`. The realm's own `guide` page (`:/guide`) has copy-paste
commands for registering, endorsing with a tip, claiming, and querying
the leaderboard. Deployment steps live in [DEPLOY.md](DEPLOY.md).

Public API:

| Function | Type | Purpose |
|---|---|---|
| `RegisterProfile(name, skillsCSV, bio)` | call | create your profile |
| `UpdateProfile(name, skillsCSV, bio)` | call | edit name/skills/bio |
| `Endorse(to, category, note)` + optional `-send` tip | call | endorse a peer |
| `Tip(to, note)` + required `-send` | call | standalone tip |
| `ClaimTips()` | call | withdraw your pending tips |
| `Stats()`, `GetProfile(addr)`, `PendingOf(addr)`, `Leaderboard(limit)` | query | read-only, no gas |
| `Render(path)` | query | gnoweb pages: `""`, `leaderboard`, `profile/<addr>`, `categories`, `guide` |

## Architecture

One realm, no external package dependencies — only the Gno standard
library (`chain`, `chain/banker`, `chain/runtime`, `chain/runtime/unsafe`,
`strconv`, `strings`, `time`).

```
realm/
  gnomod.toml            module path (replace the namespace placeholder)
  tavernledger.gno       types, storage, profiles, endorsements, tips, scoring
  render.gno             gnoweb Markdown pages
  tavernledger_test.gno  unit tests (profiles, rules, accounting, ranking, render)
```

Security follows the official Effective Gno guidance:

- caller identity always from `cur.Previous().Address()`, never an argument;
- every mutator requires a direct user call (`IsUserCall`), which is what
  makes `unsafe.OriginSend()` trustworthy — attached `-send` coins are
  guaranteed to have landed at this realm, with no intermediary realm or
  ephemeral script able to consume the envelope first;
- non-payment functions reject attached coins so funds can't get stuck;
- claim updates state before transferring coins (checks-effects-interactions);
- all user text is sanitized at write time before it can reach Render.

## Tests

Verified with the official toolchain (`gno`/`gnokey` v1.8.1):

```
cd realm
gno fmt -w ./...
gno lint ./...
gno test . -v
```

5 tests, all passing: profile creation/sanitization, endorsement rules
(self/duplicate/category/note), tip accounting and claim (including the
`tipped = claimed + pending` invariant and real coin movement),
leaderboard ordering with the tip-bonus cap, and Render page contents.
The realm also boots and renders on a local `gnodev` chain.

## Screenshots

Live realm: https://onyx.testnets.gno.land/r/g166s6xn3h8ztuqslx4l69ayt5eqn4vfeuk3dv9a/tavernledger
(leaderboard: `https://onyx.testnets.gno.land/r/g166s6xn3h8ztuqslx4l69ayt5eqn4vfeuk3dv9a/tavernledger:leaderboard`, profile: `https://onyx.testnets.gno.land/r/g166s6xn3h8ztuqslx4l69ayt5eqn4vfeuk3dv9a/tavernledger:profile/<address>`)

![Home](screenshots/1-home.png)
![Leaderboard](screenshots/2-leaderboard.png)
![Profile](screenshots/3-profile.png)

_Screenshots rendered from the live seeded ledger state on 2026-12-08
(3 contributors, 5 endorsements, 0.4 GNOT tipped, 0.1 claimed)._

## Status

Built for the Gnome Tavern Hackathon (DoraHacks). **Deployed live on the
Gno.land Onyx testnet (`onyx-1`) on 2026-12-08** — deploy tx
`21l0LzEr57e+JBnR/TFQOrilg35JpJKxdfBuc8KokSY=` at height 1710044, package
status `live`, seeded with 3 profiles and 5 endorsements. Testnet only —
tips are test GNOT with no monetary value. Not audited; do not deploy to
mainnet without a security review.

## License

MIT — see [LICENSE](LICENSE).
