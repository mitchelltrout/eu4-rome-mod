---
title: Modifier modding
source: https://eu4.paradoxwikis.com/Modifier_modding
category: mechanics
description: "Explains the different types of modifiers and how static modifiers are scripted."
---

# Modifier modding

: *For an explanation of the game mechanic, see Modifiers. For a comprehensive list of modifiers, see [Modifier list](../scripting/modifier-list.md).*

There are several types of **modifier**, which are modded in different ways.

## Static modifiers

Static modifiers are applied to a country or province when a specific event occurs. These events are internally coded, meaning new static modifiers cannot be added, only the modifiers they apply can be changed.

Static modifiers can be found in /Europa Universalis IV/common/static_modifiers/*.txt.

An example of a static modifier for a country would be the following, which scales with the country's current absolutism value.

```
absolutism = {
	administrative_efficiency = 0.4
	discipline = 0.05
	core_decay_on_your_own = -0.5
}
```

## Timed modifiers

Timed modifiers are applied to a subject when specific actions are taken towards them. These actions are internally coded, meaning new timed modifiers cannot be added, only the attributes they use can be changed.

Timed modifiers can be found in /Europa Universalis IV/common/timed_modifiers/*.txt. An example of a timed modifier:

```
place_relative_on_throne_not_regency = {
	liberty_desire = {
		value = 25
		yearly_decay = 1
	}
}
```

## Opinion modifiers

Opinion modifiers are used to define opinion changes, i.e. how much opinion changes, for how long, and to what max. They are either applied internally, or added with an effect such as *add_opinion*.

Opinion modifiers are found in /Europa Universalis IV/common/opinion_modifiers/*.txt.

This is the format of an opinion modifier:

```
<name> = {
    opinion = <int>                 # Opinion change. Can be negative. Do not make 0: the game won't apply it.
    min = <int>                     # Optional. The maximum negative change this modifier can apply. 
    max = <int>                     # Optional. The maximum positive change this modifier can apply. 
    max_vassal = <int>              # Optional. The maximum positive change this modifier can apply to the receving vassal.
    max_in_other_direction = <int>  # Optional. The maximum positive change this modifier can apply to the sending country.
    
    yearly_decay = <int>            # Optional. The rate at which the opinion change is lost per year. Can be negative.
    months = <int>                  # Optional. The number of months until this modifier automatically expires.
}
```

The *name* attribute should be localized.

## Event modifiers

Event modifiers are the most widely used modifiers, and are used to apply modifiers to a country or province. Typically event modifiers are added via an effect, such as *add_country_modifier* or *add_province_modifier*, see the [effects](../scripting/effects.md) page for all the possible effects.

Event modifiers are found in /Europa Universalis IV/common/event_modifiers/*.txt.

An example of an event modifier:

```
the_proper_old_ways = {
	raze_power_gain = 0.20
	land_morale = 0.1
	global_trade_goods_size_modifier = -0.25
}
```

The *name* attribute should be localized.

By default an event modifier's icon will use the first modifier used within itself. However, you can use the *picture* attribute to specify a specific icon.

An example of an event modifier with *picture*:

```
important_natural_harbor = {
	province_trade_power_value = 10
	naval_forcelimit = 1
	local_development_cost = -0.05
	local_sailors_modifier = 0.25
	picture = "province_trade_power_value"
}
```

You can also add description.

```
 desc_<name>: "Description"
```

The possible icons are stored in the /Europa Universalis IV/gfx/interface/ideas_EU4 folder.

## Trade modifiers

Trade modifiers are modifiers that alter the trade power of a country within a specific trade node. They are added with the *add_trade_modifier* effect when within a trade node province scope. See the [effects](../scripting/effects.md) page for all the details regarding *add_trade_modifier*.

An example of an trade modifier being added:

```
random_active_trade_node = {
         limit = {
                 continent = asia
                 NOT = {
                         has_trade_modifier = {
                                 who = ROOT
                                 name = merchant_recalled
                         }
                 }
         }
         add_trade_modifier = {
                 who = root
                 duration = 3650
                 power = -10
                 key = merchant_recalled
         }
}
```

The *key* attribute should be localized.

## Triggered modifiers

Triggered modifiers are dynamic modifiers that apply when set trigger values are met by a country or province.

Triggered modifiers are found in /Europa Universalis IV/common/triggered_modifiers/*.txt.

This is the format of a triggered modifier:

```
<name> = {
    # Whether the triggered modifier is visible in the Triggered Modifiers window
    potential = {
        <triggers>
    }
    
    # Whether the triggered modifier is active
    trigger = {
        <triggers>
    }
    
    # The modifier to apply when the triggered modifier is active
    <modifiers>
}
```

The *name* attribute should be localized.

**Note:** usage of triggered modifiers is discouraged unless essential. Due to the nature of triggered modifiers, they evaluate for every country on every monthly tick. This means if too many triggered modifiers are added, you will introduce performance loss.

## Province triggered modifiers

Province triggered modifiers are dynamic modifiers that operate directly with provinces. They **must** be applied with *add_province_triggered_modifier* to work. See the [effects](../scripting/effects.md) page for all the details regarding *add_province_triggered_modifier*.

Province triggered modifiers are found in /Europa Universalis IV/common/province_triggered_modifiers/*.txt.

This is the format for province triggered modifiers:

```
<name> = {
    # Whether the triggered modifier is visible in the Province view window
    potential = {
        <triggers>
    }

    # Whether the triggered modifier is active
    trigger = {
        <triggers>
    }

    # The modifier to apply when the triggered modifier is active
    <modifiers>
    
    # Province scope
    # Effects to execute when the triggered modifiers switches to active
    on_activation = {
    
    }
    
    # Effects to execute when the triggered modifiers switches to inactive
    on_deactivation = {
    
    } 
}
```

The *name* attribute should be localized.

You can also make the triggered modifier hidden from the province view (even while active) by adding

```
hidden = yes
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • Modifiers • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
