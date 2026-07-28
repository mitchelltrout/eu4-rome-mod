---
title: Checksum
source: https://eu4.paradoxwikis.com/Checksum
category: meta
description: "Explains what the EU4 checksum is and how it verifies file integrity and version compatibility between players."
---

# Checksum

A **checksum** is a means by which a computer confirms the contents of a file. If, when the computer runs the checksum test over the file, it comes to a different checksum value than what is suspected, it lets the computer know that the file is modified in some way from what is expected. (Such mismatches in a checksum could be due to corruption of the file or even computer viruses.)

In the case of EU4, Paradox uses checksums to let players know their games have been installed correctly, and also as a way to ensure players are using compatible versions when playing in multiplayer games.

## Finding the checksum

The checksum will appear in the lower left corner of the main screen next to the version number. For instance, the above screenshot shows an example of "EU4 v1.30.1.0 Austria (583f)". The version is "1.30.1". The checksum is "583f".

The checksum for all released versions can be found in the list of patches.

## Usage in installation

Players can check the checksum to ensure their games were installed correctly. If, after launching the game, a different checksum is shown compared to what is expected, the player knows that their copy of the game may be missing key components or is corrupted in some way. The player may need to reinstall the game in order to achieve the correct checksum.

## Use in multiplayer

Players using the multiplayer game features need to compare their games to make sure that all players share the same checksum. If any of the players have a different checksum, their games are incompatible and the multiplayer game cannot be started.

: *The quickest way to verify that you are both using a compatible version is to consult the “checksum,” that four letter code following the version number at the bottom left of the main screen. In the picture here, the checksum is ce94. If your opponent’s checksum matches yours, then you are ready to play. Note that a checksum of XXXX indicates you have entered single player and backed out to main menu. To resolve this, you must exit and restart the game before attempting to play multiplayer.* — EU4 Manual, page 17.

## Use in 'Ironman' mode

: *See also: Ironman*

Since 1.14, it has been possible to play a game in Ironman mode even though your checksum isn't identical to any of the official game versions' (for example, because you play the game with one or several mods that change the checksum). However, if you want to get achievements you need to not only play in Ironman mode, but also have the checksum that's the correct one for your version of the game.

## What affects the checksum?

The checksum is created by EU4 looking at certain files in its file-structure, and generating a unique key for the contents of those files. However, some files and folders are ignored by the checksum generator, which allows us to tinker with certain aspects of the game in mods, via the *mod* folder system.

Following files are used for the checksum calculation:

- **common**:
  - including sub directories
  - all .txt and .lua files
- **events**:
  - including sub directories
  - all .txt files
- **missions**:
  - including sub directories
  - all .txt files
- **decisions**
  - including sub directories
  - all .txt files
- **history**:
  - including sub directories
  - all .txt files
- **map**:
  - all .txt, .map,.csv and .bmp files
  - all .lua files in **map/random**

**[Modding](modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
| --- | --- |

| Map | [Map](../mechanics/map-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Random New World](../mechanics/random-new-world-modding.md) • [Trade nodes](../mechanics/trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](../assets/model-modding.md) • [Interface](../assets/interface-modding.md) • [Graphical Assets](../assets/graphical-asset-modding.md) • [Fonts](../assets/font-modding.md) • [Unit models](../assets/unit-models.md) |
| --- | --- |

| Audio | [Music](../assets/music-modding.md) • [Sound](../assets/sound-modding.md) |
| --- | --- |

| Other | [Console commands](console-commands.md) • Checksum • [Mod structure](mod-structure.md) • [Troubleshooting](mod-troubleshooting.md) • [Run files](../scripting/run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](save-game-editing.md) • [Scripting Tutorial](../scripting/scripting-tutorial.md) |
| --- | --- |
