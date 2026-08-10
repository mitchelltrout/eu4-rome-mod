---
name: eu4-modding
description: Use when creating or editing Europa Universalis IV (EU4) mod content — mechanics, estates, government reforms, missions, decisions, events, national ideas, idea groups, cultures, monuments/great projects, unit looks/sprite packs, localisation — or when you need to read the EU4 modding wiki or find how vanilla implements a feature.
---

# EU4 Modding

Build EU4 mod content by copying and balancing against vanilla, not by improvising.
The local base-game files are the ground truth; the wiki is secondary commentary.

## Locate the game first
Paths are discovered, never assumed. The helper resolves `$EU4_DIR` then known
Steam locations, and searches with `-a` (base files are Windows-1252, so plain
`grep -r` skips them):

```
scripts/eu4-grep.sh [-z] PATTERN      # -z also searches DLC zips (dlc/*/*.zip)
```

## Research BEFORE you plan, not before you implement
The loop below is not just for writing script — **run step 1 before you write a
plan, a spec section, or a design decision about a mechanic.** Assumptions baked
into a plan get discovered by an implementer three tasks later, and re-planning
costs far more than reading one wiki page. Real cases from this project:
- Designed a mission tree around "slots 6 and 7" — slots cap at 5. Whole section void.
- Wrote "no AI weighting exists for the Council of Trent, so it's impossible" —
  wrong question. The wiki says each nation picks its own position, and the *curia
  controller* picks the concessions, which apply to all Catholics permanently.
- Concluded Winged Hussars weren't moddable from one grep for the wrong key.

If you are about to write "we can/can't do X" about a game system and you have not
read its wiki page this session, you are guessing. Read it first.

## The loop — for every mechanic
1. **Discover.** Check `reference/mechanics-index.md` for the system and whether
   it's possible. Read the wiki page it names with `scripts/wiki-read.py "Page"`
   (do NOT WebFetch — the wiki is Cloudflare-blocked; see gotcha 9). Confirm the
   token exists locally: `eu4-grep.sh 'the_token'`.
2. **Find a vanilla exemplar.** Use `reference/file-map.md` to find the base file
   for this mechanic type; open it and copy the closest real example. For unit
   looks / assets, search the DLC zips: `eu4-grep.sh -z PATTERN`.
3. **Copy & balance.** Replicate the exemplar's structure. Pull numeric values
   from the vanilla equivalent so balance is anchored to the game, not invented.
4. **Verify syntax.** Confirm every key against base files (`eu4-grep.sh`).
   Respect `has_dlc` gating and the traps in `reference/gotchas.md`.
5. **Localise & test.** Add localisation keys (override via `localisation/replace/`),
   then run the mod's testing checklist.

## Tooling
| Tool | Use |
| --- | --- |
| `scripts/eu4-grep.sh [-z] PATTERN` | Search vanilla files (base dirs; `-z` adds DLC zips) |
| `scripts/wiki-read.py "Page title"` | Read a wiki page (cache → direct → Wayback); works around Cloudflare |

## Reference
- `reference/file-map.md` — mechanic → vanilla source → mod target.
- `reference/mechanics-index.md` — what's moddable, keyed to wiki page + local file.
- `reference/gotchas.md` — Win-1252, DLC zips, sprite packs, gov override, wiki access.

## Rules
- Never use a script key you haven't seen in a base file.
- Balance numbers come from vanilla equivalents, not intuition.
- DLC mechanics are in base `common/` behind `has_dlc`; DLC assets are in `dlc/<pack>/<pack>.zip`.
- Read the wiki with `wiki-read.py`, never WebFetch.
