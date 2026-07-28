---
title: Ruler Personality modding
source: https://eu4.paradoxwikis.com/Ruler_Personality_modding
category: mechanics
description: "Explains how to add or edit ruler personalities in common/ruler_personalities."
---

# Ruler Personality modding

## Description

To edit existing personalities, copy the /Europa Universalis IV/common/ruler_personalities/00_core.txt file from the vanilla game files into a mod.

To create new personalities, instead create a new file in the `common/ruler_personalities/` folder of your mod.

Every ruler personality contains:

- Name
- Ruler allow
- Consort allow
- Heir allow
- Allow
- Chance
- Custom AI Explanation (optional)
- Modifiers

```
humane_personality = {
	ruler_allow = {
		allow = {
			NOT = { ruler_has_personality = petty_personality }
		}
	
		chance = {
			modifier = {
				factor = 0.75
				DIP = 6
			}
			modifier = {
				factor = 0.75
				ADM = 6
			}
			modifier = {
				factor = 0.75
				MIL = 6
			}
		}
	}

	heir_allow = {
		allow = {
			NOT = { heir_has_personality = petty_personality }
		}
	
		chance = {
			modifier = {
				factor = 0.75
				heir_dip = 6
			}
			modifier = {
				factor = 0.75
				heir_adm = 6
			}
			modifier = {
				factor = 0.75
				heir_mil = 6
			}
		}
	}
	
	consort_allow = {
		allow = {
			NOT = { consort_has_personality = petty_personality }
		}

		chance = {
			modifier = {
				factor = 0.75
				consort_dip = 6
			}
			modifier = {
				factor = 0.75
				consort_adm = 6
			}
			modifier = {
				factor = 0.75
				consort_mil = 6
			}
		}
	}

	allow = {
		has_dlc = "Mandate of Heaven"
		has_reform = celestial_empire
	}

	chance = {
		modifier = {
			factor = -0.33
			NOT = {
				meritocracy = 50
			}
		}
		modifier = {
			factor = 0.5
			meritocracy = 90
		}
	}

	fair_fights = yes
	gift_chance = 30
	alliance_acceptance = 5

	imperial_mandate = 0.05
	nation_designer_cost = 2
}
```

This is the Humane personality from the vanilla game files.

## Name

The name must be unique.

## Ruler allow

The ruler is able to generate this trait if the condition here evaluates to true. This evaluates in a COUNTRY scope.

## Consort allow

The consort is able to generate this trait if the condition here evaluates to true. This evaluates in a COUNTRY scope.

## Heir allow

The heir is able to generate this trait if the condition here evaluates to true. This evaluates in a COUNTRY scope.

## Chance

Inside each of the _allow clauses, and also inside the personality trait itself are the factor modifiers. The default weight of each trait is 1. Each modifier factor that is applicable is then added together, and this is multiplied by the base factor. If this is 0 or less, the trait cannot be selected.

## Modifiers

These are the actual modifiers that apply to the country when the ruler has this trait. Heir and Consort traits will only apply if they become the ruler.

## Custom AI Explanation

This property is present in most of the vanilla game traits, with localisation to explain how this trait will impact the AI behaviour.

## Localisation

The values you need to localise are the following:

- humane_personality
- desc_humane_personality
- humane_personality_die_desc

What do these values change?

- The first two will show when hovering over the personality trait.
- The third will show in the event when the ruler dies.

Of course these values will change to fit your needs.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • Personalities • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
