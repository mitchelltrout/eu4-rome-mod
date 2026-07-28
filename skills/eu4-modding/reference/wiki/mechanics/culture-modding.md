---
title: Culture modding
source: https://eu4.paradoxwikis.com/Culture_modding
category: mechanics
description: "Explains how to define cultures and culture groups, including name lists and grouping requirements."
---

# Culture modding

Culture (or culture group) must contain the following:

- a unique name
- male_names
- female_names
- dynasty_names

A culture entry can contain :

- a primary tag

The strings male_names and female_names determine the name databases of custom nations. Pre-existing countries get their names from common/countries files. The string dynasty_names determines the dynasty name databases of ALL countries, not just those created with the Nation Designer, and the advisor/general surnames of custom nations.

## Adding a culture group containing one culture

One must place any culture inside a culture group, otherwise the game will not recognise it. For example, let’s presume we were about to create a new culture group with one culture inside it. The code would look like this:

```
custom_culture_group = {
	custom_culture = {
		primary = TAG
		male_names = {
			MaleName1 MaleName2 MaleName3
			"Male Name 1" "Male Name 2" "Male Name 3"
		}
		female_names = {
			FemaleName1 FemaleName2 FemaleName3
			"Female Name 1" "Female Name 2" "Female Name 3"
		}
		dynasty_names = {
			DynastyName1 DynastyName2 DynastyName3
			"Dynasty Name 1" "Dynasty Name 2" "Dynasty Name 3"
		}	
	}
}
```

In this case, the culture would have six possible male names, female names and dynasty names. Male names are “MaleName1”, “MaleName2”, “MaleName3”, “Male Name 1”, “Male Name 2” and “Male Name 3”, female and dynasty names follow the same pattern. As you can see, the names can be left un-quoted unless they contain a space.

Each culture can have a tag set as a primary. TAG should be replaced by the three letter tag of the nation that should keep uncontested cores indefinitely (the line in the example should be commented out if no primary).

If the culture group has only one culture or if all the cultures of the culture group should have same names, the name entries can be left within the culture group, like following:

```
custom_culture_group = {
	custom_culture = {
		primary = TAG		
	}
	male_names = {
		MaleName1 MaleName2 MaleName3
		"Male Name 1" "Male Name 2" "Male Name 3"
	}
	female_names = {
		FemaleName1 FemaleName2 FemaleName3
		"Female Name 1" "Female Name 2" "Female Name 3"
	}
	dynasty_names = {
		DynastyName1 DynastyName2 DynastyName3
		"Dynasty Name 1" "Dynasty Name 2" "Dynasty Name 3"
	}
}
```

## Adding a culture group containing several cultures

Several cultures can be placed inside a culture group. The procedure is much like with one culture:

```
custom_culture_group = {
	custom_culture_1 = {
		male_names = {
			MaleName1 MaleName2 MaleName3
			"Male Name 1" "Male Name 2" "Male Name 3"
		}
		female_names = {
			FemaleName1 FemaleName2 FemaleName3
			"Female Name 1" "Female Name 2" "Female Name 3"
		}
		dynasty_names = {
			DynastyName1 DynastyName2 DynastyName3
			"Dynasty Name 1" "Dynasty Name 2" "Dynasty Name 3"
		}
	}
	custom_culture_2 = {
		male_names = {
			MaleName4 MaleName5 MaleName6
			"Male Name 4" "Male Name 5" "Male Name 6"
		}
		female_names = {
			FemaleName4 FemaleName5 FemaleName6
			"Female Name 4" "Female Name 5" "Female Name 6"
		}
		dynasty_names = {
			DynastyName4 DynastyName5 DynastyName6
			"Dynasty Name 4" "Dynasty Name 5" "Dynasty Name 6"
		}
	}
	custom_culture_3 = {
		male_names = {
			MaleName4 MaleName5 MaleName6
			"Male Name 4" "Male Name 5" "Male Name 6"
		}
		female_names = {
			FemaleName4 FemaleName5 FemaleName6
			"Female Name 4" "Female Name 5" "Female Name 6"
		}
		dynasty_names = {
			DynastyName4 DynastyName5 DynastyName6
			"Dynasty Name 4" "Dynasty Name 5" "Dynasty Name 6"
		}
	}
}
```

Now, one may wonder why custom_culture_2 and custom_culture_3 were given the same entries on names, even though the culture group can also be used for adding names. The answer is because the names are read from both inside the cultures themselves, and the culture group. If the names were put directly under the culture group, custom_culture_1 would have also received them in its name pool. This is good to keep in mind if you are adding a culture inside an already existing culture group.

## Naming cultures

To name your new custom culture and culture group (if you made one), write the string name of your culture in a localisation file, then the name you want it to have in-game. For example:

```
l_english:
 custom_culture_group:0 "Custom Culture Group"
 custom_culture_1:0 "Custom Culture 1"
 custom_culture_2:0 "Custom Culture 2"
 custom_culture_3:0 "Custom Culture 3"
```

## Modifying existing cultures

To modify an existing culture, simply add/remove names to/from your culture of choice, and you are done. Remember that names with space must be inside quotations.

Another point to keep in mind that deleting a culture for a culture group (instead of moving it), the history files and/or save games will need to be edited accordingly, or it'll appear as "no culture" in game.

Banners are enabled via the 00_culture.txt file. Look at manchu_new for a example

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • Culture • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
