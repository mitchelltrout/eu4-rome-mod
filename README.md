# Two Romes — EU4 co-op flavor mod

A two-player co-op flavor mod for **Europa Universalis IV v1.37.5.0 (Inca)**.
Both players play flavoured Roman successor states that begin small, grow along
mirrored paths, build deep ties, and each restore "the Roman Empire" from
opposite ends of the map.

- **Mitchell** → **Maxima Caesariensis** (Londinium) — maritime Rome → **Britannia** → **Roman Empire**
- **Steve** → **Batavia** (Holland) — continental Rome → **Germania** → **Roman Empire**

See `docs/superpowers/specs/2026-06-30-two-romes-eu4-mod-design.md` for the full design.

## Status

`building` — **feature-complete, in testing.** Every system below is built and
static/diff-verified; the outstanding work is a full in-game + 2-client MP
playthrough (see `docs/superpowers/TESTING-CHECKLIST.md`). Track progress with
`pdash list`.

## Features

### Two nations, one road to Empire
- **Maxima Caesariensis** (MXC, Londinium) → **Britannia** (BTA) → **Roman Empire West** (RMW) — Mitchell, the maritime Rome.
- **Batavia** (BAT, Holland) → **Germania** (GEA) → **Roman Empire East** (RME) — Steve, the continental Rome.
- Formation decisions scale Duchy → Kingdom → Empire; both start with Roman culture, Catholic faith, a historical alliance + royal marriage, and warm mutual AI attitude.
- The surrounding map is deliberately fragmented into British duchy minors and freed Low-Countries minors (no border/geometry edits).

### National ideas & mission trees
- **National ideas** — Britannia (naval / colonial / trade), Germania (military / conquest).
- **Mission trees** — Britannia (Isles, Seas, Empire, Channel-trade) and Germania (Lowlands, Legions, Imperium, trade), plus a **shared Pax Romana** cooperation branch.
- Early missions grant **permanent claims on whole home regions** (British Isles; Low Countries → German → Gaul → Italy) so you always have a CB to reunite Rome.
- Signature rewards: Mitchell's flagship **Aquila Maris**; Steve's **Legionary Castra** (+1 fort level to every fort).

### Pax Romana — the cooperation system
- A per-country score (0–100) that **rises** with alliance / fighting side-by-side and **falls** with estrangement or war between the Romes — never creating a subject.
- Three reciprocal tiers: **Foederati → Concordia → Two Empires, One Legacy**.
- **Deterministic and MP-safe** (no RNG, mirror-by-symmetry — the two scores stay in lockstep without cross-writing).
- A custom **government-mechanic panel** (a Pax Romana power bar) shows the score and the active tier's bonuses.
- **Joint decisions** (Triumph, Colonial Charter, Grand Embassy, Divide the Spoils) and a **Pax Aeterna** golden-age finale when both empires stand at the height of the Pax.

### Government, titles & the Senate
- **Restored Empire government reforms** — one unique to each player (Restored Western / Eastern Empire) plus shared reforms: SPQR, the Imperial Cult, the Cursus Honorum, the Sacred Legions.
- **Roman ruler titles** — Rex → Augustus → Imperator (fixing the base game's "Chief").
- **The Senate estate** — a Roman estate (legitimacy/admin when content, unrest when slighted) with three privileges and an agenda.

### Culture
- A living **`roman_group`** of **19 cultures**: the Roman heartland, **6 provincial melting-pot cultures** (Britto-/Germano-/Gallo-/Hispano-/Afro-/Graeco-Roman), and **12 New-World cultures** — one per colonial region.
- **Romanisation** — a Rome's cored provinces convert over time to the matching regional blend (deterministic, MP-safe).
- Roman colonies are **named per region** (Nova Roma, Nova Caledonia, …) and their people **adopt that region's culture**. One shared group = cultural-union cohesion.

### Look & feel
- **Unit models** — both Romes field the **Roman legionaries** of the Imperator Unit Pack DLC (via `primary_culture = roman`); Steve's line uses the **eastern/Byzantine (Trebizond)** unit sprites while keeping western cities.
- **Religion** — a Catholic / Orthodox (Eastern Rite) choice.
- **Great Projects** — Roman monuments: Hadrian's Wall, Eboracum, Porta Nigra, Castra Vetera (tiered bonuses).
- **Events** — 18 in all: Roman flavour, the diverging *Character of Our Rome* choice, Pax milestones, and the Pax Aeterna finale.
- **Flavour** — custom flags for all 12 tags, Romanised province names across the theatre, and quiet **easter eggs** (Mitchell/Steven as ruler & ship names, provinces renamed Mitchton & Steveburg, the "Two Consuls" event).

## Repository layout

```
mod/two_romes/        the mod (descriptor.mod + common/ history/ decisions/ missions/ localisation/ gfx/)
mod/two_romes.mod     launcher descriptor (path="mod/two_romes")
scripts/package-mod.sh  builds the shareable multiplayer zip
docs/superpowers/     design spec, per-phase implementation plans, TESTING-CHECKLIST.md
mod/two_romes/REFERENCE.md  verified 1.37 modding syntax notes
```

Flag TGAs under `mod/two_romes/gfx/flags/` are git-ignored (binary art); they must
be present on disk to package (the packager checks for all 12).

## Develop / test loop

1. Symlink the mod into your EU4 user mod dir so the launcher sees it, e.g.:
   ```
   ln -s "$PWD/mod/two_romes" "$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod/two_romes"
   ```
2. Enable the "Two Romes" playset in the launcher and Play.
3. After each change, check `logs/error.log` for lines referencing our content
   (MXC/BAT/roman/two_romes/mission/prov). Pending in-game checks live in
   `docs/superpowers/TESTING-CHECKLIST.md`.

## Package for multiplayer

```
./scripts/package-mod.sh
```

Builds `dist/two_romes-v<version>.zip` (mod folder + launcher `.mod` + `INSTALL.txt`,
flags bundled) and prints its **sha256**. Both players install from this **same
zip** so EU4 computes an identical checksum — required to start the MP game.

## Install (both players)

1. Close EU4 fully.
2. Extract the zip into your EU4 user directory's `mod/` subfolder so you get
   `.../Europa Universalis IV/mod/two_romes.mod` and `.../mod/two_romes/`.
3. Launch → enable "Two Romes" → the launcher checksum must match your partner's.
4. Host a multiplayer game with the playset active. Not for Ironman/achievements.

Full player-facing steps ship inside the zip as `INSTALL.txt`.
