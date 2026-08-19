# EU4 file map — vanilla source → mod target

Base paths are relative to the EU4 install root; `<mod>` is the mod root.
All base `.txt` are Windows-1252 — read/grep with `-a` (use `eu4-grep.sh`).

| Mechanic | Vanilla source (exemplar) | Mod target | Notes |
| --- | --- | --- | --- |
| Estates | `common/estates/001_brahmins.txt` | `<mod>/common/estates/` | estate + its privilege list |
| Estate privileges | `common/estate_privileges/0002_rajput_privileges.txt` | `<mod>/common/estate_privileges/` | |
| Estate agendas | `common/estate_agendas/0002_rajput_agendas.txt` | `<mod>/common/estate_agendas/` | |
| Government reforms | `common/government_reforms/00_government_reforms.txt` | `<mod>/common/government_reforms/` | |
| Government tiers | `common/governments/00_governments.txt` | `<mod>/common/governments/` | adding reform tiers requires overriding the whole file (see gotchas) |
| Government names | `common/government_names/00_government_names.txt` | `<mod>/common/government_names/` | |
| Government mechanics | `common/government_mechanics/00_cossacks.txt` | `<mod>/common/government_mechanics/` | |
| Great projects (monuments) | `common/great_projects/00_great_projects.txt` | `<mod>/common/great_projects/` | |
| National ideas | `common/ideas/00_country_ideas.txt` | `<mod>/common/ideas/` | basic/generic in `00_basic_ideas.txt` |
| Cultures | `common/cultures/00_cultures.txt` | `<mod>/common/cultures/` | |
| Colonial regions | `common/colonial_regions/00_colonial_regions.txt` | `<mod>/common/colonial_regions/` | |
| Event modifiers | `common/event_modifiers/00_event_modifiers.txt` | `<mod>/common/event_modifiers/` | |
| Scripted effects | `common/scripted_effects/00_scripted_effects.txt` | `<mod>/common/scripted_effects/` | |
| Scripted triggers | `common/scripted_triggers/00_scripted_triggers_estates.txt` | `<mod>/common/scripted_triggers/` | |
| On actions | `common/on_actions/00_on_actions.txt` | `<mod>/common/on_actions/` | |
| Country tags | `common/country_tags/00_countries.txt` | `<mod>/common/country_tags/` | |
| Country definitions | `common/countries/Aachen.txt` | `<mod>/common/countries/` | one file per tag |
| Decisions | `decisions/AbolishTheElectiveMonarchy.txt` | `<mod>/decisions/` | |
| Missions | `missions/00_Generic_missions.txt` | `<mod>/missions/` | |
| Events | `events/AlcheringaEvents.txt` | `<mod>/events/` | |
| History: countries | `history/countries/` | `<mod>/history/countries/` | `historical_friend = TAG` (singular) |
| History: provinces | `history/provinces/` | `<mod>/history/provinces/` | |
| History: diplomacy | `history/diplomacy/` | `<mod>/history/diplomacy/` | |
| Localisation | `localisation/*_l_english.yml` | `<mod>/localisation/` | override via `localisation/replace/` |
| Flags | `gfx/flags/*.tga` | `<mod>/gfx/flags/` | |
| Unit sprite packs | `dlc/<pack>/<pack>.zip` → `gfx/sprite_packs/NNN_sprites.txt` | `<mod>/gfx/sprite_packs/` | `country_trigger { primary_culture = ... }` (singular); search with `eu4-grep.sh -z` |
| Sprite pack precedence | `gfx/sprite_packs_order/00_sprite_pack_orders.txt` | `<mod>/gfx/sprite_packs_order/` | numeric, higher wins, default 0 — a mod pack MUST register here or it loses to DLC (gotcha 4) |
