# Installing the Porta Nigra 3D submod

This is a **standalone submod** for "Two Romes (A Co-op Scenario)". It gives Steve's
Porta Nigra great project (province 80, Trier) a custom 3D model on the map. It does
not modify the base mod in any way — the base mod's files under `mod/two_romes/` are
untouched, byte for byte.

## Deploy it

From the project checkout, run:

```
mod/two_romes_porta_nigra_submod/scripts/deploy-submod.sh
```

This creates a symlink and a launcher pointer file in
`~/.local/share/Paradox Interactive/Europa Universalis IV/mod/` for
`two_romes_porta_nigra_submod`. It never touches the existing `two_romes` symlink,
`two_romes.mod`, or any `ugc_*.mod` entries already there — it only adds its own two
files. Safe to re-run any time (e.g. after pulling updates).

## Enable it in the launcher

In the EU4 Paradox Launcher, tick **both**:

- `Two Romes (A Co-op Scenario)` (the base mod — must be enabled, this submod depends
  on it and won't do anything without it)
- `Two Romes - Porta Nigra 3D` (this submod — loads *after* the base mod, so it
  overrides just the one file it needs to)

Order doesn't matter in the launcher UI; the submod declares
`dependencies={ "Two Romes (A Co-op Scenario)" }` so EU4 always loads it after the base
mod regardless of list position.

## Disable it

Untick just `Two Romes - Porta Nigra 3D` and leave `Two Romes (A Co-op Scenario)`
ticked. This returns you to the **exact base-mod experience** — Porta Nigra still
works as a great project with all its tiers and bonuses, it just won't render a 3D
model on the map (which is exactly how the base mod behaves today).

## In-game tuning (for Mitchell)

The submod ships a tuned *guess* for the model's placement, not a confirmed one — only
visible in-game. If the gate looks off, edit
`mod/two_romes_porta_nigra_submod/map/ambient_object.txt` (search for
`two_romes_porta_nigra_entity`, near the bottom of the file) and adjust:

- **`position={ 2908.0 0.0 1508.0 }`** — X/Z come from vanilla `map/positions.txt`
  province 80's city coordinates; the middle value (currently `0.0`) is height above
  terrain — raise it if the model appears to sink into the ground.
- **`scale=0.20`** — how big the model renders relative to its modeled size. Compare
  against nearby vanilla monuments (e.g. Notre Dame at `scale=0.58`, Stonehenge at
  `scale=0.18`) if it looks too big or small.
- **`rotation={ 0.0 0.0 0.0 }`** — the model's gate currently faces the mesh's local
  +Y axis. Try `90`, `180`, or `-90` (second value, the Y-axis/yaw term) to turn the
  gate to face the camera/coastline correctly.

After editing, just reload the save or restart EU4 — no redeploy needed, since
`ambient_object.txt` lives inside the symlinked submod folder.

## Validate the submod (no game launch required)

```
mod/two_romes_porta_nigra_submod/scripts/validate-submod.sh
```

Checks that the whole binding chain (great project → ambient object → entity → mesh
asset → mesh + textures on disk) is internally consistent, that the DDS textures have
the right compression, and that the base mod is untouched. Exits non-zero if anything
is broken.
