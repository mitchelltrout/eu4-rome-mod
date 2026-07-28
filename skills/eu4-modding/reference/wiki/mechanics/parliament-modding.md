---
title: Parliament modding
source: https://eu4.paradoxwikis.com/Parliament_modding
category: mechanics
description: "Explains how Parliament Bribes and Issues are scripted in common/parliament_bribes and common/parliament_issues."
---

# Parliament modding

Parliament Bribes are found at /Europa Universalis IV/common/parliament_bribes/. Parliament Issues are found at /Europa Universalis IV/common/parliament_issues/.

## Adding a Bribe

All bribes must be named uniquely. A bribe follows this format:

```
#FROM = province
<name> = {
	# If bribe targets a certain province use scope FROM
	# Otherwise, use normal triggers
	trigger = {
		<triggers>
	}

	# Action that occurs when bribe is enacted. Uses normal command effects.
	effect = {
		<effects>
	}
	
	# Defines how likely a bribe is to appear
	chance = {
		factor = <int>
	}
	
	# The importance the AI places on enacting this reform relative to other bribes
	ai_will_do = {
		factor = <int>
	}
}
```

## Adding an Issue

All issues must be named uniquely. An issue follows this format:

```
<name> = {
	# 1, 2, or 3; meaning mil, dip, or adm, respectively.
	category = <int>

	# The conditions that allow the issue to be available.
	allow = {
		<triggers>
	}
	
	# Optional. Commands executed upon enacting the issue
	effect = {
		<effects>
	}
	
	# Optional. Modifier applied for the duration of the downtime between debates.
	modifier = {
		<modifier>
	}
	
	# Chance for issue to appear.
	chance = {
		factor = <int>
		modifier = {
			factor = <int>
			<triggers>
		}
	}
	
	# Determines how many seats will back up the issue.
	# If undefined then the game uses the PARLIAMENT_BACKING_PERCENTAGE from the Defines.
	backing_percentage = <int>
	
	# Determines how long the effects of a passed debate last, and also the amount of time before you can debate the next issue after passing one.
	# If undefined then the game uses the PARLIAMENT_EFFECT_DURATION from the Defines.
	effect_duration = <int>
	
	# Determines how long the debate will go before it gets into the phase where it can be randomly closed.
	# If undefined then the game uses the PARLIAMENT_DEBATE_DURATION from the Defines.
	debate_duration = <int>
	
	# Determines the chance debate is ended after debate_duration or PARLIAMENT_DEBATE_DURATION.
	# Defaults to PARLIAMENT_CHANCE_OF_DECISION from the Defines.
	chance_of_decision = <float>
	
	# Chance AI will enact it
	ai_will_do = {
		factor = <int>
		modifier = {
			factor = <int>
			<triggers>
		}
	}
}
```

## Localisation

Localization for Bribes follows this format:

```
<name>: "name"
```

Localization for Issues follows this format:

```
<name>: "name"
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • Parliament • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
