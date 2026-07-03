# Two Romes — EU4 co-op flavor mod

A two-player co-op flavor mod for **Europa Universalis IV v1.37.5.0 (Inca)**.
Both players play flavoured Roman successor states that begin small, grow along
mirrored paths, build deep ties, and each restore "the Roman Empire" from
opposite ends of the map.

- **Mitchell** → **Maxima Caesariensis** (Londinium) — maritime Rome → **Britannia** → **Roman Empire**
- **Steve** → **Batavia** (Holland) — continental Rome → **Germania** → **Roman Empire**

See `docs/superpowers/specs/2026-06-30-two-romes-eu4-mod-design.md` for the full design.

## Status

`building` — foundations, national ideas, formation decisions, mission trees, and
theater province romanization are in. Pax Romana cooperation system, events, and
the custom government reforms are pending. Track progress with `pdash list`.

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
   (MAX/BAT/roman/two_romes/mission/prov). Pending in-game checks live in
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
