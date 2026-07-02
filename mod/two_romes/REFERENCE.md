# Two Romes — modding reference (verified against EU4 v1.37.5.0)

## Test loop (run after every task)
1. Ensure the symlink exists (Task 2) so the game sees `mod/two_romes`.
2. Launch EU4 launcher → enable "Two Romes" playset → Play.
3. At the main menu (no need to start a game for load errors), Alt-Tab.
4. Open `~/.local/share/Paradox Interactive/Europa Universalis IV/logs/error.log`.
5. PASS = no lines referencing our files/tags (MAX, BAT, roman, two_romes).
   Some pre-existing base-game warnings are normal; only *new* lines about our
   content are failures.
6. For identity checks that need a running game, start observer mode and use the
   console (see below).

## Console commands (in-game, ` or ~ to open)
- `tag MAX` / `tag BAT` — switch to a nation (only works once it owns land; Phase 2+).
- `culture` list is visible in the country/province UI.

## Encoding
- common/ and history/ files: Windows-1252 (ANSI).
- localisation/ files: UTF-8 with BOM.

## Verified syntax templates
### country_tags entry (common/country_tags/)
`MAX = "countries/MaximaCaesariensis.txt"`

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
