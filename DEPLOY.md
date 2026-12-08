# Deploying TavernLedger to the Gno.land testnet

Target network: **Onyx testnet** — chain id `onyx-1`, RPC
`https://rpc.onyx.testnets.gno.land:443` (alias
`https://rpc.latest.testnets.gno.land:443` always points at the current
testnet). Gnoweb: `https://onyx.testnets.gno.land`.
Faucet: https://faucet.gno.land (hCaptcha-protected).

Everything here is free: testnet GNOT comes from the faucet, no real
funds, no mainnet. Estimated time: 15–30 minutes, most of it waiting
for the faucet and package activation.

Official references used for these steps:

- Getting started (toolchain, namespaces, addpkg, faucet):
  https://docs.gno.land/builders/getting-started/
- Interacting with gnokey (addpkg/call flags, queries):
  https://docs.gno.land/users/interact-with-gnokey/
- Networks (chain ids and RPC endpoints):
  https://docs.gno.land/resources/gnoland-networks/
- Working with realms (caller identity, crossing functions):
  https://docs.gno.land/resources/realms/
- Effective Gno (payment safety: `IsUserCall` + `OriginSend`):
  https://docs.gno.land/resources/effective-gno/
- Testing (`gno test`, `testing.SetRealm`):
  https://docs.gno.land/resources/gno-testing/
- Exploring with gnoweb (Render pages):
  https://docs.gno.land/users/explore-with-gnoweb/

## 1. Install the toolchain

```bash
curl -fsSL https://raw.githubusercontent.com/gnolang/gno/master/misc/install.sh | sh
export PATH="$PATH:$HOME/.gno/bin"
gno version && gnokey version
```

Verified against **v1.8.1**. Note: the prebuilt `gno` binary expects the
Gno source tree (stdlibs) at `GNOROOT`; if `gno test` complains about
missing stdlib packages, clone the matching release and point at it:

```bash
git clone --depth 1 --branch v1.8.1 https://github.com/gnolang/gno.git ~/gno-src
export GNOROOT=~/gno-src
```

## 2. Create a testnet key

```bash
gnokey add tavern
gnokey list
```

Set an encryption password when prompted and **write the mnemonic down
offline**. This is a testnet-only key — never reuse it for real funds,
and never paste the mnemonic or password into chat or the repo.
`gnokey list` shows your `g1...` address; that address is your namespace.

## 3. Point the module at your namespace

The realm ships with a placeholder namespace. Replace it with your
`g1...` address (address namespaces need no registration; only you can
deploy under yours):

```bash
cd realm
sed -i 's/yournamespace/<your-g1-addr>/g' gnomod.toml tavernledger_test.gno
cat gnomod.toml
# module = "gno.land/r/<your-g1-addr>/tavernledger"
```

## 4. Format, lint, test

```bash
gno fmt -w ./...
gno lint ./...
gno test . -v
```

Expect 5 passing tests. Do not deploy if anything fails — fix first.

Optional local smoke test (auto-funded keys, hot reload, gnoweb at
http://localhost:8888):

```bash
gnodev .
```

## 5. Get testnet GNOT from the faucet — ⚠️ human step

Go to **https://faucet.gno.land**, paste your `g1...` address, select
the Onyx testnet, solve the **hCaptcha**, and submit. This step needs a
person in a browser; it cannot be automated. Amounts offered are
100/200/300 GNOT — any of them is far more than enough (deploy storage
deposit for this realm is roughly 2–3 GNOT at 100ugnot/byte, plus gas).

Confirm the balance landed:

```bash
gnokey query bank/balances/<your-g1-addr> \
  -remote https://rpc.onyx.testnets.gno.land:443
```

## 6. Deploy with addpkg

Simulate first to size the gas (the fee is a flat amount, so don't
overpay: minimum fee is 1ugnot per 1000 gas wanted):

```bash
gnokey maketx addpkg \
  -pkgpath "gno.land/r/<your-g1-addr>/tavernledger" \
  -pkgdir . \
  -gas-fee 30000ugnot -gas-wanted 30000000 \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 \
  -simulate only \
  tavern
```

Then broadcast, with `-gas-wanted` at ~1.5× the simulated usage and
`-gas-fee` = wanted/1000 ugnot (example values below are generous caps;
adjust from your simulation):

```bash
gnokey maketx addpkg \
  -pkgpath "gno.land/r/<your-g1-addr>/tavernledger" \
  -pkgdir . \
  -gas-fee 30000ugnot -gas-wanted 30000000 \
  -max-deposit 5000000ugnot \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 \
  tavern
```

Success prints `OK!`, a `TX HASH`, and `PKGPATH`. If it fails with a CLA
message, sign once at the testnet `r/sys/cla` realm and retry (the CLA
is currently off on all networks per the docs). A package path can only
be deployed once — if you need a fix after deploying, deploy under a
new name (e.g. `tavernledger2`) and update the module path the same way.

## 7. Verify it is live

The testnet enables a new package a few seconds after `addpkg`:

```bash
gnokey query vm/qpkgmeta_json \
  -data "gno.land/r/<your-g1-addr>/tavernledger" \
  -remote https://rpc.onyx.testnets.gno.land:443
# expect "status":"live"
```

Then open the realm in gnoweb:

```
https://onyx.testnets.gno.land/r/<your-g1-addr>/tavernledger
https://onyx.testnets.gno.land/r/<your-g1-addr>/tavernledger:/leaderboard
https://onyx.testnets.gno.land/r/<your-g1-addr>/tavernledger:/guide
```

## 8. Seed demo data (so judges see a living ledger)

Register yourself, then — ideally with a second testnet key funded from
the faucet, so endorsements come from a different address — register a
second profile, endorse, tip, and claim. Copy-paste commands are on the
realm's `:/guide` page; the short version:

```bash
# register (repeat with the second key/address)
gnokey maketx call -pkgpath "gno.land/r/<your-g1-addr>/tavernledger" \
  -func "RegisterProfile" -args "Your Name" -args "go, review, docs" \
  -args "Short bio" \
  -gas-fee 2000ugnot -gas-wanted 2000000 \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 tavern

# endorse the other profile with a 0.1 GNOT tip attached
gnokey maketx call -pkgpath "gno.land/r/<your-g1-addr>/tavernledger" \
  -func "Endorse" -args "<other-g1-addr>" -args "review" \
  -args "Caught the race condition in my PR before it shipped" \
  -send 100000ugnot \
  -gas-fee 2000ugnot -gas-wanted 2000000 \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 tavern

# recipient claims accumulated tips
gnokey maketx call -pkgpath "gno.land/r/<your-g1-addr>/tavernledger" \
  -func "ClaimTips" \
  -gas-fee 2000ugnot -gas-wanted 2000000 \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <other-key>
```

Take screenshots of the home, leaderboard, and a profile page into
`screenshots/` and link them from README.md.

## 9. DoraHacks BUIDL submission fields

Paste-ready text is in [SUBMISSION.md](SUBMISSION.md). You will need:

- **Title / description / tags** — from SUBMISSION.md.
- **Live deployment link** — the gnoweb realm URL from step 7.
- **Public repo link** — push this repo to GitHub first (public).
- **Demo video link** — record per [DEMO_SCRIPT.md](DEMO_SCRIPT.md)
  (≤3 min), upload (e.g. YouTube unlisted/public), paste the link.
- Deadline: **2026-12-18 01:00 UTC = 2026-12-18 08:00 WIB**. Submit
  well before; KYC is only required if you win.
