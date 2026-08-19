# Changelog

## Save-repair fix — 2026-08-03

No mod files changed; this is a fix to `scripts/repair-max-save.py` only.

### Fixed

- **Converted saves crashed the game when the ideas tab was opened.** A save
  stores a country's national ideas by set name, under `active_idea_groups`.
  The v0.1.1 rename covered the country tag but not the idea set that was
  renamed with it, so a converted save still read `MAX_ideas=5` while the mod
  now defines only `MXC_ideas`. The campaign loaded and played, and then the
  game crashed — with nothing in `error.log` — the moment the ideas tab asked
  for an idea set that no longer existed. Only the Britannic Rome was affected —
  the Germanic Rome's `BAT_ideas` was never renamed — but the crash hits anyone
  who opens that nation's ideas tab, whether they are playing it or merely
  inspecting it as a neighbour.

  Reported on Discord by LaCarotteMasquée.

### If you already converted a save

Re-run the script on it. It is safe to run on an already-converted save, and on
an original v0.1.0 one:

```
python3 scripts/repair-max-save.py "path/to/Save.eu4"
```

Progress is preserved — a nation five ideas into `MAX_ideas` comes out five
ideas into `MXC_ideas`. Saves converted before this fix, including any supplied
by email, need this second pass.

## v0.1.1 — 2026-08-03

### Fixed

- **Save games could not be reloaded.** Maxima Caesariensis shipped under the
  country tag `MAX`, which is a reserved token in EU4's save parser. Any save
  written while that nation was still alive contained `MAX={ ... }` blocks the
  game could not read back: the campaign played normally, then failed on load.
  In single-player this presented as a crash; in multiplayer, as a lobby stuck
  on terra incognita with no selectable nation. The tag is now `MXC`.

  Reported on the Workshop by Agnes Tachyon and Classicgamer23, who supplied the
  save and error log that located it.

### Save compatibility

This release renames a country tag, so saves from v0.1.0 need converting before
they will load. `scripts/repair-max-save.py` rewrites the old tag in place:

```
python3 scripts/repair-max-save.py "path/to/Save.eu4"
```

It writes `<name>_repaired.eu4` beside the original and leaves the original
untouched. Players without the toolchain can email a save to
`contact+eu4mod@mitchelltrout.com` for conversion.

Both players must update before starting a multiplayer session — mismatched
versions produce different checksums.

### Notes

- Only the internal tag changed. The nation's name, flag, colours, ideas,
  missions, and starting position are unaffected, and forming Britannia and the
  Roman Empire West works exactly as before.
- Not yet exercised in-game: the fix is verified statically against the two
  failing saves supplied by reporters, at the exact byte where the parser
  stopped.

## v0.1.0

Initial Workshop release.
