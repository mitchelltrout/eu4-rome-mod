---
title: Faction modding
source: https://eu4.paradoxwikis.com/Faction_modding
category: mechanics
description: "Explains how to create and edit factions in common/factions."
---

# Faction modding

This article is about creating and editing factions.

## Modding Factions

All vanilla factions are found in /Europa Universalis IV/common/factions/00_factions.txt. You can add to this file or create your own.

### Adding a Faction

To add a new faction, follow this format:

```
<faction> = {
    monarch_power = <type> # Monarch power consumed when manually raising influence
    
    # Determines faction visibility in interface. always = yes is default.
    <triggers>
    
    # optional, changes the faction's title and description strings when the trigger is met
    triggered_faction_name = {
        name = <new faction name>
        
        trigger = {
            <triggers>
        }
    }
    
    # Modifiers to apply when in power
    modifier = {
        <country modifiers>
    }
}
```

### Using a Faction

To add a faction to a country, the faction needs to be added to a government type. To do this, add the following line to a government in /Europa Universalis IV/common/governments/00_governments.txt

```
faction = <faction>
```

Additionally, you can enable and disable factions in script (i.e. events) using the following effects:

```
add_faction = <faction>
remove_faction = <faction>
```

### Faction Influence

The country-scope modifiers for faction influence are created dynamically. They follow this format:

```
<faction>_influence
```

For example, to add 0.25 monthly influence to a hypothetical "faction_tigers" faction, one would use the following:

```
faction_tigers_influence = 0.25
```

This can be used anywhere you would use a country modifier. You can also find them at common/static_modifiers.

You can use the `add_faction_influence` effect to add influence immediately.

```
add_faction_influence = {
    faction = faction_tigers
    influence = 10
}
```

### Localisation

The following localisation is used when dealing with factions:

```
 <faction>:0 "Faction name"
 <faction>_influence:0 "Faction Influence"
 <faction>_FACTION_DESC:0 "Faction description"
```

### Interface

Each new faction requires a graphical definition for its icon and background. They follow this format:

```
spriteTypes = {
    spriteType = {
        name = "GFX_faction_bg_<faction>"	
        texturefile = "gfx//interface//faction_blue_frame.tga"
        transparencecheck = yes
    }
    spriteType = {
        name = "GFX_faction_<faction>"	
        texturefile = "gfx//interface//<faction icon>.dds"
    }
}
```

You want the icon itself to be between 90 by 90 pixels to 110 by 110 pixels, depending on the style.

You can add a custom modifier icon for the `<faction>_influence` modifier by placing an icon called `<faction>_influence.dds` within /Europa Universalis IV/gfx/interface/EU4_ideas/. These do not require an graphical definition.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • Factions • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
