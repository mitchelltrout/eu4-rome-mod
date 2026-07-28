---
title: Trade company modding
source: https://eu4.paradoxwikis.com/Trade_company_modding
category: mechanics
description: "Explains how to define a trade company in common/trade_companies."
---

# Trade company modding

This page is an explanation of how to mod a trade company. The relevant folder is /Europa Universalis IV/common/trade_companies. In the vanilla game, this folder only contains one file 00_trade_companies.txt. This is the file that must be edited when modifying existing trade companies, unless the mod replaces the trade companies path (or the entire common path). In that case or if you are adding entirely new trade companies, one or more new file(s) with any name can be created in the trade companies folder.

## Trade company code

A trade company is defined on the following model

```
trade_company_west_africa = {
	color = { 50 0 200 }
	provinces = {
		1164 1165 1166 1096 1793 2241 1466 1097 1098 1118 1119 1151 1163 2242 1168 1306 4078 4079 4080 
		1111 1126 1139 1141 2257 2258 1147 2289 2290 2294 1112 1113 1116 2239 1114 1117 2238 1167 1171
		1172 1174
	}
	names = {
		name = "TRADE_COMPANY_WEST_AFRICA_Root_Culture_GetName"
	}
	names = {
		name = "TRADE_COMPANY_WEST_AFRICA_Africa_Trade_Company"
	}
}
```

### Name

Each trade company needs a unique name, which begin the entry.

```
trade_company_west_africa = {
}
```

### Color

The color line determines the charter in Colonial and Trade Regions map mode.

```
	color = { 50 0 200 }
```

### Provinces

The provinces section should include all the provinces you want to see included in that trade company.

A province can only be part of one trade company, or it'll cause a game crash.

Note that, in Vanilla, trade companies match trade nodes.

```
	provinces = {
		1164 1165 1166 1096 1793 2241 1466 1097 1098 1118 1119 1151 1163 2242 1168 1306 4078 4079 4080 
		1111 1126 1139 1141 2257 2258 1147 2289 2290 2294 1112 1113 1116 2239 1114 1117 2238 1167 1171
		1172 1174
	}
```

### Trade Company names

These names work like any other localisation strings, but it is useful to follow existing naming conventions.

```
	names = {
		name = "TRADE_COMPANY_WEST_AFRICA_Root_Culture_GetName"
	}
```

## Localisations

Localisation is handled in the same way as any other localisation string. For example:

```
 trade_company_west_africa:0 "West Africa Charter"
 TRADE_COMPANY_WEST_AFRICA_Root_GetName:0 "[Root.GetAdjective] West Africa Company"
 TRADE_COMPANY_WEST_AFRICA_Africa_Trade_Company:0 "West Africa Trade Company"
```

In the above examples, [Root.GetAdjective] will find the national adjective of the company's overlord (English, British, French etc.) and use that as the first word in the name.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • Trade companies • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
