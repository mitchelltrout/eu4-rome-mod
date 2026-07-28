---
title: Country creation
source: https://eu4.paradoxwikis.com/Country_creation
category: mechanics
description: "Explains how to create new countries via 3-character country tags in common/country_tags."
---

# Country creation

*This article is about creating countries by modding. For the in-game nation designer, see Nation designer.*

## Quick check-list

- Define a unique 3-character country tag
- Create a file in /Europa Universalis IV/common/countries
- Create a file in /Europa Universalis IV/history/countries
- Add localisation
- Add a flag
- Pick or create your [country idea group](idea-group-modding.md).
- Optional: Add the country to the game

## Country tag

Countries need a 3-character country tag. This is how a country is referred to in all of the game's script.

To create a tag, add a new file to /Europa Universalis IV/common/country_tags (or edit an existing file) and add something like the following:

```
BEL	= "countries/Belgium.txt"
```

where

```
countries/Belgium.txt
```

is address of the country file that will be created/edited, located in /Europa Universalis IV/common/

All country tags must be unique. A country cannot share a tag with any other country.

Country tags should start with a letter and contain at most one number.

Country tags that do not work properly and should be avoided:

`ADD`, `ADM`, `AND`, `AGE`, `ART`, `AUX`, `CAR`, `CAT`, `CAV`, `CON`, `DIP`, `HAS`, `HRE`, `INF`, `JAM`, `MIL`, `MIN`, `NOT`, `NUL`, `PRN`, `RGB`, `SUM`, `VAL`, and `VAN`.

## Country file

Create a new file in the /Europa Universalis IV/common/countries folder. Alternatively, copy the file of a very similar country, then rename and edit it.

### Graphical culture

Defines the set of graphics used for units and advisor portraits. You can find a list of graphical cultures in /Europa Universalis IV/common/graphicalculturetype.txt.

```
graphical_culture = westerngfx
```

### Color

This is the country's colour on the political map mode. It uses the rgb colour scale.

```
color = { 157  51  167 }
```

### Revolutionary colors

These colors are used in the tricolor flag when the country becomes revolutionary. It uses indexed colors (more information is at Template:Revolutionary_flag#Values)

```
revolutionary_colors = { 15  0  16 }
```

### Historical idea groups

In start dates where the country had the administrative technology to already have idea groups unlocked, this list will determine which groups are picked. This list will not affect the idea groups the AI will choose while already in a game.

```
historical_idea_groups = {
	defensive_ideas
	offensive_ideas
	religious_ideas
	economic_ideas
	diplomatic_ideas
	innovativeness_ideas
	spy_ideas
	trade_ideas
}
```

To construct the list, you'll need to look in the /Europa Universalis IV/common/ideas/00_basic_ideas.txt file, either of Vanilla or of your mod.

### Historical units

Defines which land units the country will pick when it has the corresponding level of military technology.

```
historical_units = {
	western_medieval_infantry
	western_medieval_knights
	western_men_at_arms
	swiss_landsknechten
	dutch_maurician
	austrian_tercio
	austrian_grenzer
	austrian_hussar
	austrian_white_coat
	prussian_uhlan
	austrian_jaeger
	mixed_order_infantry
	open_order_cavalry
	napoleonic_square
	napoleonic_lancers
}
```

### Monarch names

A list of names from which countries generate ruler names.

```
monarch_names = {
	"Leopold #1" = 100
}
```

The “#” after the name is for regnal numbering, e.g. if “Steve #2” is used, the next monarch named Steve will be named Steve III, assuming that the country has a government type that uses regnal numbering.

The “= [number]” section determines how likely a new monarch or heir is to get this name. A negative number denotes a female name.

### Leader names

Determines names for leaders (generals, explorers, etc.). Use quotation marks for names that include multiple words.

```
leader_names = {
	Leman
}
```

### Ship names

Determines potential names for ships.

```
ship_names = {
	"Comte de Smet de Nayer"
}
```

### Army names

Determines potential names for armies.

```
army_names = {
	"Armee von $PROVINCE$"
}
```

### Fleet names

Determines potential names for fleets.

```
fleet_names = {
	"Stadtflotte"
}
```

## Country history

Create a file in the /Europa Universalis IV/history/countries folder. Alternatively, copy, rename, and edit a similar file. The file name should be [country tag - country name], e.g. "BEL - Belgium". This file contains information about the history and default attributes of the country.

### Government

This can be any valid government type. A list of government types in the vanilla game was be found in /Europa Universalis IV/common/governments.

```
government = absolute_monarchy
```

### Mercantilism

Defines the starting mercantilism for the country.

```
mercantilism = 10
```

### Technology group

Defines the default technology group for the country. A list of technology groups can be found in /Europa Universalis IV/common/technology.txt.

```
technology_group = western
```

### Religion

Defines the default religion for the country. A list of religion can be found in /Europa Universalis IV/common/religions

```
religion = catholic
```

### Culture

This defines the default primary culture for the country

```
primary_culture = flemish
```

Accepted cultures can be added with

```
add_accepted_culture = dutch
```

These cultures can be found in /Europa Universalis IV/common/cultures

### Capital

Defines which province will be the country's default capital.

```
capital = 90	# Antwerp
```

Optionally, you can also add the following:

```
fixed_capital = 90 # Antwerp
```

A fixed capital means that moving the capital to this province costs no monarch points. The AI will also not be able to move its capital away from this province.

### History

If you intend the country to exist in any start dates, define rulers and heirs here. If the nation should change any of the attributes in above subsections, this is where it should be changed.

## Localisation

Add the localisation for your new country to one of the localisation files of your mod or create a new localisation file for this(See [localisation](../scripting/localisation.md) for important rules about the format). The filename does not matter, as long as it ends in `_l_english.yml` (or whichever language you want) and is not the same as any of the localisation files of the vanilla game or any other mod which might be active.

Define the localisation for the country's name and its adjective like so:

```
BEL: "Belgium"
BEL_ADJ: "Belgian"
BEL_ADJ2: "Belgian"
```

In some languages like English, the second adjective is superfluous. This second adjective is however important in languages like French (for example for war names).

## Flag

The flag needs to be a 128x128 pixel TGA-file with the name of the country tag. All flags are located in /Europa Universalis IV/gfx/flags.

## Setting up Country Traditions and Ideas

: 
: *Main article: [Idea group modding](idea-group-modding.md)*

## Adding the country to the game

There are four ways to implement the new country into the game.

- Using events
- By decision
- By mission
- Editing province history

### Adding countries by event, mission or decision

: 
: *Main article: [Event modding](event-modding.md)*
: 
: *Main article: [Decision modding](decision-modding.md)*

There are a variety of ways to add a country's presence by event, mission or decision. Here are two:

```
any_owned_province = { add_core = BEL }
release = BEL
```

Using this script in a decision or mission effect, or event option, when scoped to a province, set of provinces, or region, will cause the province to be owned by the new country.

```
change_tag = BEL
```

This script will change the tag of a country to the new country. This is how country formation decisions work.

### Adding countries with province history

Change the owner, controller, and cores in province history files so that they include the new country either by default or in defined start dates.

```
add_core = BEL
owner = BEL
controller = BEL
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • Countries • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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

1. There is already a localisation for the term `JAM` which would clash with this tag. It is used in /Europa Universalis IV/common/government_names/00_government_names.txt. The tag can be used fine if this conflict is removed and the vanilla localisation for `JAM` is replaced
2. The AI uses a dynamic weight system to determine its ideas. See Idea groups#AI preference more information.
