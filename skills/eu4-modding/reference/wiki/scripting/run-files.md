---
title: Run files
source: https://eu4.paradoxwikis.com/Run_files
category: scripting
description: "Explains run files (effect files), a way to test triggers and effects without restarting the game."
---

# Run files

Run files, or effect files, are a great way to test [triggers](triggers.md) and [effects](effects.md) quickly. The main benefit is that while events and decisions need to be re-read from the files by restarting the game, run files are read when they are executed. This means they can be edited while the game is still running, a very significant time saver. Do keep in mind that you have to undo any changes to the game state within the run file before running the effect again.

Run files are plain text files that can be placed into both

**Documents/Paradox Interactive/Europa Universalis IV/** and

**Documents/Paradox Interactive/Europa Universalis IV/mod/&lt;&lt;active mod folder&gt;&gt;/**

In the game, do **run &lt;&lt;filename&gt;&gt;.txt** in the console.

Their ROOT and FROM scopes are both the player country executing the file.

The game will execute everything within the run file from top to bottom, as if it were a regular [effect](effects.md) happening to the country.

The last line of the file might not get executed, so it should be left blank.

## Testing triggers

To test triggers, use them in an IF statement whose output is easy to check, for example like so:

```
   if = {
       limit = {
           # trigger to test
       }
       add_treasury = 1
   }
```

This way, you can clearly hear and see if the trigger is true. Note that if eu4 cannot read your trigger properly, it will ignore it and do the effect anyways - if you're unsure how a trigger is written, check for the opposite case (NOT) instead.

## Output variables

Variables and other data can be read in a run file as well, using the "log" command. This will appear in the game.log file, located at ```Documents/Paradox Interactive/Europa Universalis IV/logs/game.log``` Beware, this file will be filled up with miscellaneous other game events as time in the game progresses.

Example:

```
   FRA = {
       export_to_variable = { which = test value = treasury }
       log = "[This.GetName] has [This.test.GetValue] ducats"
   }
```

will result in:

```
   [effectimplementation.cpp:20387]: EVENT [1444.11.11]:France has 123 ducats
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • [Localisation](localisation.md) • [Customizable localization](customizable-localization.md) • Run files • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](scripted-function-modding.md) • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
| --- | --- |

| Map | [Map](../mechanics/map-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Random New World](../mechanics/random-new-world-modding.md) • [Trade nodes](../mechanics/trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](../assets/model-modding.md) • [Interface](../assets/interface-modding.md) • [Graphical Assets](../assets/graphical-asset-modding.md) • [Fonts](../assets/font-modding.md) • [Unit models](../assets/unit-models.md) |
| --- | --- |

| Audio | [Music](../assets/music-modding.md) • [Sound](../assets/sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • Run files |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](scripting-tutorial.md) |
| --- | --- |
