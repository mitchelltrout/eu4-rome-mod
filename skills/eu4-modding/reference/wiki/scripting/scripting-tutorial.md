---
title: Scripting Tutorial
source: https://eu4.paradoxwikis.com/Scripting_Tutorial
category: scripting
description: "EU4 scripting can be intimidating for newcomers, regardless of previous programming experience."
---

# Scripting Tutorial

EU4 scripting can be intimidating for newcomers, regardless of previous programming experience. This guide will attempt to explain some of the idiosyncrasies of EU4 scripting, and give a general overview of how its different components fit together.

## The Scripting Model

To begin to understand EU4 scripting we should first break it down into its most basic components, and show how they relate to and interact with each other.

### The Game State

The Game State is an abstract concept that isn't actually part of EU4 scripting, but it's still helpful as it allows us to understand how the other components interact with each other. The Game State is basically how it sounds; the entire state of the game at a given moment. It encompasses all the values and variables attached to every country, province, trade node, and more. The Game State will tell you the primary culture of a given country, or even if that country exists at all. It can tell you how much treasury a country has, what the base production of a province is, or how many units of cavalry are in that province.

### Scopes

: 
: *Main article: [Scopes](scopes.md)*

Scopes are the context within which you can interact with the Game State. They are how you select what you are interacting with in that portion of code, whether that is a single country, a province, a region, or more. Scopes also determine which effects and triggers (covered in the next section) you can use, as some are only valid when used in a province scope, others are only valid when used in a country scope, and others still can be used in either province or country scopes.

### Effects

: 
: *Main article: [Effects](effects.md)*

Effects are used to immediately make instant changes to the Game State. They are the primary way that you do things to the game in EU4 scripting. With effects, you can add to a country's treasury, change its religion or primary culture, or have one country completely take control of another country's provinces.

### Triggers

: 
: *Main article: [Triggers](triggers.md)*

Triggers are ways of getting info from the Game State about the conditions of the current scope. They let you check if a country is a certain religion, if they have an ally, or if a province has a certain amount of base manpower. Triggers can be used to further refine a set of scopes down to exactly what you want, or they can be used within a single scope to determine whether certain effects should be applied or not, or whether a decision is visible or not.

### Modifiers

: 
: *Main article: [Modifier list](modifier-list.md)*

Modifiers are similar to Effects in that they alter the Game State, but they differ because Modifiers apply continuous effects to the Game State, while an Effect makes a one-off change instead. Modifiers are how you increase a country's tax income by a percentage (or fixed) amount, how you increase the number of available merchants, or how you increase the siege defensiveness of a province. Modifiers are applied to a scope directly by an effect, or by being coded into some other mechanic (like the modifiers a country gets from its religion). They can last for a fixed duration, for the life of a ruler, or for the rest of the game (unless programmatically removed).

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • [Localisation](localisation.md) • [Customizable localization](customizable-localization.md) • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](scripted-function-modding.md) • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
| --- | --- |

| Map | [Map](../mechanics/map-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Random New World](../mechanics/random-new-world-modding.md) • [Trade nodes](../mechanics/trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](../assets/model-modding.md) • [Interface](../assets/interface-modding.md) • [Graphical Assets](../assets/graphical-asset-modding.md) • [Fonts](../assets/font-modding.md) • [Unit models](../assets/unit-models.md) |
| --- | --- |

| Audio | [Music](../assets/music-modding.md) • [Sound](../assets/sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • [Run files](run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • Scripting Tutorial |
| --- | --- |
