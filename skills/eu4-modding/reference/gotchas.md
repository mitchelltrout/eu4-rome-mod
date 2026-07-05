# EU4 modding gotchas

Hard-won traps. Each has a check you can run to confirm the fact locally
(`$GAME` = the EU4 install root; `eu4-grep.sh` finds it automatically).

## 1. Base files are Windows-1252 → use `grep -a`
Plain `grep -r` treats base `.txt` as binary and skips them. Always `grep -a`
(the `eu4-grep.sh` helper does this).
Check: `grep -rl 'add_estate_loyalty' "$GAME/common" | head` (empty) vs
`grep -ral 'add_estate_loyalty' "$GAME/common" | head` (finds files).

## 2. DLC mechanics are in base `common/`, gated by `has_dlc`
You do NOT extract DLC to get mechanics — they ship in base `common/` behind
`has_dlc = "..."`. Copy the gate when replicating a DLC mechanic.
Check: `grep -ral 'has_dlc' "$GAME/common" | wc -l` → 150+ files.

## 3. DLC *assets* live in nested zips: `dlc/<pack>/<pack>.zip`
Unit sprite packs etc. are inside `dlc/<pack>/<pack>.zip` (NOT `dlc/*.zip` — the
zips are one level deeper), at `gfx/sprite_packs/NNN_sprites.txt`. Search with
`zipgrep` / `eu4-grep.sh -z`.
Check: `unzip -Z1 "$GAME/dlc/dlc100_imperator_unit_pack/dlc100.zip" | grep sprites`.

## 4. Unit models come from sprite-pack `country_triggers`, not graphical_culture
A country gets a unit look when a sprite pack's `country_triggers` match it
(e.g. `primary_culture = roman` → Imperator pack); the *last* matching pack wins.
Setting `graphical_culture` alone does nothing to units.
Check: `zipgrep 'primary_culture = roman' "$GAME/dlc/dlc100_imperator_unit_pack/dlc100.zip"`.

## 5. `historical_friend` is singular, in history/countries
Use `historical_friend = TAG` (one per line) in `history/countries/`, not a
plural block form.
Check: `grep -ral 'historical_friend' "$GAME/history/countries" | head`.

## 6. Adding government reform tiers needs a full `governments/` override
To add reform tiers you must override the whole
`common/governments/00_governments.txt` (base-verbatim + your keys), not just
append reforms.
Check: `grep -a 'government_reform' "$GAME/common/governments/00_governments.txt" | head`.

## 7. Localisation overrides go in `localisation/replace/`
To change vanilla text, put the key in `<mod>/localisation/replace/`; a plain
`<mod>/localisation/` file with a duplicate key can lose the load-order race.
Check: `ls "$GAME/localisation" | grep -c english` (pattern `*_l_english.yml`).

## 8. Verify tokens against base files before trusting them
Before using any script key, confirm it exists in the base install:
`eu4-grep.sh 'the_token' | head`. If vanilla never uses it, it's likely wrong.

## 9. The wiki is Cloudflare-protected — read it via `wiki-read.py`, not WebFetch
`https://eu4.paradoxwikis.com/<Page>` (the pretty HTML) is behind a Cloudflare
"Client Challenge" that silently returns a JS challenge page to any automated
fetch — this is why the wiki looks "unusable." Two side doors work:
- MediaWiki `action=raw`: `…/index.php?title=<Page>&action=raw` returns clean
  wikitext, **but** Cloudflare rate-flags the IP after a burst (then challenges
  everything for a while).
- **Wayback Machine** (`web.archive.org`) is never Cloudflare-blocked — reliable
  fallback. EU4 is out of the update cycle, so snapshots are as good as live.

`scripts/wiki-read.py "Page title"` does cache → direct → Wayback automatically
and returns readable text. Use it instead of WebFetch/`ctx_fetch_and_index`.
Check: `python3 skills/eu4-modding/scripts/wiki-read.py "Government reform" | head`.
