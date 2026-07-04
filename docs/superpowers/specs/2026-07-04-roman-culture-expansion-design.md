# Two Romes — Roman Culture Expansion — Design Spec

**Board card:** `c_4cbfe4` "enhance roman culture" · **Date:** 2026-07-04 · **Scope:** C (full)

## Goal

Turn the single `roman` culture — currently mis-filed inside the base game's
`lost_cultures_group` (alongside Spartan, Athenian, Phoenician…) — into its own
living **`roman_group`** cultural union with:

1. a heartland culture (`roman`),
2. six **provincial "melting-pot" cultures** that form as Rome romanises the lands
   it holds,
3. a **New-World culture for every one of the 12 colonial regions**, which is also
   the **default colonial-nation name** a Rome gets when it colonises that region,
4. the mechanisms that make (2) and (3) happen (deterministic, MP-safe),
5. flavour events + mission tie-ins, and the automatic cultural-union benefits of
   one shared group.

Both players remain **monarchies of `roman` primary culture** all game — this is
about the culture *group and its offshoots*, not their starting culture.

## The culture set (19 cultures, all in `roman_group`, `graphical_culture = westerngfx`)

**Heartland:** `roman` — "Roman" (both nations' primary culture).

**Provincial melting-pot cultures** (form via Romanisation of long-held land):

| Culture | Name | Forms from (source culture group) | Theatre |
|---|---|---|---|
| `britto_roman` | Britto-Roman | british | the Isles (Mitch) |
| `germano_roman` | Germano-Roman | germanic + the Low Countries | Rhineland (Steve) |
| `gallo_roman` | Gallo-Roman | french | Gaul |
| `hispano_roman` | Hispano-Roman | iberian | Hispania |
| `afro_roman` | Afro-Roman | maghrebi | Africa |
| `graeco_roman` | Graeco-Roman | byzantine/greek | the Hellenic East (Steve's Trebizond theme) |

**New-World cultures — one per colonial region.** The **colonial nation** takes the
place-name (toponym); the **culture** takes the demonym. The nation name is the
default colony name in that region for a roman-group owner.

| Colonial region | Culture key | Culture name (demonym) | Colonial nation name (toponym) |
|---|---|---|---|
| colonial_eastern_america | `nova_roman` | Nova Roman | **Nova Roma** |
| colonial_canada | `nova_caledonian` | Nova Caledonian | Nova Caledonia |
| colonial_louisiana | `nova_fluminian` | Nova Fluminian | Nova Flumina |
| colonial_california | `nova_hesperian` | Nova Hesperian | Nova Hesperia |
| colonial_mexico | `nova_aurelian` | Nova Aurelian | Nova Aurelia |
| colonial_the_carribean | `nova_insularian` | Nova Insularian | Nova Insularia |
| colonial_colombia | `nova_granatan` | Nova Granatan | Nova Granata |
| colonial_peru | `nova_andian` | Nova Andian | Nova Andia |
| colonial_la_plata | `nova_argentine` | Nova Argentine | Nova Argentaria |
| colonial_brazil | `nova_lusitanian` | Nova Lusitanian | Nova Lusitania |
| colonial_australia | `nova_australian` | Nova Australian | Terra Australis |
| colonial_alaska | `nova_thulean` | Nova Thulean | Nova Thule |

Name lists: all 19 reuse the Latin `roman` male/female/dynasty name pools (kept in
one place); provincial cultures may add a handful of local-flavour names later.
One shared group means all of them are **accepted culture** to the Romes and to
each other — cheaper coring, less unrest, cultural-union cohesion — for free.

## Components (files)

| File | Purpose | Kind |
|---|---|---|
| `common/cultures/01_roman_cultures.txt` | define `roman_group` + all 19 cultures | rewrite (mod already owns this file) |
| `common/cultures/00_cultures.txt` **override** | remove `roman` from `lost_cultures_group` | base-verbatim-minus-`roman`, **diff-verified** |
| `common/colonial_regions/00_colonial_regions.txt` **override** | add a `names` block per region for `culture_group = roman_group` → the region's Nova name | base-verbatim + 12 `names` blocks, **diff-verified** |
| `common/scripted_effects/two_romes_culture_effects.txt` | Romanisation + new-world conversion effects | new (additive) |
| `common/on_actions/two_romes_on_actions.txt` | hook the Romanisation tick + colonial-nation hook | extend existing file |
| `events/two_romes_culture.txt` | flavour events (romanised a region, founded a Nova) | new (additive) |
| `localisation/two_romes_cultures_l_english.yml` | 19 culture names + Nova colony names + event text | new (UTF-8 BOM) |
| `missions/*` | tie-ins (romanisation milestones) | edits to existing mission files |

## Mechanisms

### 1. The group + collision fix
Base `roman` lives in `lost_cultures_group`. We define `roman_group` with all 19
cultures **and** override `lost_cultures_group` to drop its `roman` member, so the
culture resolves to our group. *Risk:* culture files' merge-vs-replace behaviour
for a group key must be confirmed on load; fallback is to override the whole
`00_cultures.txt`. Either way the change is `diff`-verifiable as removal-of-one-line.

### 2. Romanisation (the melting pot) — deterministic, MP-safe
A yearly `on_yearly_pulse` scripted effect, run per Rome (and reusable by any
roman-culture owner): for each owned **cored** province whose culture is in a
mapped source group and which the owner has held long enough, convert it to the
matching blend culture (British → Britto-Roman, etc.). No RNG, no cross-writing —
same determinism rules as the Pax Romana tick. Region/culture-group gated so a
province only ever becomes the blend that fits it. Ties into the existing
province-romanisation flavour and can be accelerated by missions.

### 3. New-World deviation + colony naming
- **Nation name (toponym):** each colonial region gets a `names = { trigger = { culture_group = roman_group } name = "<toponym key>" }` block, so a Rome's colony in that region is *named* the place — **Nova Roma** in Eastern America, **Nova Caledonia** in Canada, etc.
- **Culture name (demonym):** the corresponding culture is the demonym — `nova_roman` displays "**Nova Roman**", `nova_caledonian` "**Nova Caledonian**", etc. Nation ≠ culture wording on purpose.
- **Culture adoption:** when a Roman colonial nation forms, its provinces adopt that region's culture (via the colonial-nation on_action, or a fallback decision). So the colony is *called* Nova Caledonia and its people *become* Nova Caledonian.

### 4. Flavour events + mission tie-ins
- One-shot notification event when a region first becomes majority a blend culture ("Britain is Roman again") and when a Nova culture is first founded.
- Mission hooks: a Romanisation milestone (own N provinces of blend cultures) and a colonial milestone (found a Nova) grant small rewards, reusing the mission-modifier pattern.

## Determinism / constraints
- All conversion effects: no `random`/`random_list`/MTTH; pure functions of game
  state; write only the scoping country/province. Safe for the 2-client MP game.
- Encoding: `common/`, `events/` ASCII/Windows-1252; localisation UTF-8 **with BOM**.
- Target EU4 v1.37.5.0. The two base-file overrides (`00_cultures.txt`,
  `00_colonial_regions.txt`) are version-locked and must be re-synced if the base
  version changes; both are shipped base-verbatim + our additions and diff-verified.

## Testing signal
`logs/error.log` clean of culture/colonial/on_action errors; roman shows under a
**Roman** group (not Lost Cultures); a held British region romanises to Britto-Roman
over time; a Rome's Eastern-America colony is named **Nova Roma** and its provinces
become `nova_roman`; **no MP out-of-sync**. Full checklist section added at build time.

## Risks / open items (resolve during planning)
- Culture-group and colonial-region **merge-vs-replace** behaviour (load test).
- Exact colonial-nation `on_action` hook name (verify in base `common/on_actions`).
- 19 cultures is a large cultural union — intended, but sanity-check the accepted-
  culture / coring power isn't wildly strong; tune via which cultures are `roman`-
  group vs merely romanised.
