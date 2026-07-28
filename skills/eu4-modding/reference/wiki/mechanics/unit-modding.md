---
title: Unit modding
source: https://eu4.paradoxwikis.com/Unit_modding
category: mechanics
description: "Explains how land, naval, and other unit types are defined in common/units."
---

# Unit modding

## Modding Units

All units found ingame are stored in /Europa Universalis IV/common/units/.

### Land units

To add a new historical land unit (i.e. halberd_infantry), you create a file in the /Europa Universalis IV/common/units/ directory following this format:

```
type = <internal type>              # One of the internal types
unit_type = <technology group>      # Optional. The technology group the unit appears for. Leaving it out will display the unit for all technology groups. 

maneuver = <int>                    # 1 for infantry and artillery, 2 for cavalry
offensive_morale = <int>
defensive_morale = <int>
offensive_fire = <int>
defensive_fire = <int>
offensive_shock = <int>
defensive_shock = <int>

manpower = <float>                  # Optional. Overrides the manpower cost and regiment size for this unit. 1 represents 1000 soldiers. Format decimals with a 0 beforehand (0.1), or else it won't work.

# Optional, displays the unit as an option when the triggers are met.
trigger = {
    <triggers>
}
```

Land units can be one of these three internal types:

```
infantry
cavalry
artillery
```

**Note 1:** changing the *manpower* for a unit does not alter the combat formula, which means smaller regiments will do poorly in combat.

**Note 2**: The *unitsize* attribute was removed because it seems to do nothing. The *manpower* attribute affects both the manpower cost and the actual regiment size.

### Ship units

To add a new historical ship unit (i.e. barque), you create a file in the /Europa Universalis IV/common/units/ directory following this format:

```
type = <internal type>              # One of the internal types
unit_type = <technology group>      # Optional. The technology group the unit appears for. Leaving it out will display the unit for all technology groups. 

hull_size = <int>
base_cannons = <int>
sail_speed = <int>
blockade = <int>

trade_power = <float>   # Optional. Trade power this ship grants when Protecting Trade.
sprite_level = <int>    # Optional. Sprite level for ship (1 to 5)
manpower = <float>      # Optional. Overrides the manpower cost for this unit. 1 equals 1 sailors.

# Optional, displays the unit as an option when the triggers are met.
trigger = {
    <triggers>
}
```

Ship units can be one of these four internal types:

```
heavy_ship
light_ship
galley
transport
```

### Internal Types

The functionality of the internal types cannot be modified. For example, you cannot remove the **cavalry** flanking mechanic from units of the **cavalry** type, or add it to a different internal type.

Other areas in the files such as defines and modifiers refer to these types (i.e. `ARTILLERY_SPEED` or `infantry_power` and alter all units that use said internal type.

## Technology

For units to appear at all, they must be enabled within a technology. Add the following line to a technology to enable a unit:

```
enable = <unit>
```

**Note:** land units can only be enabled in *MIL* type technologies, whereas ship units can only be enabled in *DIP* type technologies.

## Localisation

The localisation for a unit follows this format:

```
<unit>: "Unit name here"
<unit>DESCR: "Description here"
```

## Special Unit Types

Special units like Banners, Streltsy and Janissaries have a mix of hard-coded and soft-coded elements, depending on the specific unit. It is not possible to make entirely custom special units at this time.

### Banners

Banners are units which are enabled in three possible ways, by culture, modifiers or by government.

Banners can be enabled via culture defined in /Europa Universalis IV/common/cultures with the following code:

```
manchu_new = {
	country = { has_banners = yes}
	province = { local_has_banners = yes}
	primary = MCH
	dynasty_names = {}
	male_names = {}
	female_names = {}
}
```

Banners can be enabled in government reforms at /Europa Universalis IV/common/government_reforms with the following code:

```
great_mongol_state_reform = {
	icon = "horde_riding"
	potential = {}
	modifiers = {}
	conditional = {
		allow = { has_dlc = "Mandate of Heaven" }
		allow_banners = yes
	}
}
```

Banners can be enabled via modifiers in /Europa Universalis IV/common/event_modifiers. This can be applied anywhere which accepts country modifiers, such as National Ideas.

```
enable_banners_modifier = {
	has_banners = 1
}
```

The forcelimit for banners is calculated via the modifier `local_amount_of_banners`. By default this is defined as 0.066 per development in /Europa Universalis IV/common/static_modifiers, which is approximately 1 banner per 15 development.

```
development = {
	local_amount_of_banners = 0.066 # * per development
}
```

Modifiers which affect banners can be found in /Europa Universalis IV/common/static_modifiers:

```
banner_regiment = {
        discipline = 0.05
        land_maintenance_modifier = -0.5
        reinforce_speed = -0.5
        regiment_manpower_usage = -0.75
}
```

Additional configuration can be found in /Europa Universalis IV/common/defines.lua:

```
 CORRUPTION_FROM_BANNERS = 5, --Corruption added from hiring banners
 BANNER_AGE_MULTIPLIER = 0.50, --How much banner forcelimit increases per age
 BANNER_STARTING_STRENGTH = 0.1, --Regiment strength of banner units when hired. 0.1 = 100 men
 BANNER_USES_CONSTRUCTION = 0, --Whether banners are recruited instantly. 0 = yes
```

As of Patch 1.33 Unique modifiers can also be applied to Banners in /Europa Universalis IV/common/event_modifiers with the following:

```
the_green_standard_army = {
   reinforce_speed = 0.5
   is_banner_modifier = yes
}
```

Localisation text which applies to banners follows this format:

```
 REGCAT_banner:0 "Banners"
 BANNER_NAME:0 "$HOME$'s $NUM$$ORDER$ Banner"
```

### Cossacks

Cossacks can be spawned in a province by the following effect:

```
capital_scope = {
 cossack_cavalry = ROOT
}
```

This is useful if you want to have a custom way of creating the units, such as via an estate privilege, decision or event.

You can create an estate privilege which enables cossacks by adding the line

```
mechanics = {
 enables_cossack_regiments
}
```

The modifiers which affect Cossacks are found in /Europa Universalis IV/common/defines:

```
COSSACKS_SHOCK_DAMAGE_BONUS = 0.1
```

As of Patch 1.33 custom modifiers can also be applied to Cossack regiments in /Europa Universalis IV/common/event_modifiers using the following method: Note: localisation for this is currently broken but the effect will still apply.

```
#country modifier
fear_tactics = {
   cavalry_shock = 1
   is_cossack_modifier = yes
}
```

Localisation text which applies to cossacks follows this format:

```
 REGCAT_cossacks:0 "Cossacks"
 COSSACKS_NAME:0 "$HOME$'s $NUM$$ORDER$ Cossacks"
 COSSACKS_REGIMENT:0 "Cossacks Regiment\nShock Damage Bonus: $VAL$"
```

### Janissaries

Janissaries are tied to the `has_pashas = yes` line in /Europa Universalis IV/common/government_reforms. There is currently no effect for manually spawning Janissaries and the unit interface is hardcoded, so they can only be recruited in provinces with heathen religions to the current country. modifiers for janissaries are specified in /Europa Universalis IV/common/static_modifiers:

```
janissary_regiment = {
	fire_damage_received = -0.1
	shock_damage_received = -0.1
	reinforce_cost_modifier = 1.0
	drill_gain_modifier = 1.0
}
```

Code concerning janissaries in /Europa Universalis IV/common/defines includes:

```
 CREATE_JANISSARIES_MIL_COST = 10,				-- Cost to create janissaries (per unit)
 JANISSARIES_USES_CONSTRUCTION = 0,
```

Unique modifiers can also be applied to Janissaries in /Europa Universalis IV/common/event_modifiers with the following:

```
loyal_to_sultan = {
   infantry_power = 0.1
   is_janissary_modifier = yes
}
```

Localisation text which applies to janissaries:

```
 REGCAT_janissaries:0 "Janissaries"
 STATE_JANISSARIES_MIL_POWER:0 "Costs $AMOUNT|Y$ £mil£"
 CREATEJANISSARIES_TEXT:0 "$EFFECT$"
 STATE_JANISSARIES_CREATED_REGIMENTS:0 "$NUM|Y$ Janissaries will spawn in $PROV|Y$"
 STATE_JANISSARIES_HEATHEN_PROVINCES:1 "State needs at least $AMOUNT|Y$ development of Heathen faith fully cored and controlled by you."
 STATE_JANISSARIES_BATTLE_OR_SIEGE:0 "You cannot conscript Janissaries in a province with an ongoing battle or siege."
 STATE_JANISSARIES_NO_REGIMENTS:0 "The heathen presence in the $STATE|Y$ is too low to provide any Janissaries."
 CREATE_JANISSARIES_BUTTON:1 "Conscript Janissaries"
 CREATEJANISSARIES:1 "Conscript Janissaries"
 JANISSARIES_REGIMENT:0 "Janissary Regiment\n$EFFECT$"
 ONLY_JANISSARY_MODIFIER:0 "§YAffects only Janissary Regiments§!"
 STATE_JANISSARIES_GOVERNMENT_ALLOWS:0 "Only nations with Ottoman Government can Conscript Janissaries."
 STATE_JANISSARIES_COOLDOWN:0 "Can recruit more Janissaries at $DATE|Y$."
 STATE_JANISSARIES_NEED_MIL_POWER:0 "You need $AMOUNT|Y$ £mil£ to Conscript Janissaries"
 STATE_JANISSARIES_TITLE:0 "§YConscript Janissaries§!"
 STATE_JANISSARIES_DESC:2 "With §YOttoman Government§! we are capable of recruiting Janissaries in heathen provinces. The more heathen development, the more Janissaries we can draw from them."
 JANISSARY_FORCELIMIT:1 "We can recruit up to $VAL|%Y$ of our force-limit of $FL$ as §GJanissaries§! as we can only recruit them from our Heathen Provinces.\n"
 JANISSARY_LIMIT_RELIGION:0 "$PROVINCE$ is a $RELIGION$ province, so can not recruit Janissaries here."
 JANISSARY_NAME:0 "$HOME$'s $NUM$$ORDER$ Janissary"
 janissary_regiment:0 "Janissary"
 JANISSARIES_REGIMENT_TYPE:0 "Janissary"
 HAVE_LESS_JANISSARIES_THAN:0 "Have less Janissary Regiments than $VALUE|Y$.\n"
 HAVE_AT_LEAST_JANISSARIES_THAN:0 "Have at least $VALUE|Y$ Janissary Regiments.\n"
```

Some further things which can be used to mod janissaries are:

- The [on action](../scripting/on-actions.md) `on_janissaries_raised`
- the [triggers](../scripting/triggers.md) `num_of_janissaries` and `janissary_percentage`

### Streltsy

The creation of Streltsy units via Russian governments is tied to the

```
has_russian_abilities = yes
```

line in /Europa Universalis IV/common/government_reforms. The "russian abilities" mechanic is hard-coded, so it isn't possible to only have the button which spawns streltsy.

Thankfully, streltsy can also be spawned in a province by the following effect:

```
capital_scope = {
   streltsy_infantry = ROOT
}
```

The modifier which causes streltsy to affect stability cost can be found at /Europa Universalis IV/common/static_modifiers.

```
streltsy_modifier = {
	stability_cost_modifier = 1.0
}
```

The modifier reflects a forcelimit filled entirely with streltsy. This can be entirely replaced with a different modifier, or set of modifiers.

Modifiers affecting Streltsy can be found in /Europa Universalis IV/common/defines:

```
STRELTSY_FIRE_DAMAGE_BONUS = 0.1
```

As of Patch 1.33 Unique modifiers can also be applied to Streltsy in /Europa Universalis IV/common/event_modifiers with the following:

Note: localisation for this is currently broken but the effect will still apply.

```
army_reforms = {
   discipline = 0.05
   is_janissary_modifier = yes
}
```

Localisation text which applies to streltsy follows this format:

```
 REGCAT_streltsy:0 "Streltsy"
 STRELTSY_NAME:0 "$HOME$'s $NUM$$ORDER$ Streltsy Regiment"
 STRELTSY_REGIMENT:0 "Streltsy Regiment\nFire Damage Bonus: $VAL$"
```

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • Units |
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
