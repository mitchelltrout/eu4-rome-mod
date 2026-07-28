---
title: Decision modding
source: https://eu4.paradoxwikis.com/Decision_modding
category: mechanics
description: "Explains the required and optional fields for scripting decisions."
---

# Decision modding

A decision must contain the following:

- A unique title
- A set of potential triggers
- A set of conditions that allow the decision to be used
- A set of effects

You may also include:

- Instructions for the AI
- A country tag to limit it to one country

Decisions use the standard [triggers](../scripting/triggers.md), [commands](../scripting/effects.md), and [scopes](../scripting/scopes.md) in their scripting stage, so check there for a reference if you need it.

## Creating the decision

Decisions are found and created in the Decisions folder, any new decision you wish to make can be either made here or in your mods folder.

All decision files must begin and end in the same way:

```
country_decisions = {
}
```

Unlike with events, where country_event or province_event begins an individual event, country_decisions encapsulates absolutely everything contained within the file, which can include multiple decisions. No text which is not #notes should be contained outside these brackets.

## Decision title

The title of a decision must be unique. It must not be shared with any other decision either in Paradox's script or in mods. Any alphanumeric text can be used as a decision title, though something related to the content of the decision is simplest.

```
my_first_decision = {
}
```

Within these brackets goes everything related to this new decision. Some decisions show a green background instead of a blue one, e. g. formations of nations such as Prussia, Germany, Italy, Great Britain etc. To achieve this add

```
major = yes
```

as the very first line inside your decision scope.

You can manually define the background color. The color definition used the default RGB values, which range from 0 to 255 (i.e. not decimal RGB).

```
color = { <r> <g> <b> }
```

## Potential

The potential section determines the conditions for being able to see the decision in the decisions panel of the UI. The decision cannot be used even by the AI if the potential triggers are not met, even if all the "allow" triggers are met.

```
potential = {
	tag = ENG
	owns_core_province = 236 # London
	exists = SCO
	NOT = { has_country_flag = mydecisionflag }
}
```

Usually you want to ensure that a decision, once taken, cannot be immediately taken again. The easiest way to avoid this is to demand that the country not have a country flag that will be given to it in the effects section. However, it is entirely possible to have a decision that can be taken repeatedly.

## Allow

The allow section determines whether the decision can be enacted by the player or AI, assuming all the potential triggers have been met. In the UI, the green tick will be highlighted when the conditions are met and an alert will be displayed indicating that a decision can be taken.

```
allow = {
	stability = 2
	senior_union_with = SCO
}
```

## Provinces to highlight

The provinces to highlight section allows to customize highlighted provinces, to not rely entirely on the "Allow" section, or in case of using custom triggers, to fill up missing tooltip.

```
provinces_to_highlight = {
	OR = {
		province_id = 830
		province_id = 831
    }
	scripted_trigger_check = yes
	NOT = { owned_by = ROOT }
}
```

## Effect

The effect section determines what the decision will do immediately after being enacted. For example:

```
effect = {
	SCO = { add_manpower = -8 }
	add_prestige = 20
	set_country_flag = mydecisionflag
}
```

Note that the "mydecisionflag" referenced earlier is set in the effects section to prevent the decision from being indefinitely re-usable.

## Ai will do

This section gives the AI instructions about when to use the decision. This section is optional.

To have the AI use the decision whenever it's available, use the following script:

```
ai_will_do = {
	factor = 1
}
```

And to ensure that the AI will never take the decision, use the following:

```
ai_will_do = {
	factor = 0
}
```

It is also possible to set conditions:

```
ai_will_do = {
	factor = 1
	modifier = {
	 	factor = 0
	 	NOT = { prestige = 50 }
	}
}
```

Note: The factors of given modifiers is multiplied with the base factor, so the first factor defined in the "ai_will_do" section has to be higher than 0, if the AI should be able to enact the decision.

## AI importance

An optional section of the decision is AI importance. It determines how highly the AI prioritises enacting this decision. A factor of around 400 appears to be "high priority":

```
ai_importance = 400
```

## AI Restrictions

You can specify a province ID that the country should not attempt to core, or a tag to not integrate, when the decision is available. This is used to prevent AIs from wasting monarch points on coring or integrating actions that will become unneccessary through the decision.

```
do_not_core = 1234
do_not_integrate = TAG
```

## Localisation

When the decision is complete, it should be localised. Decisions are localised as follows:

```
my_first_decision_title: "My First Decision"
my_first_decision_desc: "This is the first decision I have scripted."
```

"_title" is used to determine the name of the decision in the UI, while "_desc" determines its description.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • Decisions • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
