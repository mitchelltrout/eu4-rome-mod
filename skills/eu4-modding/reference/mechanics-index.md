# EU4 mechanics index — what's moddable

Start mechanic discovery here: for each system, what you can do, the wiki page,
and where the vanilla exemplar lives (see `file-map.md`).

**Reading the wiki:** the pretty HTML pages are Cloudflare-protected, but
`scripts/wiki-read.py "Page title"` reads them anyway (direct MediaWiki
`action=raw` when possible, Wayback Machine fallback, cached locally). The
master index of every modding subpage is the **Modding** hub
(<https://eu4.paradoxwikis.com/Modding>). URLs below are canonical page titles —
pass the title to `wiki-read.py`.

| System | What you can do | Wiki page | Local exemplar |
| --- | --- | --- | --- |
| Government reforms | Add reforms carrying modifiers, `conditional` blocks, unlocked mechanics and `on`-adopt effects; gate by tier/culture/religion/DLC | `Government_reform` | `common/government_reforms/00_government_reforms.txt` |
| Government types & tiers | Define government types and the reform *tiers* a type exposes; tribal/monarchy/republic/theocracy trees | `Government` | `common/governments/00_governments.txt` |
| Estates | Define an estate: loyalty/influence, land share, interactions; attach privileges and agendas; scripted `country_modifier`/`land_share` | `Estate_modding` | `common/estates/001_brahmins.txt` |
| Estate privileges | Persistent modifiers + `on_granted`/`on_revoked` effects, influence/loyalty cost, benefits/drawbacks, conditions | `Estate_modding` | `common/estate_privileges/0002_rajput_privileges.txt` |
| Estate agendas | Repeatable goals with a trigger, task, reward, and time limit | `Estate_modding` | `common/estate_agendas/0002_rajput_agendas.txt` |
| Great projects (monuments) | Tiered monuments: per-tier `country_modifiers`/`area_modifier`/`province_modifiers`, build & upgrade costs, `can_use`/`can_upgrade` triggers, `on_upgraded` effects | `Great_project` | `common/great_projects/00_great_projects.txt` |
| National ideas | A country's 7 ideas + traditions + ambition, each a modifier block; assign via `country = { ... }` idea set | `National_ideas` | `common/ideas/00_country_ideas.txt` |
| Idea groups (generic) | Adm/dip/mil group of 7 ideas + bonus, `trigger` to appear, `category`; used for policies | `Idea_groups` | `common/ideas/00_basic_ideas.txt` |
| Cultures & groups | Add cultures inside a culture group (shared `graphical_culture`, `male/female_names`, `dynasty_names`); union tags, `country`/`province` culture conversion | `Culture` | `common/cultures/00_cultures.txt` |
| Events | `country_event`/`province_event` with `trigger`, `mean_time_to_happen`, `immediate`, `option` blocks; fire via `on_actions`, decisions, or MTTH | `Event_modding` | `events/AlcheringaEvents.txt` |
| Decisions | `country_decisions` with `potential`/`allow` triggers, `effect`, `ai_will_do`; used for formations, toggles, one-shots | `Decisions` | `decisions/AbolishTheElectiveMonarchy.txt` |
| Missions | Mission trees (`missions/`), slots/branches, `required_missions`, `trigger` (completion), `effect` (reward); tie to events/modifiers | `Missions` | `missions/00_Generic_missions.txt` |
| Country creation | New tags (`common/country_tags/`), country def (colors, graphical_culture), history/countries + history/provinces setup, diplomacy | `Modding` (hub → Country) | `common/country_tags/00_countries.txt`, `common/countries/Aachen.txt` |
| Localisation | `key:0 "text"` YAML in `*_l_english.yml`; override vanilla via `localisation/replace/`; `$VAR$` substitution, colour/scope tags | `Localisation` | `localisation/*_l_english.yml` |
| Unit looks (sprite packs) | Reskin units via a sprite pack whose `country_trigger` matches (e.g. `primary_culture = roman`); precedence set numerically in gfx/sprite_packs_order/, default 0; independent of `graphical_culture` | `Unit_modding` | `dlc/<pack>/<pack>.zip → gfx/sprite_packs/NNN_sprites.txt` |
| Scripted effects / triggers | Reusable named `effect`/`trigger` blocks referenced elsewhere; DRY for repeated logic | `Effects`, `Conditions` | `common/scripted_effects/`, `common/scripted_triggers/` |
| On actions | Hook effects to engine events (on_startup, on_monthly, on_battle_won, …) | `On_actions` | `common/on_actions/00_on_actions.txt` |
| **Papacy / Curia** | Rewrite the Catholic `papacy` block: `papal_tag`, `seat_of_papacy`, the three **Council of Trent positions** (`harsh`/`neutral`/`concilatory`) and the four **concessions**, plus the papal-action list (each with its own `ai_will_do`). **You cannot influence which position a nation picks** — there is no setter and no AI weight; `council_position` is a read-only trigger. You do not need to: each nation picks its own position, and the **curia controller chooses the concessions**, which apply to *all* Catholic countries and persist permanently after the council ends. Concession cost (500–2000 ducats) scales with how many cardinals share that position. | `Papacy` | `common/religions/00_religion.txt` (the `catholic → papacy` block) |
| Event modifiers | Named timed/permanent modifiers applied to country/province/ruler via `add_*_modifier` | `Modifiers` | `common/event_modifiers/00_event_modifiers.txt` |
