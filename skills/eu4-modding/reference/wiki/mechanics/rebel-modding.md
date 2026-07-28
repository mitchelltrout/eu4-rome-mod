---
title: Rebel modding
source: https://eu4.paradoxwikis.com/Rebel_modding
category: mechanics
description: "Explains how rebel types are scripted in common/rebel_types/*.txt."
---

# Rebel modding

## File format

The rebel types are found in /Europa Universalis IV/common/rebel_types/*.txt

```
# All rebels in province scope
# For siege_won_trigger, siege_won_effect
# FROM = owner
# ROOT = province
# For Other
# FROM = owner
# ROOT = Homecountry
<rebel_type> = {

	color = { R G B }

	area = <nation/nation_rebel_tag/nation_religion>
	government = <government type>	# Government desired. monarchy/republic/theocracy/anti/any
	religion = <religion>
	defection = <culture/culture_group/religion/any/none>	# Will not defect.
	defect_delay = <float>			# Held provinces will auto-defect after 18 months, regardless of accept/enforce demands.
	independence = <culture/culture_group/religion/any/none>	#What will gain independence (note: ai does not seem to get these rebels if not set to 'none')
	unit_transfer = <bool>			#yes/no | Units switch allegiance after enforcing demands.
	gfx_type = <culture_province/culture_owner>
	will_relocate = <bool>			#yes/no | Units will relocate if they have sieged all provinces nearby and has to move over sea.
	
	resilient = <bool>			#yes/no | Disbands on retreat
	reinforcing = <bool>			#yes/no | whether the rebels reinforce themselves
	general = <bool>			#yes/no | whether they have a general
	smart = <bool>			        #yes/no | Does, or does not assault forts, tactically withdraw from battle, etc.
        disband_on_leader_death = <bool>        #yes/no	

	artillery = <float> 	#decimal percentage of army makeup
	infantry = <float>
	cavalry = <float>
	
	morale = <float>

	# Possible handle actions
	handle_action_negotiate = <bool>			#yes/no
	handle_action_stability = <bool>			#yes/no
	handle_action_build_core = <bool>			#yes/no
	handle_action_send_missionary = <bool>			#yes/no	
	
	# The rebel type with the highest modifier for this province gets picked
	spawn_chance = {
		factor = 1
		modifier = {
			factor = 0.5
			<triggers>
		}
	}
 
 	# This is checked for EACH province in the Area of Operations
	movement_evaluation = {
		factor = 1
		modifier = {
			factor = 0.5
			<triggers>
		}
	}
 
 	# Province Scope
 	siege_won_trigger = {
		<trigger>
 	}
	siege_won_effect = {
		<effects>
	}
	
	# Country scope
	can_negotiate_trigger = {	#whether the player is allowed to negotiate
		<triggers>
	}
	
	# Country scope
	can_enforce_trigger = {         #any 'demands_enforced_effect' effect will not run unless the trigger evaluates to true
		<trigger>
	}
	
	# Localisation for their demands
	demands_description = "<localisation>"
	
	# Country Scope	
	demands_enforced_effect = {
		<effects>
	}
}
```

### Localisation

New rebel types need the following localisation keys defined:

```
<rebel_type>_name: "<name of the rebels>"
<rebel_type>_army: "<name of the rebels> Army"
<demands_description>: "<very short description of their demands, like Increased Privileges>"
<demands_description>_desc: "<detailed description of their demands>"
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • Rebel types • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
