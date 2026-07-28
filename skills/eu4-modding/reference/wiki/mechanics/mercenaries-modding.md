---
title: Mercenaries modding
source: https://eu4.paradoxwikis.com/Mercenaries_modding
category: mechanics
description: "Explains how mercenary companies are defined in common/mercenary_companies."
---

# Mercenaries modding

Mercenary companies are defined in text files within the `common/mercenary_companies` folder. Multiple companies may be defined in a single file. In-game, they will be listed in the reversed order of how they are defined in files.

## Definition of a Mercenary Company

The following is a brief explanation on each parameter of a mercenary company, using Hungary's *Black Army* as an example.

```
merc_black_army = {
    mercenary_desc_key = FREE_OF_ARMY_PROFESSIONALISM_COST

    regiments_per_development = 0.04        # Size of the mercenary company based on the recruiting country's development. (always rounds down)
    cost_modifier = 0.75                    # Cost multiplier of the mercenary company. Note that there is a base +50% maintenance cost on mercenaries applied after this multiplier.

    home_province = 153                     # Mercenary company's province of origin. Distance determines recruitment time and range. If unspecified, will be a local company.

    cavalry_weight = 0.2                    # Fraction of the army that is composed of cavalry.
    artillery_weight = 0.4                  # Fraction of the army that is composed of artillery.
    
    cavalry_cap = 4                         # Mercenary company will never have more than this many cavalry.

    sprites = { easterngfx_sprite_pack }    # Unit graphics that the mercenary company uses.

    trigger = {                             # The conditions for the mercenary company to be shown in the mercenary recruitment tab.
        OR = {
            has_country_modifier = hun_black_army
            has_reform = black_army_reform
        }
    }

    modifier = {                            # Modifier that is applied to the regiments of the mercenary company. Note that they receive your nation's army modifiers as well.
        discipline = 0.05
    }

    # counts_towards_force_limit = no       # If mercenary company counts toward force limit
    # min_size = 4                          # Minimum size of the mercenary army
    # max_size = 20                         # Maximum size of the mercenary army
    # manpower_pool = 50                    # Starting manpower pool
    # no_additional_manpower_from_max_size = yes  # If extra manpower from company being above max_size is transfered to company's manpower pool
}
```

### Composition of a Mercenary Company

Mercenary companies are composed of infantry by default. You can adjust the composition using `cavalry_weight` and `artillery_weight`, as well as capping the number of a regiment type using `cavalry_cap`. When a regiment type has hit its cap, (using the black army as an example) further regiments will be split according to the ratio of infantry and artillery. Therefor, additional regiments will follow the ratio `0.5:0.0:0.5` rather than `0.4:0.2:0.4`.

## Localisation of Mercenary Companies

Names of mercenary companies are localised as such:

```
l_english:
 merc_black_army: "Black Army"
```

## Relevant to Modding Mercenary Companies

### Defines

The following are all [defines](../scripting/defines.md) that affect mercenary companies:

```
NDefines.NEconomy.LAND_TECH_MERC_MAINTENANCE_IMPACT = 0.08;                -- How much mercenary maintenance increases per military tech.
NDefines.NMilitary.PARTICIPATION_SCORE_MERC_MULT = 0.50;                   -- How much less war participation you get from fighting using mercenaries.
NDefines.NMilitary.MERCENARY_REINFORCE_COST_MULTIPLIER = -1.0;             -- Modifies the reinforcement cost for mercenaries.
NDefines.NMilitary.MERCENARY_BASE_COST = 10.0;                             -- Increased hiring cost per regiment in the mercenary company.
NDefines.NMilitary.MERCENARY_COMPANY_HIRING_COST_MONTHS = 48;              -- How many months of maintenance you must pay upfront when hiring a company.
NDefines.NMilitary.MERCENARY_COMPANY_STARTING_MORALE = 0.5;                -- How much morale mercenary armies have upon recruitment.
NDefines.NMilitary.MERCENARY_COMPANY_MIN_REGIMENTS = 4;                    -- Minimum size of a mercenary company, regardless of nation's development.
NDefines.NMilitary.MERCENARY_COMPANY_MAX_REGIMENTS = 60;                   -- Maximum size of a mercenary company, regardless of nation's development.
NDefines.NMilitary.MERCENARY_COMPANY_MANPOWER_PER_REGIMENT = 2.0;          -- How much reserve manpower a company has. (multiplied by 1000 per regiment)
NDefines.NMilitary.MERCENARY_COMPANY_MANPOWER_RECOVERY = 120;              -- How many months it takes for a company to fully replenish its manpower from zero.
NDefines.NMilitary.MERCENARY_COMPANY_HIRED_MANPOWER_RECOVERY_MOD = 2.0;    -- Multiplier on how many months to replenish manpower while employed.
NDefines.NMilitary.MERCENARY_COMPANY_LOW_MANPOWER_THRESHOLD = 0.1;         -- At what fraction of reserve manpower the player is shown an alert.
NDefines.NMilitary.MERCENARY_TRADE_RANGE_MODIFIER = 1.0;                   -- What fraction of trade range is used to determine mercenary recruitment range.
NDefines.NMilitary.MERCENARY_COMPANY_BUILDING_TIME = 0.25;                 -- Multiplies by the distance from company's home province in pixels to determine recruitment time in days.
NDefines.NMilitary.MERCENARY_COMPANY_LOCAL_VIRTUAL_DISTANCE = 40;          -- How many "pixels away" local companies pretend to be.
NDefines.NMilitary.MERCENARY_COMPANY_ARMY_TRADITION = 50.0;                -- At what army tradition mercenary leaders are generated at.
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • Mercenaries • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
| --- | --- |

| Map | [Map](map-modding.md) • [Map Modding Quick Reference](map-modding-quick-reference.md) • [Random New World](random-new-world-modding.md) • [Trade nodes](trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](../assets/model-modding.md) • [Interface](../assets/interface-modding.md) • [Graphical Assets](../assets/graphical-asset-modding.md) • [Fonts](../assets/font-modding.md) • [Unit models](../assets/unit-models.md) |
| --- | --- |

| Audio | [Music](../assets/music-modding.md) • [Sound](../assets/sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • [Run files](../scripting/run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](province-modding.md) • [Map Modding Quick Reference](map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](../scripting/scripting-tutorial.md) |
| --- | --- |
