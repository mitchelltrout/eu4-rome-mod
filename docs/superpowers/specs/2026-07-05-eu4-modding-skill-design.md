# Design: `eu4-modding` skill + curated reference

**Date:** 2026-07-05
**Status:** Approved (design phase)
**Author:** Mitchell + Claude

## Problem

During development of the Two Romes mod, mechanics were often implemented by
improvising rather than by consulting authoritative sources. Two concrete gaps:

1. **"What is possible" gap** — the Paradox modding wiki
   (<https://eu4.paradoxwikis.com/Modding>) was not used, so the space of
   moddable mechanics was under-explored.
2. **"How vanilla does it / how to balance" gap** — the local base-game files
   were not systematically searched for real implementations to copy and to
   anchor balance values against.

The goal is a reusable workflow so future EU4 modding consults both the wiki and
the vanilla files by default, efficiently.

## Key facts established during brainstorming

- **The base game is local and highly greppable.** `common/` 16M, `history/`
  23M, `events/` 8M, `missions/` 6M — ~7,900 `.txt` files. This is the
  "how did vanilla do it" corpus.
- **DLC mechanics ship in the base `common/` tree, gated by `has_dlc = "..."`**
  (154 files; Domination, Emperor, Res Publica, Mare Nostrum, Mandate of Heaven,
  Dharma, etc.). So "indexing the DLCs" for *mechanics* is already covered by
  grepping base `common/`.
- **DLC `dlc/` folder is 86 unpacked directories (no zips)** holding art / music /
  **unit sprite packs** (e.g. `dlc100_imperator_unit_pack` = the Roman troop
  models). Asset-side DLC content lives here, so the search scope must include
  `dlc/*/`.
- **Base files are Windows-1252**, so plain `grep` skips them as binary — must
  use `grep -a`.
- **EU4 is out of the update cycle** — staleness of any baked reference is a
  non-concern.
- The game install on this machine:
  `~/.steam/steam/steamapps/common/Europa Universalis IV`
  (skill must *discover* the path, not hardcode it).

## Non-goals

- **No dependency on context-mode or any live/external index.** Everything runs
  on `grep` over local files plus on-demand wiki fetches. The skill must be
  portable and work in any future session with no plugin prerequisites.
- **No Two-Romes-specific content in the skill.** The skill is game-general;
  mod-specific conventions stay in the mod repo.

## Deliverable

A **global skill** at `~/.claude/skills/eu4-modding/` with a bundled reference
and one helper script.

### Component 1 — `SKILL.md` (the discipline)

Encodes a fixed implementation loop so the wiki + vanilla files are consulted
every time:

1. **Discover** — identify the mechanic's name and whether it's possible, via
   the relevant wiki Modding subpage + `grep` of base files for the token.
2. **Find a vanilla exemplar** — `grep -rla` the keyword across
   `common/ history/ events/ missions/ dlc/*/` to locate a real implementation
   to copy.
3. **Copy & balance** — replicate the structure; pull numeric values from the
   vanilla equivalent so balance is anchored to the game, not invented.
4. **Verify syntax** — confirm every key against base files with `grep -a`
   (Windows-1252 safe); note `has_dlc` gating.
5. **Localise & test** — add localisation keys, then run the testing checklist.

SKILL.md also carries the discovery logic for the game path (probe known Steam
locations) and points at the reference files below.

### Component 2 — `reference/` (durable knowledge, built once)

- **`file-map.md`** — per mechanic type (estates, gov reforms, great projects,
  missions, decisions, events, ideas, cultures, unit packs, …): which base
  dir/file holds the vanilla example → where it goes in a mod. A
  "vanilla source → mod target" table.
- **`mechanics-index.md`** — a distilled "what's possible" index: the moddable
  systems, each keyed to its wiki page + local file location. Makes "what can
  modding do" answerable without re-reading the wiki cold.
- **`gotchas.md`** — syntax/tooling traps, seeded from existing project memory:
  `grep -a` for Win-1252; `has_dlc` gating (mechanics in base / assets in
  `dlc/`); `historical_friend` syntax; unit sprite packs via `country_triggers`;
  localisation `replace/`; governments-override requirement; checksum/enabling.

### Component 3 — `scripts/eu4-grep.sh` (quality-of-life)

Wraps `grep -ra` across the correct roots (base dirs + `dlc/*/`) with `-a`
baked in and game-path discovery, so "find vanilla examples of X" is one command.

## How it gets built (feeds the implementation plan)

1. Survey the base files and fetch the key wiki Modding subpages **once**.
2. Distill durable facts into the three `reference/` files. Harvest existing
   project memory for `gotchas.md` rather than rediscovering it.
3. Author `SKILL.md` using the `superpowers:writing-skills` skill so structure
   and frontmatter are correct.
4. Verify: the helper script finds known vanilla examples; the skill loads and
   its file-map paths resolve against the local install.

## Decisions locked

- **Location:** global (`~/.claude/skills/eu4-modding/`), not repo-local.
- **Helper script:** included.
- **Path handling:** discovered at runtime, not hardcoded.
- **Index/plugin dependency:** none.
