---
title: Diplomatic action modding
source: https://eu4.paradoxwikis.com/Diplomatic_action_modding
category: mechanics
description: "Explains how to modify existing diplomatic actions or add new ones via common/diplomatic_actions."
---

# Diplomatic action modding

There are two methods to modifying diplomatic actions: controlling the conditions of hard-coded interactions in /Europa Universalis IV/common/diplomatic_actions, and adding new interactions in /Europa Universalis IV/common/new_diplomatic_actions

## Diplomatic actions

The **00_diplomatic_actions.txt** file in /Europa Universalis IV/common/diplomatic_actions controls the conditions for vanilla diplomatic actions, such as royal marriage. You can add effects to these actions, but cannot remove the ones that are present in vanilla.

To do so, you add a condition scope to the appropriate action scope, creating the action scope if it does not exist. For example, if you wanted to prevent *study_technology* from being used if the current country is a republic, you'd do the following:

```
study_technology = {
    condition = {
        tooltip = CANNOT_STUDY_TECHNOLOGY
        potential = {
            government = republic
        }
        allow = {
            always = no
        }
    }
}
```

The **potential** here is used to limit when the condition is applied. The **allow** on the other hand is used to restruct when the action is blocked.

ROOT is the country using the action, FROM is the country being targeted for the action.

You can add a tooltip with the **tooltip** line, which appears when the condition is valid and is disallowing the action.

The general format is:

```
<action> = {
    condition = {
        tooltip = <string>
        potential = {
            <triggers>
        }
        allow = {
            <triggers>
        }
    }
}
```

## Hardcoded limitations

Certain diplomatic actions appear to be hardcoded and cannot be modified at all. The known ones are :

- charter_company
- fabricate_claim (Only seems to work for the province view fabricate instead of the diplomatic action)
- slander_merchants
- sabotage_recruitment
- corrupt_officials

## New diplomatic actions

The **00diplomatic_actions.txt** file in /Europa Universalis IV/common/new_diplomatic_actions is used to implement new diplomatic actions. You can create new files for new actions.

```
<action> = {
    category = <category>           # Which diplomatic action list the action will appear in.
    
    alert_index = <int>             # The alert to use for the action. Refer to static_actions for the indexes. Optional.
    alert_tooltip = <key>           # The localisation key to display in the alert tooltip. Optional.
    
    require_acceptance = yes / no   # Whether the action needs to be accepted by the target country for the accept effect to execute.
    
    # Determines when the action is visible
    is_visible = {
        <triggers>
    }
    
    # Determines when the action can be taken
    is_allowed = {
        <trigger> 
        # variable_arithmetic_trigger can be used here to use export_to_variable to extract and compare values such as ruler_age, etc
    }
    
    # Which effects to execute on acceptance
    on_accept = {
        <effects>
    }
    
    # Which effects to execute on decline (if declinable). Optional.
    on_decline = {
        <effects>
    }
    
    # Controls the AI's acceptance of the action, if acceptable. Optional.
    ai_acceptance = {
        # Add an AI factor entry
        add_entry = {
            name = <key>    # The localisation key to display for this factor
            
            # Restricts this entry to the countries that validate the triggers. Optional.
            limit = {
                <triggers>
            }
            
            # ai_value MUST always be created within an entry first.
            export_to_variable = {
                variable_name = ai_value
                value = <exportable value>      # Which exportable value to export
                who = FROM                      # Who to export the value from
                with = THIS                     # Who the ai_value is for
            }
            
            # You can then change ai_value with effects such as multiply_variable, etc
        }
    }
    
    # Controls the AI's usage of the action
    ai_will_do = {
        <triggers>
    }
}
```

**is_allowed** makes use of the variable arithmetic trigger, for more information see [Variables](../scripting/variables.md). Look at the examples in the **00diplomatic_actions.txt** file as well for further understanding.

ROOT is the country using the action, FROM is the country being targeted for the action.

### Categories

The diplomatic action category types:

- alliance
- influence
- relation
- dynasty
- covert
- economy
- access
- emperor
- papacy
- great_powers

Additionally, you can use "debug" as well as any other eu4 keyword (e.g. triggers, effects, scopes, modifiers) to create new categories.

Which one you choose determines their order (but always after vanilla categories)

#### Graphics and Localisation

New categories are localized as `DIPLOMACYACTION_CATEGORY_<keyword>`. A new icon can be added by creating a 24x24 image with a few pixels of padding around the icon. 18x18 for the icon in a 24x24 image seems to be the sweet spot. The file name is unimportant, but it generally follows the form `icon_diplomacy_<keyword>.dds`. It may make more sense to replace the keyword in the file name with something more related to the new category you are creating, but that's a matter of preference. The GFX entry must follow the form `GFX_diplomacy_action_<keyword>`. As an example, if you pick `random_list` to be the new category name, it will be localized as `DIPLOMACYACTION_CATEGORY_random_list`. The graphics entry would be as follows:

```
spriteType = {
	name = "GFX_diplomacy_action_random_list"
	texturefile = "gfx//interface//<file_name_here>.dds"
	alwaystransparent = yes
}
```

### Localisation

New diplomatic actions need the following localisation keys defined:

```
<action>: "Action"
<action>_title: "Action"
<action>_desc: "Description"
<action>_tooltip: "Description"
<action>_alert_tooltip: "Action"
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • Diplomatic actions • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
