---
title: Government modding
source: https://eu4.paradoxwikis.com/Government_modding
category: mechanics
description: "Explains how governments and government types are defined in common/governments."
---

# Government modding

In Europa Universalis IV, a government determines how a nation is ruled and any mechanics that should be associated with a nation's government.

## Governments

Governments are split into government types, which are defined in /Europa Universalis IV/common/governments/.

Each government type can be named arbitrarily, i.e. you can have `my_gov_type = { }` instead of `monarchy = { }`.

It is this name that the trigger `government =` checks for.

Here is an overview of a government type entry:

```
<name> = {
    basic_reform = <reform>
    
    color = { <red> <green> <blue> }
    
    reform_levels = {
        <name> = {
            reforms = {
                <reform>
            }
        }
    }
    
    exclusive_reforms = {
        <reform>
    }
}
```

**basic_reform** defines the basic reform associated with this government type, they are specified in /Europa Universalis IV/common/government_reforms/.

**color** defines the mapmode color to use for governments of this type. The values should be RGB values (0 to 255).

**reform_levels** defines each reform tier and the reforms that belong to said tier. The tiers can be named arbitrarily. You do not need to add this if your government type has no reforms.

**exclusive_reforms** is used to make a set of reforms exclusive. List the reforms that should be exclusive with one another within. You can have multiple of these scopes.

## Government reforms

### Basic Reform

A basic reform is a reform that has the following attribute: `basic_reform = yes`. These are referred to in government types.

Note that the **defaults_reform** entry is required and must come before all other reforms. It is applied before any other reform.

### General Reforms

Here is an overview of a government reform entry:

```
<name> = {
    icon = <icon name>
    potential = {
        <triggers>
    }

    trigger = {
        <trigger>
    }

    <attribute> = <value>
    conditional = {
        allow = {
            <triggers>
        }        
        <attribute> = <value>
    }
    
    modifiers = {
        <modifiers>
    }

    effect = {
        <effect>
    }

    removed_effect = {
        <effect>
    }
    
    custom_attributes = {
        <attribute> = <bool>
    }    
}
```

The entries of the government reform are explained below:

- **Name:** Each government reform must have a unique name.
- **Icon:** You can create your icon for your reform (see the section on Icons further down), or reuse an icon from another reform.
- **Potential:** This determines whether a reform is visible in the list of reforms. This doesn't mean it's possible to click it, however - only to see it.
- **Trigger:** This determines if it is possible to click a reform. Unlike potential, reforms that have a trigger are still visible. They can, however, only be picked when the condition(s) are fulfilled.
- **Attribute:** You can add attributes directly into the reform, or use a conditional scope (typically to limit the attributes that require a particular DLC). The conditional scope is not called, meaning that ROOT, FROM, PREV and THIS cannot be used to scope it to the country with the reform in question.
  - You can see a list of possible attributes in the table below.
- **Modifiers:** Here you can add the modifiers that will apply to your nation after you pick the reform.
- **Effect:** Here you can add [effects](../scripting/effects.md) that will be executed when you pick the reform.
- **Removed Effect:** Here you can add [effects](../scripting/effects.md) that will be executed when you lose the reform.
- **Custom Attributes:** This section allows you to define arbitrary strings that can be checked elsewhere and localized nicely, for checking if any of multiple reforms are active.

**Note:** The tier which a reform belongs to is defined in /Europa Universalis IV/common/governments/, not in the reforms files. After you add your reform, you'll need to go to the relevant government file and add your new reform to the list there.

### Attributes

This is a list of all possible attributes you can use in a government reform:

| Name | Effect | How to use | Notes |
| --- | --- | --- | --- |
| basic_reform | `basic_reform = yes` | Determines whether a reform is considered a basic government type. | Used in government type reforms, should not be used in regular reforms. |
| monarchy | `monarchy = yes` | Defines this government as a monarchy rule set, making Legitimacy the ruler legitimacy type and applying monarchy-specific mechanics. | Used in government type reforms, should not be used in regular reforms. |
| republic | `republic = yes` | Defines this government as a republic rule set, making Republican Tradition the ruler legitimacy type and applying republic-specific mechanics. | Used in government type reforms, should not be used in regular reforms. |
| religion | `religion = yes` | Defines this government as a religion rule set, making Legitimacy the ruler legitimacy type and applying religion-specific mechanics. | Used in government type reforms, should not be used in regular reforms. |
| tribal | `tribal = yes` | Defines this reform as a tribal rule set, making Legitimacy the ruler legitimacy type and applying tribal-specific mechanics. | Used in government type reforms, should not be used in regular reforms. |
| monastic | `monastic = yes` | Defines this reform as a monastic rule set, making Legitimacy the ruler legitimacy type and applying monastic-specific mechanics. | This is not related to the government types defined in /Europa Universalis IV/common/governments/. |
| dictatorship | `dictatorship = yes` | Defines this reform as a dictatorship rule set, making Legitimacy the ruler legitimacy type and applying dictatorship-specific mechanics. | This is not related to the government types defined in /Europa Universalis IV/common/governments/. |
| nomad | `nomad = yes` | Defines this reform as a nomad rule set, making Horde Unity the ruler legitimacy type and applying nomad-specific mechanics. | This is not related to the government types defined in /Europa Universalis IV/common/governments/. |
| papacy | `papacy = yes` | Defines this reform as a papacy rule set, making Legitimacy the ruler legitimacy type and applying papacy-specific mechanics. | This is not related to the government types defined in /Europa Universalis IV/common/governments/. |
| has_meritocracy | `has_meritocracy = yes` | Determines whether this government uses the Meritocracy ruler legitimacy type. |  |
| has_devotion | `has_devotion = yes` | Determines whether this government uses the Devotion ruler legitimacy type. |  |
| raze_province | `raze_province = yes` | Determines whether the country can raze provinces. |  |
| has_term_election | `has_term_election = yes` | Determines whether this government uses election cycle system. |  |
| is_elective | `is_elective = yes` | Determines whether this government uses the Election Monarchy mechanics. |  |
| free_city | `free_city = yes` | Determines whether this government uses the Free City mechanics. |  |
| is_trading_city | `is_trading_city = yes` | Determines whether this government uses the Trade City mechanics. |  |
| icon | `icon = "shogunate"` | Assigns the icon to use for the government reform. | The icon needs to be defined within a GFX file before it can be used. |
| valid_for_new_country | `valid_for_new_country = yes` | Determines whether a new country can inherit this government reform, i.e. a released country. |  |
| allow_convert | `allow_convert = yes` | Determines whether this government reform can be converted from, i.e. Change Government peace term. |  |
| allow_normal_conversion | `allow_normal_conversion = yes` | Determines whether this government reform can be selected in the reforms menu. | Seems to not work in 1.33.2. To disable manual selection, use "has_reform = &lt;this reform&gt;" in the trigger instead. |
| lock_level_when_selected | `lock_level_when_selected = yes` | Determines whether this government reform can be changed from by picking a new reform on the same level in the reforms menu. |  |
| locked_government_type | `locked_government_type = yes` | Disallows country from slipping into other government type (i.e. pirate republic into monarchy with low republican traditions) |  |
| fixed_rank | `fixed_rank = <rank>` | Defines the fixed government rank this reform locks the nation to. |  |
| queen | `queen = yes` | Determines whether this government can have a consort. |  |
| heir | `heir = yes` | Determines whether this government can have an heir. |  |
| royal_marriage | `royal_marriage = yes` | Determines whether this government can have a royal marriage. |  |
| nation_designer_trigger | `nation_designer_trigger = { <triggers> }` | Determines the conditions that allow this reform to be picked in the Nation Designer. |  |
| valid_for_nation_designer | `valid_for_nation_designer = yes` | Determines whether this reform should appear in the Nation Designer. |  |
| nation_designer_cost | `nation_designer_cost = <value>` | Determines the cost in points to take this reform. |  |
| republican_name | `republican_name = yes` | Determines whether this government displays ruler names in the republican manner (without dynasties). |  |
| duration | `duration = <value>` | Determines the election cycle duration for a republic. | Has no effect outside of a republic government. |
| maintain_dynasty | `maintain_dynasty = yes` | Determines whether the dynasty is guaranteed to remain the same no matter how the ruler is generated. | Used for script generated rulers and heirs so they inherit the original dynasty (i.e. Ottomans). |
| militarised_society | `militarised_society = yes` | Determines whether this government bestows the Militarized Society mechanics. |  |
| has_parliament | `has_parliament = yes` | Determines whether this government bestows the Parliament mechanics. |  |
| has_harem | `has_harem = yes` | Determines whether this government bestows the Harem mechanics. |  |
| has_pashas | `has_pashas = yes` | Determines whether this government bestows the Pasha mechanics and enables Janissary special unit. |  |
| foreign_slave_rulers | `foreign_slave_rulers = yes` | Determines whether this government bestows the Slave Ruler mechanics. |  |
| allow_vassal_war | `allow_vassal_war = yes` | Determines whether this government bestows the Shogunate mechanics, allowing vassal wars. |  |
| allow_vassal_alliance | `allow_vassal_alliance = yes` | Determines whether this government bestows the Shogunate mechanics, allowing vassal alliances. |  |
| allow_force_tributary | `allow_force_tributary = yes` | Determines whether a country with this government reform can be forced to be a tributary in peace deal. |  |
| claim_states | `claim_states = yes` | Determines whether this government may claim entire states at once. |  |
| different_religion_acceptance | `different_religion_acceptance = <value>` | Applies the specified opinion modifier against nations of a different religion. |  |
| different_religion_group_acceptance | `different_religion_group_acceptance = <value>` | Applies the specified opinion modifier against nations of a different religion group. |  |
| boost_income | `boost_income = yes` | Determines whether this government boosts trade good production of neighbours (and self). |  |
| can_use_trade_post | `can_use_trade_post = yes` | Determines whether this government can assign Trade Posts. |  |
| can_form_trade_league | `can_form_trade_league = yes` | Determines whether this government can form Trade Leagues. |  |
| trade_city_reform | `trade_city_reform = <reform>` | Determines the government reform given to Trade Cities created by the nation with this government reform. |  |
| native_mechanic | `native_mechanic = yes` | Determines whether this government uses the Native Federation and Advancement mechanics. |  |
| allow_migration | `allow_migration = yes` | Determines whether this government can use the Migration mechanics. |  |
| rulers_can_be_generals | `rulers_can_be_generals = yes` | Determines whether this government can make rulers into generals. |  |
| heirs_can_be_generals | `heirs_can_be_generals = yes` | Determines whether this government can make heirs into generals. |  |
| min_autonomy | `min_autonomy = <value>` | Determines the minimum autonomy allowed when a nation has this government reform. |  |
| start_territory_to_estates | `start_territory_to_estates = <value>` | Determines the initial territory spread owned by estates when a nation has this government reform. |  |
| factions | `factions = { <faction> }` | Applies the specified factions to the nation that has this government reform. |  |
| assimilation_cultures | assimilation_cultures = { &lt;culture group&gt; = { &lt;modifiers&gt; } } | Applies the Assimilation mechanic with the specified bonuses to the nation that has this government reform. |  |
| states_general_mechanic | states_general_mechanic = { &lt;group&gt; = { &lt;modifiers&gt; } &lt;group&gt; = { &lt;modifiers&gt; } } | Applies the States General mechanic using the specified groups to the nation that has this government reform. | The groups used by the mechanic can be defined arbitrarily. |
| government_abilities | `government_abilities = { <mechanic> }` | Applies the specified Government Abilities to the nation that has this government reform. | Abilities, also called [government mechanics](government-mechanic-modding.md) are fully scriptable in `common/government_mechanics`. This section uses the government mechanic name. Before the game version 1.35 mechanics were hardcoded. The following mechanics existed back then: iqta_mechanic russian_mechanic mamluk_mechanic feudal_theocracy_mechanic tribal_federation_mechanic cossacks_mechanic |

### Government Reform Icons

You must add a `spriteType` entry to a `.gfx` file for each reform icon (if you intend on using a custom one). `GFX` files are found in the `interface` folder, and the `spriteType` entry can be placed in a new file, or in an existing one.

The definition is as follows:

```
spriteType = {
     name = "government_reform_<icon_name>"
     texturefile = "gfx/interface/governemnt_reform_icons/<icon_name>.dds"
}
```

After adding this, the icon's name, as used in the reform definition, is &lt;icon_name&gt;.

## Government setup

To setup a government correctly, you need to be sure to include the correct government form in the history file of a country. For example, `FRA - France.txt` contains the following:

```
government = monarchy
add_government_reform = feudalism_reform
```

The `government = monarchy` tells the game that France should use the monarchy government type. If you just include this, only the basic reform associated with the monarchy type will be applied to France.

This line: `add_government_reform = feudalism_reform` tells the game to apply the **feudalism_reform** to France.

## Native Federation and Advancement Mechanics

Federation advancements are found in `common/federation_advancements/00_default.txt`.

#### Adding Advancements

The following is a template of a Federation Advancement:

```
<advancement_name> = {
	gfx = <spriteType> # The icon to use

	# Whether or not the advancement can be picked
	can_pick = {
		<triggers>
	}

	# Effects of picking the advancement
	effect = {
		<effects>
	}

	# Controls when the AI will or won't pick the advancement
	ai_chance = {
		factor = <int>
		# Optional, as many as you want
		modifier = {
			factor = <int>
			<triggers>
		}
	}
}
```

You can have up to eight advancements without modding the GUI, arranged in a 2x4 grid. Advancements are added left-to-right, top-to-bottom in the order they are defined in the file. To increase the number of advancements you can display, you must edit the `federation_advancement` window in `interface/countrynativesview.gui` by adjusting its `gridbox` element as desired. Depending on how you arrange your grid of advancements, you may also need to edit its background image, `gfx/interface/country_natives_view_bg.dds`.

#### Advancement Icons

You must add a `spriteType` entry to a `.gfx` file for each Federal Advancement icon (if you are adding custom ones). `GFX` files are found in the `interface` folder, and the `spriteType` entry can be placed in a new file, or in an existing one.

The definition is as follows:

```
spriteType = {
     name = "GFX_<advancement_name>"
     texturefile = "gfx/interface/federal_advancement_icons/<advancement_name>.dds"
}
```

Advancement icons are 60x60 images saved in DDS format.

## Government ranks

Government ranks are no longer specific to governments, and are found in /Europa Universalis IV/common/government_ranks/.

Adding a new rank is simple, just add the new rank number and the modifiers you want to be applied.

For example:

```
4 = {
    diplomats = 1
}
```

You will need to change **MAX_GOVERNMENT_RANK** in the defines before this works however.

## Localization

Localizing government types, reforms and reform tiers follow this format:

```
 <string>: ""
 <string>_desc: ""
```

The government names themselves are handled in /Europa Universalis IV/common/government_names/. The files here contain the entries that assign the localization strings for ruler, consort and heir names, as well as the government names by government rank.

Here is the format used for a government naming entry:

```
<string> = {
    rank = {
        <rank> = <string>
    }
    
    ruler_male = {
        <rank> = <string>
    }
    
    ruler_female = {
        <rank> = <string>
    }
    
    consort_male = {
        <rank> = <string>
    }
    
    consort_female = {
        <rank> = <string>
    }
    
    heir_male = {
        <rank> = <string>
    }
    
    heir_female = {
        <rank> = <string>
    }
    
    trigger = {
        <triggers>
    }
}
```

By default you only need to add entries for ranks one to three, but the system does support up to ranks one to ten.

Note that the game will use the earliest entry that the country matches, so adding entries that are too general before more specific entries will cause the more specific entries not to be used.

## Legacy Content

After Dharma introduced government reforms and before government reforms were made a part of the base game, government reforms were linked to a 'legacy' base government. This legacy government contains all the modifiers that a country with that government reform would usually have. Legacy governments weren't able to

Governments for non-Dharma users had **legacy_government = yes** set to separate them from 'normal' governments.

Government reforms were linked to a legacy government using **legacy_equivalent = &lt;government&gt;**. Whenever that reform is added to a country for a non-Dharma user, the government changes to the legacy government.

Now that government reforms are base game content. legacy governments are meaningless and can be removed.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • Government • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
