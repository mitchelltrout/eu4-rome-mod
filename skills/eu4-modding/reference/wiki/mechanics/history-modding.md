---
title: History modding
source: https://eu4.paradoxwikis.com/History_modding
category: mechanics
description: "Explains how history files define the state of countries and provinces at specific dates."
---

# History modding

History is used in Europa Universalis IV to compose much of the world during specific dates.

## Country

Countries are found in /Europa Universalis IV/history/countries/*.txt. These files control the gameplay parameters that make up a country. A number of entries that can be found in save files, such as monarch_consort, are also compatible with country history files.

Each country has its own file, following the naming conversion of: `<tag> - <name>`.

Here is a general format of a country:

```
technology_group = <group>      # The technology group of the country. Will set the unit type to this technology group as well.
unit_type = <group>             # Used if you want a different unit group from the defined technology group

government = <government>       # The government form of the country
government_rank = <rank>        # Current government rank: 1, 2 or 3

primary_culture = <culture>     # The primary culture of the country
religion = <religion>           # The religion of the country

add_accepted_culture = <culture>    # Add an accepted culture
remove_accepted_culture = <culture> # Remove an accepted culture

historical_friend = <tag>        # Adds a historical friend
historical_rival = <tag>        # Adds a historical rival

mercantilism = <int>            # Starting mercantilism value
religious_school = <school>     # For countries that have a religion that use Religious Schools, assigns initial school

add_army_professionalism = <value> # Army professionalism to start with

capital = <id>                  # The province that is the default capital
fixed_capital = <id>            # Forces the AI to never move their capital from the specified id, they will seek to move it back there as well if moved.

# Defines a ruler for the country. Normally used within a history entry
monarch = {
    name = <string>             # Name of the ruler
    dynasty = <string>          # Dynasty of the ruler
    adm = <int>                 # ADM skill of the ruler
    dip = <int>                 # DIP skill of the ruler
    mil = <int>                 # MIL skill of the ruler
    birth_date = <date>         # Used to set the age of the ruler. Derived from the date of the history entry the monarch scope is found in.
    female = yes                # Whether the ruler is female
    regent = yes                # Whether the ruler is considered a regency
    religion = <religion>       # The religion of the ruler
    culture = <culture>         # The culture of the ruler
    
    # Makes the defined ruler a leader
    leader = {
        name = <string>         # Name of the leader
        type = <type>           # Type of leader: general, admiral, explorer, conquistidor
        death_date = <date>     # When the leader is removed
        fire = <int>            # Fire value of the leader
        shock = <int>           # Shock value of the leader
        manuever = <int>        # Manuever value of the leader
        siege = <int>           # Siege value of the leader
        personality = <string>  # Leader trait to assign
    }
}

# Defines a heir for the country. Normally used within a history entry
heir = {
    name = <string>             # Name of heir
    monarch_name = <string>     # Name of heir if they become a ruler
    dynasty = <string>          # Dynasty of heir
    birth_date = <date>         # Used to set the age of the heir. Derived from the date of the history entry the monarch scope is found in.
    death_date = <date>         # When the heir should be removed. 
    claim = <int>               # Strength of claim for heir
    adm = <int>                 # ADM skill of the heir
    dip = <int>                 # DIP skill of the heir
    mil = <int>                 # MIL skill of the heir
    female = yes                # Whether the heir is female
    religion = <religion>       # The religion of the heir
    culture = <culture>         # The culture of the heir
    leader = { <args> }         # Makes the heir as a leader. Accepts the same arguments as in monarch
}

# Defines a consort for the country. Normally used within a history entry
queen = {
    name = <string>             # Name of consort
    dynasty = <string>          # Dynasty of consort
    birth_date = <date>         # Used to set the age of the consort. Derived from the date of the history entry the monarch scope is found in.
    death_date = <date>         # When the consort should be removed. 
    adm = <int>                 # ADM skill of the consort
    dip = <int>                 # DIP skill of the consort
    mil = <int>                 # MIL skill of the consort
    female = yes                # Whether the consort is female
    country_of_origin = <tag>   # Which country the consort is from
    religion = <religion>       # The religion of the consort
    culture = <culture>         # The culture of the consort
    leader = { <args> }         # Makes the consort a leader. Accepts the same arguments as in monarch. The only method to give consort leaders a leader trait.
}
add_ruler_personality = <string> # Add a ruler personality
add_heir_personality = <string> # Add an heir personality
add_consort personality = <string> # Add a consort personality

#Many normal effects work in the country history files. They may be subject to load order issues.
#Scripted effects can also be used.

# History entry, can contain any of the values above as well as normal country effects
<year>.<month>.<day> = {
    <country effects>
}
```

### Compatibility - Partial Edits

While the basegame's format is `<tag> - <name>`, anything with `<tag>` as its first three letters counts as a valid history file for the tag defined. This means that is possible to partially edit or override a history file without modifying the vanilla files.

For example, in "FRA - FranceMODNAMEAdditions.txt":

```
historical_friend = SCO
```

And in "SCO - ScotlandMODNAMEAdditions.txt":

```
primary_culture = scottish
remove_accepted_culture = highland_scottish
add_accepted_culture = scottish
historical_friend = FRA
```

This set of edits adds a Franco-Scottish relation boost and makes Scotland's primary culture Highlander, without touching the base game's files.

## Province

Provinces are found in /Europa Universalis IV/history/provinces/*.txt. These files control the gameplay parameters that make up a province.

Each province has its own file, following the naming conversion of: `<id> - <name>`.

Here is a general format of a province:

```
owner = <tag>                # Who is the current owner of the province
controller = <tag>           # Who is the current controller of the province
add_core = <tag>             # Adds a core for the specified tag
add_to_trade_company = <tag> # assigns province to trade company of the specified tag
is_city = yes / no           # Whether this province is a proper city, i.e. not a colony. 

culture = <culture>     # The culture of the province
religion = <culture>    # The religion of the province

base_tax = <int>        # The base tax of the province
base_production = <int> # The base production of the province
base_manpower = <int>   # The base manpower of the province

native_size = <int>                 # The stack size of the natives that attack (make sure "is_city = no", or there will be zero natives appearing in a province)
native_ferocity = <int>             # How tough the native attack will be
native_hostileness = <int>          # How likely natives are to attack
tribal_owner = <tag>                # Sets the tribal owner of a province

trade_goods = <goods>               # The tradegood assigned to this province, from 00_tradegoods.txt
estate = <estate>                   # Adds this estate to the province (obsolete)
hre = yes / no                      # Whether this province is in the HRE or not
capital = "<string>"                # The capital name to use for the province, otherwise the province name is used as the capital name.
seat_in_parliament = yes / no       # Gives or removes the province's seat in the parliament

discovered_by = <technology group>  # Grants the specified technology group vision of this province
reformation_center = <religion>     # Sets this province as a reformation center for the specified religion
unrest = <int>                      # Adds base unrest
<building> = yes / no               # Adds or removes the specified building
center_of_trade = <int>

# Adds a revolt
revolt = {
    type = <rebel type>
    size = <float>
    name = <string>
    leader = <string>
}

# History entry, can contain any of the values above as well as normal province effects
<year>.<month>.<day> = {
    <province effects>
}
```

### Compatibility - Partial Overwrites

Province history can be fully overwritten with a file of the same name. However, for partial edits it is possible to make a file starting with the same province ID #.

For example, to add early-1300s history to "4387 - Angouleme" without replacing the file, we could add a new .txt named "4387 - YourTextHere", and add as follows:

```
culture = occitain    # Occitan until the early 1300s.
remove_core = FRA     # Cancels the basegame's add_core to France, as in 1300 it was a vassal.
owner = AGM           # A made-up Angoumois tag for this example.
controller = AGM      # A made-up Angoumois tag for this example.
add_core = AGM        # A made-up Angoumois tag for this example.

1308.11.1 = {
    culture = cosmopolitan_french # Guy de Lusignan dies - unknown exact date. CK2 uses this year to make the province French-speaking.
    add_core = FRA # Passes to the Royal Domain, would be fought over in HYW and pass to Orléans in 1394.
    owner = FRA # Passes to the Royal Domain, would be fought over in HYW and pass to Orléans in 1394.
    controller = FRA # Passes to the Royal Domain, would be fought over in HYW and pass to Orléans in 1394.
}
1360.10.24 = {# Treaty of Brétigny.
    owner = ENG
    controller = ENG
} 
1372.1.1 = { # French reconquest of Aquitaine.
    owner = FRA 
    controller = FRA 
}
1394.1.1 = { # Province becomes Orléanais.
    add_core = ORL
    owner = ORL
    controller = ORL
}
```

This leaves us with Angouleme as it evolved from 1300 to 1444--Occitan-speaking vassal, then contested royal holding, then held by Orléans--all without touching vanilla files.

## Diplomacy

Diplomacy is found in /Europa Universalis IV/history/diplomacy/*.txt. These files are used to define diplomatic relationships, such as subjects.

### Holy Roman Emperor

Sets the current Holy Roman Emperor

```
<year>.<month>.<day> = {
    emperor = <tag>
}
```

### Celestial Emperor

Sets the current Celestial Emperor

```
<year>.<month>.<day> = {
    celestial_emperor = <tag>
}
```

### Relations

All relations follow this format:

```
<type> = {
    first = <tag>       # The overlord, if the relation is a overlord-subject relation
    second = <tag>      # The subject, if the relation is a overlord-subject relation
    start_date = <date> # When to start applying the relationship
    end_date = <date>   # When to stop applying the relationship
}
```

These are the following valid relations:

- alliance
- royal_marriage
- guarantee
- warning
- vassal
- march
- union

### Dependency

For custom subject types, you can use the **dependency** effect, which allows to specify subject_type:

```
dependency = {
    subject_type = "<subject type>"
    first = <tag>       # The overlord, if the relation is a overlord-subject relation
    second = <tag>      # The subject, if the relation is a overlord-subject relation
    start_date = <date> # When to start applying the relationship
    end_date = <date>   # When to stop applying the relationship
}
```

Used for tributaries normally.

## Wars

Wars are found in /Europa Universalis IV/history/wars/*.txt. These files are used to define on-going wars, or recently finished wars (to create truces).

Each war must be within its own file.

A war follows this format:

```
name = "<string>"           # Name of the war in the war screen
war_goal = {
    type = <wargoal>        # The wargoal to use from 00_wargoals.txt
    casus_belli = <cb>      # The cb to use from 00_cb_types.txt
}

# Used to start the war at the specified date
<year>.<month>.<day> = {
    add_attacker = <tag>    # Adds a country to the attackers side
    add_defender = <tag>    # Adds a country to the defenders side
}

# Used to add ongoing battles 
<year>.<month>.<day> = {
    battle = { 
        name = "<string>"   # Name of province
        location = <id>     # Province the battle is in
        
        attacker = {
            commander = "<string>"  # Leader of the attacker's army
            infantry = <int>        # Number of infantry. 1 equals 1 soldier
            cavalry = <int>         # Number of cavalry
            artillery = <int>       # Number of artillery
            losses = <float>        # How many of the forces are already dead
            country = <tag>         # The country that is attacking
        }
        
        defender = {
            commander = "<string>"  # Leader of the defender's army
            infantry = <int>        # Number of infantry. 1 equals 1 soldier
            cavalry = <int>         # Number of cavalry
            artillery = <int>       # Number of artillery
            losses = <float>        # How many of the forces are already dead
            country = <tag>         # The country that is defending
        }
        
        result = yes    # Show result
    }
}

# Used to end the war at the specified date
<year>.<month>.<day> = {
    rem_attacker = <tag>    # Removes a country to the attackers side
    rem_defender = <tag>    # Removes a country to the defenders side
}
```

## Advisors

Historical advisors are found in /Europa Universalis IV/history/advisors/*.txt. Historical advisors are predefined advisors that are linked to specific provinces within a date range.

A historical advisor follows this format:

```
advisor = {
    advisor_id = <id>           # The advisor's unique id
    name = <string>             # The advisor's full name
    location = <province id>    # The province that the advisor is linked to.
    skill = <int>               # The skill of the advisor
    type = <advisortype>        # The type of advisor
    discount = yes              # Whether to apply SCRIPTED_ADVISOR_DISCOUNT defined value to the advisor's monthly cost
    date = <year>.<month>.<day>         # When this advisor starts appearing
    death_date = <year>.<month>.<day>   # When this advisor stops appearing
    culture = <culture>         # The advisor's culture
    religion = <religion>       # The advisor's religion
}
```

Historical advisors are added to the advisor pool in addition to the regularly generated advisors.

## Troubleshooting

Often issues within history can cause difficult to diagnose crashes. For example, a bad province id in the **capital =** line within a country's history file will cause a crash.

Therefore, ensure when editing history files all the references you use (i.e. province ids) are valid.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • History • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
