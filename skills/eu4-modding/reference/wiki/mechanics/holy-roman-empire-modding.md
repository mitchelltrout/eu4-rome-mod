---
title: Holy Roman Empire modding
source: https://eu4.paradoxwikis.com/Holy_Roman_Empire_modding
category: mechanics
description: "Explains the Holy Roman Empire mechanic and the files used to implement it, including how provinces join."
---

# Holy Roman Empire modding

The Holy Roman Empire is a unique mechanic which uses a large range of files to implement. There may only be one Holy Roman Empire in a game, though use of localisation files can disguise it as something else.

## Adding/Removing provinces in the empire

Provinces can be set as part of the HRE by navigating to /Europa Universalis IV/history/provinces and opening the respective country file. To add the province to the Empire, it the history file should contain the line:

```
hre = yes
```

If you want a province to be added to the HRE only on certain bookmarks, you can start with

```
hre = no
```

and then add a date for the province to be added to the empire, for example:

```
1464.1.1 = { hre = yes }
```

## Setting electors

To set a country as an elector, navigate to /Europa Universalis IV/history/countries, go to the respective country and add the line:

```
elector = yes
```

You can make this status only appear on certain bookmark by setting a date, for example:

```
1701.1.18 = { elector = yes }
```

The number of electors is found in the /Europa Universalis IV/common/defines file, and has the initial value:

```
DESIRED_NUM_OF_ELECTORS = 7
MAX_NUM_OF_ELECTORS = 8
```

The first number represents a soft limit on the number of electors in the game; if the game already has seven electors, no more will be added. The second number represents a hard limit on the number of electors.

You can increase the soft limit with the command

```
max_electors = 1
```

This is used by the imperial reform 'Embrace Rechenschaft Measures'. You cannot increase this soft limit past the hard limit.

## Setting the emperor

The emperor is defined in the /Europa Universalis IV/history/diplomacy/hre file. For example, the code

```
1437.12.9 = { emperor = HAB }
```

defines HAB (Austria) as the Emperor after the 9th of December 1437.

## Religion

The Holy Roman Empire's default religion is defined in the /Europa Universalis IV/common/religions/00_religion file. The default religion should have the line:

```
hre_religion = yes
```

By default this is the Catholic faith. The religion considered the main heresy (which can produce league wars) should have the line:

```
hre_heretic_religion = yes
```

By default this is the Protestant faith.

## Imperial reforms

Imperial reforms can be found in the /Europa Universalis IV/common/imperial_reforms folder. Use the 00_hre_emperor file if you are modding for the Emperor expansion, or just 00_hre otherwise.

An example reform is as follows:

```
emperor_reichsregiment = {
 empire = hre
  potential = {
   has_dlc = "Emperor"
  }
  province = {
   local_unrest = -2
  }
 emperor = {
  diplomatic_reputation = 1
  diplomats = 1
 }
 required_reform = emperor_reichsreform
 gui_container = mainline
}
```

Mandatory elements include:

- A unique name for the reform (in this case, emperor_reichsregiment)

- The definition of "empire = hre", distinguishing it from a Chinese Empire reform

- For reforms added based on the Emperor expansion's mechanics, they must also define the "gui_container". Options are "mainline" (the first seven reforms by default), "left_branch" (decentralisation by default) and "right_branch" (centralisation by default).

Two other key elements include:

```
required_reform = 
```

This defines what previous imperial reform must be unlocked prior to this one.

```
disabled_by = 
```

This defines which imperial reform, if implemented, prevents this reform from being used. This is used in the main game to prevent an Emperor from unlocking both the Centralisation and Decentralisation routes.

### Scopes

Scopes are used within imperial reforms to assign modifiers to the countries of the Empire. They're used to limit certain reform modifiers to specific countries within the Empire:

- **province** - Affects all Empire provinces.

- **all** - Affects all Empire member states.
- **member** - Affects all Empire member states barring the Emperor.

- **elector** - Affects all Electors.

- **elector_per_prince** - Affects all electors. The effect is multiplied by the number of member states of the HRE.

- **emperor** - Affects only the Emperor.

- **emperor_per_prince** - Affects only the emperor. The effect is multiplied by the number of member states of the HRE.

- **on_effect** - Scoped effects are activated immediately when the reform is passed. For example, you can call an event to activate.

- **off_effect** - Scoped effects are activated immediately if the reform is repealed.

### Localisation

The name of imperial reforms are localised as NAME_title and NAME_desc. For example:

```
emperor_reichsreform_title:0 "Call for Reichsreform"
emperor_reichsreform_desc:0 "Reform the Empire to a more centralized model."
```

### Reform Images

Images for imperial reforms can be found in the /Europa Universalis IV/gfx/interface/imperial_diet_reforms folder. They are in .dds format and have a size of 52 x 40 pixels.

To make these sprites work in-game, they must be defined in the /Europa Universalis IV/interface folder in a gfx file. An example of an existing sprite in the /Europa Universalis IV/interface/hre.gfx file is as follows:

```
spriteTypes = { 
 spriteType = {
  name = "GFX_emperor_reichsreform"
  texturefile = "gfx/interface/imperial_diet_reforms/call_for_reichsreform.dds"
  loadType = "INGAME"
 }
}
```

## Imperial incidents

The code name of imperial incidents **must** be **lowercase** only, in order for the set_imperial_incident effect to work with it.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • Holy Roman Empire • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
