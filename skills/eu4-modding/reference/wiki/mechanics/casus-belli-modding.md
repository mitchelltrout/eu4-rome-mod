---
title: Casus belli modding
source: https://eu4.paradoxwikis.com/Casus_belli_modding
category: mechanics
description: "Explains how casus belli are structured and scripted, including prerequisites and triggered-only CBs."
---

# Casus belli modding

## Description

Every casus belli is made of:

- Prerequisites
- War goal
- Duration
- The way how CB is gained
- Is it possible to be given to subject
- Name

```
cb_restore_personal_union = {
	valid_for_subject = no

	is_triggered_only = yes
	months = 240

	prerequisites = {
		OR = {
			government = monarchy
			government = dutch_republic
		}
		is_revolution_target = no
		FROM = {
			government = monarchy
			is_subject = no
		}
	}

	war_goal = take_capital_personal_union
}
```

It is how the standard CB looks like.

## Prerequisites

Prerequisites are special requirements, needed to obtain specific CB.

- No prerequsities

If CB does not require anything to be fired, then do not add "prerequisites = {" line. However, if no prerequisites are implemented, CB has to have is_triggered_only = yes, otherwise CB will never be launched.

```
cb_change_government = {
         valid_for_subject = no
         is_triggered_only = yes
         months = 120
         war_goal = war_goal_change_government	
}
```

- Types of prerequsities

Possible requirements for CB are listed in [Triggers](../scripting/triggers.md). The way of scripting these is similar in scripting requirements in events. Also DLC can be added as prerequisite.

Example:

```
prerequisites = {
       culture_group = east_asian 
       is_subject = no
}
```

It means CB will only be possible if country is not subject, and has East Asian culture.

## War goal

War goals are the goals of war, as the name says. They are listed in /common/wargoal_types. The player can choose one of them, or create a new one, but wargoal has to be written in wargoal_types files, otherwise your CB will not work.

In CB:

```
war_goal = war_goal_change_government
```

In wargoal_types:

```
war_goal_change_government = {
        type = take_capital
        badboy_factor = 0.75
        prestige_factor = 1
        peace_cost_factor = 1.0	
        allowed_provinces = {
                OR = {
                        is_core = ROOT
                        is_claim = ROOT
                        any_neighbor_province = {
                                owned_by = ROOT
                        }
                }
        }
        po_change_government = yes
        po_demand_provinces = yes
        war_name = CHANGE_GOVERNMENT_WAR_NAME
}
```

### The structure of war goal

- Type - what is a main target in a war.
- Factors - 1 is standard value of each factor. 0.5 means half as much, 2 twice as much.
- Allowed provinces
- `allowed_provinces_are_eligible = yes` (optional): including this means that you can't take provinces outside of the allowed ones
- `deny_annex = yes` (optional): ???
- Allowed peace offers
- Name of war

## Localisation

The values you need to localise are the following:

- cb_restore_personal_union
- cb_restore_personal_union_desc

If you have chosen to create a new war goal, then the following lines need to be localised:

- take_capital_personal_union
- take_capital_personal_union_desc
- UNION_WAR_NAME

What do these values change?

- The first two will show up when declaring the war.
- The next two will show up when hovering over the war goal in the war screen.
- The last one will be the war name. For example, "1st English-French Colonial War"
  - This war name localization requires $ORDER$ so that multiple wars with the same war goal will have different names, e.g. UNION_WAR_NAME: "$ORDER$ English-French Colonial War"

Of course these values will change to fit your needs.

## List of peace options

The following hardcoded peace options can be used in the appropriate sections of the the cb and wargoals. In addition, custom peace treaties can be added via [Peace treaty modding](peace-treaty-modding.md).

```
po_become_protectorate
po_become_tributary_state
po_become_vassal
po_change_government
po_change_hre_religion
po_change_religion
po_concede_colonial_region
po_concede_defeat
po_demand_provinces
po_dismantle_forts
po_dismantle_revolution
po_end_rivalry
po_enforce_fleet_basing_rights
po_enforce_military_access
po_enforce_rebel_demands
po_force_migration
po_force_out_colonizers
po_form_personal_union
po_give_up_claim
po_gold
po_guaranteed_join_empire
po_humiliate
po_humiliate_rival
po_independence
po_join_empire
po_nodemand
po_pillage_capital_state
po_release_annexed
po_release_vassals
po_return_cores
po_revoke_cores
po_revoke_elector
po_spread_revolution
po_steer_trade
po_subjugate_tributary_state
po_subjugate_vassal
po_take_mandate
po_trade_power
po_transfer_vassals
po_war_reparations
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • Casus belli • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
