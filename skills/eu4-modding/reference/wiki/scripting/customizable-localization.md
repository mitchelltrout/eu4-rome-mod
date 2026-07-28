---
title: Customizable localization
source: https://eu4.paradoxwikis.com/Customizable_localization
category: scripting
description: "Documents the customizable localization system (added in 1.20) for dynamic bracket commands in localisation text."
---

# Customizable localization

Customizable localizations were introduced in patch **1.20**. They basically allow to add [bracket commands](localisation.md) that can be used in localisations to show different text strings dynamically. They can be used everywhere, where it's possible to use default [bracket commands](localisation.md) as well (e.g. [custom tooltips](effects.md) and [custom trigger tooltips](triggers.md), [decision titles and descriptions](../mechanics/decision-modding.md), [event titles, descriptions and options](../mechanics/event-modding.md), etc.).

## Defining a custom bracket command

Custom bracket commands are defined in a file in **...\customizable_localization**.

```
defined_text = {
    name = GetIfPapalController

    text = {
        localisation_key = string_is_papal_controller
        trigger = {
            is_papal_controller = yes
        }
    }
    text = {
        localisation_key = string_is_not_papal_controller
        trigger = {
            is_papal_controller = no
        }
    }
}
```

The "name" defines the bracket command that can be used in localisations afterwards. The "text" sections define specific strings that are shown instead of the bracket command in-game, if the triggers are met. The "localisation_key" defines the string that is shown, if the triggers are met. This key needs to be localized, even if it should contain no characters; otherwise the actual key will be displayed.

### Attribute "random"

Customizable localization support the use of the attribute "random". If the custom bracket command either uses `random = yes` or it is left out, the game will randomly choose a string of which the triggers are met, if there are more possible strings than one. This means, when defining a custom bracket command this way, the triggers of the different "text" sections should exclude each other; similar to multiple *[if](effects.md)* sections, when not using the [if-else mechanic](effects.md).

If the custom bracket command uses `random = no`, the game will always choose the first string of which the triggers are met, even if there are other strings of which the triggers are met. Similar to the [if-else mechanic](effects.md), this is useful, if there are many strings, because the triggers don't need to be copied every time. It maybe is less performance hungry as well, since it probably doesn't check all triggers, but stops after one trigger is fulfilled.

```
defined_text = {
    name = GetIfPapalController
    random = no

    text = {
        localisation_key = string_is_papal_controller
        trigger = {
            is_papal_controller = yes
        }
    }
    text = {
        localisation_key = string_is_not_papal_controller
        trigger = {
            always = yes
        }
    }
}
```

### Localizing strings

The strings that are defined in the "text" sections have to be localized in a localisation file. If that is not done, the game will display the string instead. So, if one string is supposed to display nothing at all, it has to be localized as well.

```
l_english:
 string_is_papal_controller: "Papal Controller"
 string_is_not_papal_controller: "not Papal Controller"
```

If a string is supposed to display nothing, it can be localized by only using quotation marks:

```
l_english:
 string_is_papal_controller: ""
 string_is_not_papal_controller: " not"
```

## Use in localisation

Custom bracket commands are used the same way as default [bracket commands](localisation.md). Depending on the defined triggers, they support different scopes (e.g. `[From.GetIfPapalController]`, `[Root.GetIfPapalController]`). If the triggers are checked globally, for example when checking for global flags, dates, years, ages, months etc., they do not require using a scope, similar to some default [bracket commands](localisation.md) (e.g. `[GetYear]`, `[GetMonth]`).

For the example given above, this example tooltip would, depending on the situation, display either *(Name of the country) is Papal Controller* or *(Name of the country) is not Papal Controller*.

```
l_english:
 example_tooltip: "[Root.GetName] is [Root.GetIfPapalController]."
```

For the second example given in the "[Localizing strings](customizable-localization.md)" section above, it would be used like this:

```
l_english:
 example_tooltip: "[Root.GetName] is[Root.GetIfPapalController] Papal Controller."
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • [Localisation](localisation.md) • Customizable localization • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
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

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](scripting-tutorial.md) |
| --- | --- |
