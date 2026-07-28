---
title: Institutions modding
source: https://eu4.paradoxwikis.com/Institutions_modding
category: mechanics
description: "Explains how institutions are scripted and how to add their interface icon files under gfx/interface/institutions."
---

# Institutions modding

## Institution file

```
#
# remember to add graphics for relevant ones when you add to this
#
# if a modifier is scaled, its multiplied with development in the province.


# any_friendly_coast_border_province is a special scope made for institution spread.
# It checks for adjacent provinces or provinces one seazone away.
# Friendly is defined as at positive relations or owned by the same country that owns the province.
<institution> = {
	bonus = {
		<effects>
	}
	
	historical_start_date = <year.month.day> #Not needed if the institution exists before 1444.11.1
	historical_start_province = <province id> #Not needed if the institution exists before 1444.11.1
	
	history = { #Determines which countries have the institution at start
		<triggers>
	}
	
	can_start = {
		<triggers>
	}

	start_chance = <float> #In 100 for when a province can_start
	on_start = <event id> #This activates an event when the institution begins

	can_embrace = { #Base institutions only use 'always = yes' trigger
		<triggers>
	}

	embracement_speed = {
		modifier = {
			factor = <float>
			scale = <bool> #yes/no
			potential = {
				<triggers>
			}
			custom_trigger_tooltip = {
				tooltip = <key>
				any_friendly_coast_border_province = {
					feudalism = <float>
				}
			}
			custom_trigger_tooltip = {
				tooltip = <key>
				is_owned_by_trade_company = <bool>
				<trigger>
			}
		}
	}
	
	ai_will_do = { #Cost of embracing institution must be < (factor * last month's regular income) & higher if loans are needed.
		factor = <float>
		
		modifier = {
			factor = <float>
			<triggers>
		}
	}
}
```

**Note:** The embracement speed modifiers are the yearly amount, but the game displays the monthly amount which is 1/12 of the amount specified in this file.

## GFX

The icons for each institution can be found here: /Europa Universalis IV/gfx/interface/institutions/*.dds. '*' represents the name of institution

- Each icon is 48 x 48

The tab icon shown in the institutions page begin with /Europa Universalis IV/gfx/interface/institutions/institution_tab_*.dds and contain a normal and selected icon in the .dds

- The normal icon is 74 x 67
- The selected icon is 74 x 82
- Both icons fill a 148 x 82 space
- The .dds file is split into 2 frames

The technology tab icons page begin with /Europa Universalis IV/gfx/interface/institutions/tech_institution_*.dds and contain 5 frames, each a different color.

- Color pattern go left to right as default, grayscaled, yellow, green, red
- Each icon is 40 x 40
- All 5 icons fill a 200 x 40 space

The /Europa Universalis IV/interface/countrytechnologyview.gfx must be edited if new institutions are added this way.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • Institutions • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
