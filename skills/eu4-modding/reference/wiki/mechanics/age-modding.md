---
title: Age modding
source: https://eu4.paradoxwikis.com/Age_modding
category: mechanics
description: "Documents how in-game Ages, which activate rules like Absolutism and Splendor, are defined in common/ages/*.txt."
---

# Age modding

**Ages** are dynamic periods ingame that activate special rules such as Absolutism and permit the spending of Splendor, gained through objectives, on age-specific modifiers.

## Ages

The Ages for the game are defined in /Europa Universalis IV/common/ages/*.txt. You can have as a little as one age, or as many as you can create. There is an age usher-in time delay set in defines that delays when the next age happens, 120 months in vanilla.

Ages follow this format:

```
<age> = {
    # The year after which the age will be active in history
    start = <year>
    
    # The conditions for the age to happen (starts the usher-in-time countdown)
    can_start = {
        <triggers>
    }
    
    # Added to enable the Religious Conflict features, i.e. Crusades.
    religious_conflicts = yes
    
    # Added to enable the Absolutism feature.
    absolutism = {
        # Each entry defines the absolutism gain or loss from the action.
		<entries>
	}
    
    # Objectives ...
    objectives = {
        <objective> = {
            # When to show the objective
            allow = {
                <triggers>
            }
            
            # When the objective is met
            <trigger>
        }
    }
    
    # Abilities ...
    abilities = {
        <ability> = {
            # When to show the ability
            allow = {
                <triggers>
            }
            
            # Effect to execute when ability is taken
            effect = {
                <effect>
            }
            
            # Modifier to grant when ability is taken
            modifier = {
                <modifier>
            }
            
            # Rule ability to grant when ability is taken
            rule = {
                <rule>
            }
            
            # How likely the AI is to take this ability
            ai_will_do = {
                factor = <int>
            }
        }
    }
}
```

### Absolutism entries

The absolutism scope takes specific commands, with the value representing the amount of Absolutism lost or gained when the action is taken.

```
harsh_treatment
stability = <float>
decrease_autonomy_command = <float>
strengthen_government = <float>
increase_autonomy_command = <float>
debase_currency = <float>
execute_rebel_acceptance_command = <float>
seat_in_parliament = <float>
war_exhaustion = <float>
```

### Abilities

The following modifiers are unique to Ages, they are used in the `rule = { }` scope within an ability.

```
can_transfer_vassal_wargoal = yes
can_chain_claim = yes
can_colony_boost_development = yes
attack_bonus_in_capital_terrain = yes
force_march_free = yes
ignore_coring_distance = yes
```

## Interface

New ages must be added to `ages_view.gui` as a new **WindowType** within the **ages_view** window.

For example:

```
WindowType = {
    name = "<age name>"
	# ...
}
```

### Abilites and Objectives

The icons for abilities and objectives must be defined in a **.gfx** file. For example:

```
spriteType = {
    name = "GFX_obj_discover_america"
    texturefile = "gfx/interface/ages/obj_discover_america.dds"
}

spriteType = {
    name = "GFX_ab_allow_feudal_de_jure_law"
    texturefile = "gfx/interface/ages/ab_allow_feudal_de_jure_law.dds"
}
```

### Topbar

It is important to note that Ages will edit the top-bar background when entering a Golden Age. Without the following **spriteTypes**, the game will crash when entering a golden age:

```
GFX_topbar_liberty_overlay_golden
GFX_age_frame_addon_golden
GFX_age_button_golden
GFX_topbar_bg_golden
GFX_topbar_portrait_value_bg_golden
```

### Localisation

You define the name of an age through localisation. For example if you wanted to change the localisation of the "Age of Discovery", your localisation key would be age_of_discovery. Its description would then be age_of_discovery_desc. There is also a short name which is used in the "Score through Ages" table in the ledger.

```
l_english:
 age_of_discovery: "Age of Discovery"
 age_of_discovery_desc: "New description for the Age of Discovery"
 age_of_discovery_short: "Discovery"
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • Ages • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
