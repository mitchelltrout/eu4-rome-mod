---
title: Scripted function modding
source: https://eu4.paradoxwikis.com/Scripted_function_modding
category: scripting
description: "Explains scripted functions, which let modders disable hardcoded actions under given conditions."
---

# Scripted function modding

Scripted functions let modders disable hardcoded actions under given conditions. All scripted functions entries are fixed, you cannot add more. Many hardcoded actions furthermore have hardcoded conditions that are not listed in scripted functions, which unfortunately means that this limitation cannot be removed.

Scripted functions can have multiple "condition" blocks, which consist of a tooltip, a potential and an allow section. For scripted functions about province-level actions, ROOT is the province and FROM is the country doing the action.

Potential is the trigger for the condition to apply. If this is true, the country **cannot** do the action. Potential also defines whether the tooltip is shown.

Allow is the trigger for the condition to be ignored. If this is true, the country **can** do the action, despite the Potential trigger.

Example, a condition that restricts colonial nations to only colonize within their capital's colonial region:

```
   can_colonize_province = {
       condition = {
           tooltip = "colonial_expansion_limit_tooltip"
           potential = {
               FROM = { is_colonial_nation = yes }
           }
           allow = {
               FROM = { capital_scope = { colonial_region = ROOT } }
           }
       }
   }
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • [Localisation](localisation.md) • [Customizable localization](customizable-localization.md) • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | Scripted function • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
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
