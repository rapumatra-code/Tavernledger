# TavernLedger demo script (≤ 3 minutes)

Goal: show a living ledger, not a code tour. Record the gnoweb pages
plus two terminal calls. Have two funded testnet keys ready
(`tavern` = you, `peer` = second profile) and the realm already seeded
with 2–3 profiles and a few endorsements before recording.

| Time | Screen | Say (approx.) |
|---|---|---|
| 0:00–0:20 | Realm home page on gnoweb | "This is TavernLedger, live on the Gno.land Onyx testnet. It's an on-chain reputation and tip ledger for open-source contributors and community helpers — the people whose work usually disappears into thank-you messages." |
| 0:20–0:45 | Scroll home: stats + top contributors + recent endorsements | "Contributors register a profile with skills. Peers endorse concrete work in eight categories — code, review, docs, mentoring and more — always with a note saying what the person actually did. Tips in GNOT ride along with endorsements." |
| 0:45–1:10 | Leaderboard page (`:/leaderboard`) | "The score rewards breadth: ten points per endorsement, five per distinct peer, and a tip bonus that's capped — so rank can't simply be bought. Badges from Newcomer to Pillar of the Tavern are derived from the ledger." |
| 1:10–1:45 | Terminal: endorse with tip attached | "Let me endorse a peer live, with a 0.1 GNOT tip attached to the call." Run the `Endorse` command from the realm's guide page. "One endorsement per peer per category, never yourself — reputation has to come from helping more people in more ways." |
| 1:45–2:10 | Refresh recipient profile page (`:/profile/<addr>`) | "The endorsement and the pending tip are on their profile immediately, with the category breakdown and what peers said." |
| 2:10–2:35 | Terminal: `ClaimTips` as recipient, then home stats | "Tips accumulate as a claimable balance. One call withdraws them, and the ledger always balances: total tipped equals claimed plus pending." |
| 2:35–3:00 | Source tab / repo README | "One realm, no external dependencies, five unit tests covering the rules and the accounting, security following the official Effective Gno payment pattern. The repo, deployment link and guide are in the submission. Thanks for watching." |

Recording checklist:

- [ ] Realm seeded: ≥3 profiles, ≥4 endorsements across categories, one claimed tip
- [ ] Browser zoom ~110%, terminal font large, notifications off
- [ ] Commands pre-typed in a scratch file for copy-paste (no live typing of addresses)
- [ ] Mention "testnet" once, early — tips are test GNOT
- [ ] End on the home page so the final frame shows the ledger stats
- [ ] Export ≤3:00, upload, paste link into the DoraHacks BUIDL
