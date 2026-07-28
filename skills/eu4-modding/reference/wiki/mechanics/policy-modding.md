---
title: Policy modding
source: https://eu4.paradoxwikis.com/Policy_modding
category: mechanics
description: "Explains the required and optional fields for scripting policies."
---

# Policy modding

A policy must contain the following:

- A unique name
- monarch_power
- Conditions for it to show up (in vanilla they're based on idea groups)
- Conditions for it to be allowed (in vanilla they're based on full idea groups)
- Two assigned idea groups (game will crash in new policy system as it won't be able to find graphics to show)
  - This means that the *allow* clause must use *has_idea_group* or *full_idea_group* for two different idea groups
  - They do not have to be part of an AND, however - you can put multiple idea groups in a single OR and it will work
- Modifiers

Optionally, you can also include:

- The AI likelihood of using it

The string monarch_power determines from which monarch point type it takes maintenance. For example, writing “ADM” (without the quotation marks) at the end would make it cost one administrative monarch point per month. The policies are found in /Europa Universalis IV/common/policies.

## Adding a policy

Conditions for the policy to show in-game go under “potential” while conditions for the policy to be available must be listed under “allow.” The modifiers go directly under the policy, as demonstrated in this example:

```
custom_policy = {

	monarch_power = ADM

	potential = {
		is_year = 1500
	}
	allow = {
		monthly_income = 100
	}
	inflation_reduction = 0.1
	prestige = 1

	ai_will_do = {
		factor = 1
	}
}
```

The policy uses administrative points for maintenance, will not show up before year 1500, and requires at least 100 ducats of monthly income before it can be enacted. It gives 10% inflation reduction and 1.00 yearly prestige. The string “ai_will_do” determines the AI chance of enacting the policy. All vanilla policies use factor = 1 as the base.

We can also guide AI in how to use the policy most efficiently by adding factor modifiers with conditions inside ai_will_do. For the final value, all the factors will be multiplied together (so if one 0 condition is true, the AI will never pick the policy). For example:

```
custom_policy = {

	monarch_power = ADM

	potential = {
		is_year = 1500
	}
	allow = {
		monthly_income = 100
	}
	inflation_reduction = 0.1
	prestige = 1

	ai_will_do = {
		factor = 1
		modifier = {
			factor = 0
			NOT = { inflation = 5 }
		}
		modifier = {
			factor = 0
			NOT = { gold_income_percentage = 0.15 }
		}
		modifier = {
			factor = 2
			gold_income_percentage = 0.5
		}
		modifier = {
			factor = 2
			inflation = 15
		}
	}
}
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • Policies • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
