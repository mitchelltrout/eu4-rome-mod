# Two Romes — modding reference (verified against EU4 v1.37.5.0)

## Test loop (run after every task)
1. Ensure the symlink exists (Task 2) so the game sees `mod/two_romes`.
2. Launch EU4 launcher → enable "Two Romes" playset → Play.
3. At the main menu (no need to start a game for load errors), Alt-Tab.
4. Open `~/.local/share/Paradox Interactive/Europa Universalis IV/logs/error.log`.
5. PASS = no lines referencing our files/tags (MXC, BAT, roman, two_romes).
   Some pre-existing base-game warnings are normal; only *new* lines about our
   content are failures.
6. For identity checks that need a running game, start observer mode and use the
   console (see below).

## Console commands (in-game, ` or ~ to open)
- `tag MXC` / `tag BAT` — switch to a nation (only works once it owns land; Phase 2+).
- `culture` list is visible in the country/province UI.

## Encoding
- common/ and history/ files: Windows-1252 (ANSI).
- localisation/ files: UTF-8 with BOM.

## Verified syntax templates
### country_tags entry (common/country_tags/)
`MXC = "countries/MaximaCaesariensis.txt"`

### country definition (common/countries/<Name>.txt)
graphical_culture = westerngfx ; color = { r g b } ; revolutionary_colors = { r g b }
historical_idea_groups = { ... } ; historical_units = { ... } ; monarch_names = { "Name #N" = weight }
leader_names / ship_names / army_names / fleet_names = { ... } ; historical_friends = { TAG }

### culture group (common/cultures/<file>.txt) — additive new group, no override
group = { graphical_culture = westerngfx  culture = { primary = TAG  male_names={} female_names={} dynasty_names={} } }

### country history (history/countries/<TAG> - <Name>.txt)
government = monarchy ; add_government_reform = <reform> ; government_rank = N
mercantilism = 25 ; technology_group = western ; primary_culture = roman ; religion = catholic
capital = <provid> ; national_focus = ADM|DIP|MIL ; 1444.1.1 = { monarch = {...} heir = {...} }

### province history (history/provinces/<id> - <name>.txt) — Phase 2 only
owner = TAG ; controller = TAG ; add_core = TAG ; culture = roman ; religion = catholic ; capital = "Name"

### flags
gfx/flags/<TAG>.tga  (128x128 TGA; a valid base-game TGA works as functional art)

### missions (missions/<file>.txt) - verified Phase 3c
- A file holds one or more series: `<key>_missions = { slot=1..5  generic=no  ai=yes  has_country_shield=yes  potential={...}  <mission>={ ... } }`.
- Mod mission files with **unique filenames are additive** (base generic missions still fill empty slots) - do NOT reuse a base filename.
- Each `<mission> = { icon=<GFX name>  position=1..N (row)  required_missions={ keyA keyB }  trigger={...}  effect={...}  provinces_to_highlight={...} }`. `required_missions` may reference keys in other series/columns (cross-link capstones this way).
- **Follow a nation through tag switches** by gating the series `potential` on a persistent country flag (e.g. `has_country_flag = britannic_rome`), NOT on `tag =`. Flags survive `change_tag`, so MXC/BTA/RMW share one tree + its completion state. (Mirrors base `DOM_Britain_Missions.txt`.)
- **Icons:** reuse base names only (no new GFX). Get a valid palette from `grep -h 'icon =' <base>/missions/*.txt | sort -u`.
- **Loc keys:** `<mission_key>_title` and `<mission_key>_desc` (UTF-8 w/ BOM loc file).
- **GOTCHA - trade_share is province-scoped, not node-scoped:** `<province_id> = { trade_share = { country = ROOT  share = N } }` checks ROOT's % power in that province's trade node. There is NO `english_channel = { trade_share ... }` node-name form. Anchor on any province in the node (verify membership in `common/tradenodes/00_tradenodes.txt`); ROOT need not own the anchor. (english_channel anchor = 236 London; north_sea anchor = 246 Northumberland.)
- Verified triggers used: owns, development, total_development, num_of_cities, adm_tech, tag, has_country_flag, navy_size_percentage, army_size_percentage, num_of_colonists, has_idea_group, government_rank, is_at_war, prestige, any_ally, has_opinion={who value}, any_owned_province={continent=north_america}, any_subject_country={is_colonial_nation=yes}.
- Effects that need NO extra modifier files: add_prestige, add_{adm,dip,mil}_power, add_{army,navy}_tradition, add_manpower, add_sailors, add_treasury, add_mercantilism, add_stability, add_splendor, capital_scope={add_base_tax/production/manpower}. (add_country_modifier/add_province_modifier need a defined modifier - avoid until the Pax Romana modifier phase.)
