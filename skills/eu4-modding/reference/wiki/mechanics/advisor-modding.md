---
title: Advisor modding
source: https://eu4.paradoxwikis.com/Advisor_modding
category: mechanics
description: "Explains how to add new advisor types or edit existing ones via common/advisortypes script files."
---

# Advisor modding

## Quick checklist

To add a new advisor type to the game:

- Create a .txt file in the common/advisortypes folder
- Create an entry for the new advisor type in this file
- Add name and description to the localisation.
- Add a male and female icon for the advisor.

## Adding an advisor

To edit existing advisor types, copy the /Europa Universalis IV/common/advisortypes/00_advisortypes.txt file from the vanilla game files into a mod.

To create new advisor types, instead create a new file in the `common/advisortypes/` folder of your mod.

An advisor entry look like this:

```
philosopher = {
	monarch_power = ADM
	
	# Bonus
	prestige = 1

	skill_scaled_modifier = { meritocracy = 0.5 }

        # allow_only_male = yes
        # allow_only_female = yes

	chance = {
		factor = 1
	}
	
	ai_will_do = {
		factor = 1
	}
}
```

`monarch_power` determines which power type the advisor grants and which slot they appear in.

Advisors have bonuses by default, and any country-scope modifiers can be used here, although modifiers are not required for the advisor to work.

`skill_scaled_modifier` scales the modifiers within it to advisor level. This is used for the Meritocracy government legitimacy in the base game, although you can add any country-scope modifiers.

`allow_only_male` forces an advisor type to only be male.

`allow_only_female` forces an advisor type to only be female.

### Chance

`chance = { }` is used to determine if the advisor appears in a country's court. All base advisors have a factor of 1. You can add modifiers to the chance, like so:

```
chance = {
    factor = 1
    modifier = {
        factor = 0
        owner = { tag = FRA }
    }
}
```

This would prevent this advisor from appearing for France. Any province-scope trigger will work, for country-scope triggers scope to the owner first.

### AI

`ai_will_do = { }` controls how likely the AI is to hire an advisor. This is similar to the `chance = { }` scope, but country-scope.

```
ai_will_do = {
    factor = 1
    modifier = {
        factor = 0
        tag = FRA
    }
}
```

This would prevent AI-controlled France from hiring this advisor. Any country-scope trigger will work.

## Localisation

: 
: *Main article: [Localisation](../scripting/localisation.md)*

New advisors should have localised names and descriptions. Localisation for advisors should be formatted as follows:

```
 philosopher:0 "Philosopher"
 philosopher_desc:0 "An advisor dedicated to the study of the fundamental nature of knowledge, reality and existence."
```

## Portraits

Graphical assets such as advisor portraits must be registered in a `.gfx` file. To do this, create a `.gfx` file in your mod, and follow the format below for each new advisor:

```
spriteType = {
    name = "GFX_advisor_<advisor>"
    texturefile = "gfx//interface//advisors//<advisor_icon_name>.dds"
    noOfFrames = 1
    norefcount = yes
    effectFile = "gfx/FX/buttonstate.lua"
    loadType = "INGAME"
}
```

You can add graphical culture-specific versions of portraits by prefixing the graphical culture before the advisor part of the name. For example:

```
spriteType = {
    name = "GFX_advisor_asiangfx_philosopher"
    texturefile = "gfx//interface//advisors//asian_philosopher.dds"
    # ...
}
```

Additionally, you can create culture group-specific versions by prefixing the culture group before the advisor part of the name. For example:

```
spriteType = {
    name = "GFX_advisor_iranian_philosopher"
    texturefile = "gfx//interface//advisors//persian_philosopher.dds"
    # ...
```

All advisors also have female portraits, which are defined like so:

```
spriteType = {
    name = "GFX_advisor_asiangfx_philosopher_female"
    texturefile = "gfx//interface//advisors//asian_philosopher_female.dds"
    # ...
}
```

## Portrait icons

The portrait icon assets themselves should be placed in `mod_name/gfx/interface/advisors/` for consistency. The icons are 77 by 77 pixels in the .dds format format.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • Advisors • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
