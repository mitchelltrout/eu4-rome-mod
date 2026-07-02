# Two Romes — EU4 Co-op Flavor Mod (Design)

**Date:** 2026-06-30
**Status:** Design approved, pending spec review
**Target game:** Europa Universalis IV **v1.37.5.0 (Inca)**
**Base game path:** `~/.steam/debian-installation/steamapps/common/Europa Universalis IV/`

## 1. Purpose

A two-player co-op flavor mod for Mitchell and his friend Steve. Both play
flavoured offshoots of the Roman Empire that begin small, grow along mirrored
paths, build deep ties with each other while remaining permanent equals, and
each ultimately restore "the Roman Empire" from opposite ends of the map.

Success criteria:

- Both nations are playable from the 1444 start, each as a small Roman foothold.
- Each has a bespoke identity: national ideas, mission tree, government, flag.
- A working "Pax Romana" cooperation system that rewards the two players for
  helping each other and never makes either subordinate to the other.
- A deliberately fragmented surrounding map (no border/geometry changes).
- Romanized province names across the campaign theater.
- Runs in multiplayer with matching checksums via a shared zip.

Non-goals are listed in §12.

## 2. The two nations

| | **Player: Mitchell** | **Player: Steve** |
|---|---|---|
| Start name/tag | **Maxima Caesariensis** | **Batavia** |
| Start location | Londinium + a few Home Counties | Holland + a couple of neighbors |
| Kingdom-tier form | **Britannia** | **Germania** |
| Empire-tier form | **Roman Empire** | **Roman Empire** |
| Theme | Maritime Rome — seas, trade, New World | Continental Rome — legions, conquest |

**Progression arc (three tiers).** Each nation advances through formation
decisions that change its tag/name and government rank:

1. **Regional Roman state** (Duchy rank) — start.
2. **Kingdom** (Kingdom rank) — *form Britannia* / *form Germania*, gated on
   development and owning the core of their home region.
3. **Roman Empire** (Empire rank) — *Restore the Roman Empire*, gated on size,
   development, and (flavor) a healthy Pax Romana with the other Rome.

Both end as "Roman Empire" — two rival heirs to the same legacy. They may be
visually disambiguated by flag/color and an optional subtitle if MP diplomacy
menus get confusing.

## 3. Premise

Grounded alt-history: as the Western Empire fragmented, two legitimate Roman
successor states took root — one in Britannia, one in the Rhine delta — and
endured to 1444. Serious tone. The surrounding regions collapsed into petty
duchies. Both Romes are small but proud, and remain steadfast allies.

## 4. Map setup

**No province border or geometry changes.** Only ownership, tags, names, and
starting diplomacy change.

### 4.1 British Isles fragmentation
England is broken into constituent duchy-tags at the 1444 start. Several need
**brand-new tags** (EU4 has no default Wales/York/Northumbria/etc.):

- New/used tags (final list verified against `common/country_tags/` during impl):
  Wales, York, Northumbria, East Anglia, Mercia, Kent, Cornwall, Lancaster,
  (plus existing Ireland minors and Scotland, left fragmented).
- Mitchell starts as **Maxima Caesariensis** owning Londinium + a small cluster
  of Home Counties provinces, surrounded by these duchies.

### 4.2 Low Countries liberation
Holland and its neighbors are freed from Burgundy as independent minors at start
(mostly existing tags — Holland, Flanders, Brabant, Gelre, Frisia, Utrecht,
Liège, Luxembourg; verified during impl):

- Steve starts as **Batavia** owning Holland + a couple of neighboring provinces.

### 4.3 Province name romanization (theater scope)
Romanize province **names** (global map labels) across the campaign theater:

- **All of Europe** — classical Roman names largely exist (Londinium, Eboracum,
  Lutetia, Colonia Agrippina, Lugdunum, Batavia, …).
- **New World colonization coasts** — Latinized/invented names (e.g. *Nova Roma*).
- Out of scope: interior Asia/Africa and other regions outside the theater.
- Implemented as localisation overrides in `localisation/replace/`.

## 5. Government & identity

- **Restored Empire** government: custom imperial Roman government-reform tree
  (imperial titles/flavor). Built on a monarchy base.
- **Religion: Catholic** for both — Roman identity is *cultural*, not a pagan
  revival. No changes to the religion map.
- **Culture: a custom "Roman" (Latin) culture** shared by both nations, placed in
  an appropriate culture group. Ideas/decisions ease assimilation as they expand
  so conquered land isn't permanently wrong-culture.
- **Unit models:** assign the **best-looking available unit-model graphical
  culture** (high-detail western-style unit pack) via `graphical_culture` in each
  country file; final pick verified visually in-game.

## 6. National ideas ("traditions")

One bespoke 7-idea set (2 traditions + 7 ideas + ambition) per nation.

- **Britannia (Mitchell)** — naval / colonial / trade:
  *Classis Britannica* (navy), *Coloniae* (settler growth), *Mare Nostrum*
  (trade), *Romanitas* (culture conversion / unrest), *Restored Eagles*
  (manpower/discipline), plus exploration & naval-range flavor.
- **Germania (Steve)** — military / conquest:
  *Legio* (army size/manpower), *Aquila* (discipline/morale), *Romanization*
  (cheap coring), *Castra* (sieges/forts), *Imperial Roads* (movement/admin),
  plus warscore-cost / aggressive-expansion flavor.

Exact modifier values tuned during implementation against base-game idea sets.

## 7. Mission trees

One tree per nation plus a shared cooperative branch.

- **Britannia (Mitchell):** consolidate the British Isles → form Britannia →
  master the seas → colonize the New World (*Nova Roma*) → proclaim the Empire.
- **Germania (Steve):** unify the Low Countries → form Germania → conquer into
  France/HRE/Italy → dominate the continent → proclaim the Empire.
- **Shared branch:** joint-war objectives, "aid your brother-Rome" steps, and
  Pax Romana milestone missions that require both players to cooperate.

## 8. Pax Romana cooperation system

The core "building ties" mechanic. Tracks the bond between the two Romes and
rewards cooperation; never creates a subject relationship.

- **Tracking:** scripted variable(s) on each country, mirrored between them, with
  a tier flag. Three tiers: **Foederati → Concordia → Two Empires, One Legacy.**
- **Rises** from: maintaining the alliance, fighting joint wars, trading with each
  other, completing co-op mission steps, and favorable diverging-path event
  choices.
- **Strains** (never subordinates) from: competing-claim events, refusing to aid,
  or warring each other.
- **Tier effects:** reciprocal modifiers applied via `static_modifiers`
  (e.g. shared trade power, automatic military access, cheaper coring on jointly
  conquered land, idea/tech cost discounts). Higher tiers unlock **joint
  decisions** (e.g. a joint triumph, shared institution spread).
- **Ticking & wiring:** driven by `on_actions` + scripted effects/triggers;
  deterministic to stay multiplayer-safe (no RNG desync).

## 9. Events

Three event families:

- **Roman flavor:** heritage, the eagles, the Senate-in-exile, Romanization of
  new subjects.
- **Diverging paths:** sea-Rome vs land-Rome tensions; choices that strengthen or
  strain the Pax Romana without ever subjugating either side.
- **Pax Romana milestones:** first joint triumph, the two emperors' summit, tier
  promotions.

## 10. Starting diplomacy & "historical friends"

War between the two Romes is **not hard-blocked**, but they are wired so that even
AI-controlled they almost never fight:

- Starting **alliance** + **royal marriage** in `history/diplomacy/`.
- `historical_friend` entries in both country files (AI attitude → friendly).
- High starting opinion modifiers between them.
- Pax Romana penalties make hostility costly.

## 11. Mod structure (file layout)

```
two_romes/                         # mod folder (zipped for distribution)
  descriptor.mod                   # name, version, supported_version 1.37.*, tags
  common/
    country_tags/                  # register Maxima Caesariensis, Batavia + new duchies
    countries/                     # country definition files (color, graphical_culture, ideas ref)
    cultures/                      # override 00_cultures to add Roman/Latin culture
    ideas/                         # Britannia & Germania national idea sets
    government_reforms/            # Restored Empire imperial reform tree
    governments/                   # government type wiring if required
    static_modifiers/              # Pax Romana tier modifiers
    scripted_variables/            # Pax Romana thresholds
    scripted_effects/              # Pax Romana point logic, formation effects
    scripted_triggers/             # reusable conditions
    on_actions/                    # Pax Romana ticking, MP setup
  history/
    countries/                     # rulers, religion=Catholic, culture=Roman, ideas, historical_friend
    provinces/                     # ownership reassignment (fragment Britain, free Low Countries)
    diplomacy/                     # starting alliance + royal marriage
  missions/                        # britannia, germania, shared trees
  events/                          # roman flavor, diverging paths, pax romana
  decisions/                       # formation decisions + joint decisions
  localisation/
    replace/                       # romanized province names + all custom strings
  gfx/
    flags/                         # flags/CoA for the two Romes + new duchy tags
```

## 12. Out of scope (YAGNI)

- No province geometry/border/terrain changes.
- No new religions or pagan-revival mechanics (both stay Catholic).
- No romanization outside the campaign theater.
- No full "equal federation" subsystem (Pax Romana via decisions/modifiers only).
- No custom 3D/unit-model art (reuse an existing high-quality unit pack; only new
  flags/coats of arms).

## 13. Multiplayer & distribution

- Built and tested on **v1.37.5.0 (Inca)**.
- Distributed as a **shared zip**; both players unzip into
  `~/.../Documents/Paradox Interactive/Europa Universalis IV/mod/` and enable the
  same descriptor so checksums match.
- A short README documents install + how to start the MP game.

## 14. Technical risks & verification-first plan

To avoid building against assumed 1.37 syntax, the following are **verified
against the actual game files before scaffolding** (and are the known failure
points to watch):

1. **Custom tags** — confirm `common/country_tags/` + `common/countries/` format
   and which British/Low-Countries tags already exist.
2. **Government reforms** — confirm `common/government_reforms/` syntax for adding
   an imperial reform tree on this version.
3. **Custom culture** — confirm `common/cultures/` override approach and how
   `graphical_culture` selects the unit-model pack; identify the best-looking pack.
4. **Pax Romana** — confirm scripted-variable, `on_actions`, and `static_modifier`
   syntax; ensure determinism for MP (no RNG-driven desync).
5. **Missions/decisions** — confirm `missions/` slot/trigger/effect and decision
   syntax, including tag-switch (formation) effects.
6. **Localisation override** — confirm `localisation/replace/` overrides base
   province names (`PROV<id>`).
7. **MP checksum** — verify both clients get identical checksum from the zip;
   confirm the mod disables ironman/achievements as expected.

Verification happens at the start of implementation (load an empty mod, inspect
the relevant base-game files), and each subsystem is loaded and smoke-tested in
the game before moving on — surfacing failures early rather than at first MP launch.
