---
title: Scopes
source: https://eu4.paradoxwikis.com/Scopes
category: scripting
description: "Explains scopes, the context in which triggers and effects operate."
---

# Scopes

A **scope** is the context that [triggers](triggers.md) and [effects](effects.md) are used in.

## Overview

All script scopes operate on one of two internal scopes: *country* and *province*. Scopes that are for a country scope will not function correctly when used in a province scope.

Additionally, all script scopes operate in one of two type scopes: *effect* and *trigger*. Using an effect scope within a trigger scope will not work, and vice versa. There are scopes that operate in both type scopes.

Which base scopes are *effect* and which are *trigger* depends on the feature you are modding. For example, in a decision: `potential = { }` and `allow = { }` are *trigger* scopes, whereas `effect = { }` is an *effect* scope. This is normally self-evident in most cases.

### Dynamic scopes

Four script scopes are unique in that they change their contents depending on where they are used. They can be used in both *effect* and *trigger* scopes.

| Scope | Description | Example | Notes |
| --- | --- | --- | --- |
| ROOT | The base scope. | The ROOT scope in a country event is the country that the event fires for. |  |
| FROM | The calling scope. | The FROM scope in a country event would be the ROOT scope of another event that called it (via the `country_event = {}` effect). |  |
| PREV | The previous scope. | If you change the scope to `FRA = { }` and then to change scope to `capital_scope = { }` within it, the PREV scope is `FRA = { }`. | There is also "PREV_PREV", although this only works as target for the province_id trigger. |
| THIS | The current scope. | If you change scope to `FRA = { }` and then the THIS scope is `FRA = { }` while used within the `FRA = { }` scope. | This only works as a target for an effect. Effects placed within a THIS scope will not work correctly. |

### Logic scopes

There are three trigger scopes used to alter the boolean value of a trigger, or set of triggers. They are *AND*, *OR* and *NOT*.

#### AND

The *AND* scope groups a set of triggers together, and returns true only if all triggers nested within return true as well. This scope is the default scope for all trigger scopes, so you don't need to explicitly use a *AND* scope most of the time.

```
AND = {
    tag = FRA
    stability = 1
}
```

#### OR

The *OR* scope splits multiple sets of triggers, returning true if one or more of the sets of triggers nested within return true. This scope is used to make triggers return valid on state 1 *or* state 2 *or* state 3, and so on. Often the *AND* scope is used within the group to group multiple triggers together.

```
stability = 1
OR = {
    tag = FRA
    tag = SPA
    AND = {
        tag = CAS
        NOT = { exists = SPA }
    }   
}
```

#### NOT

The *NOT* scope inverts the truth value of a returned trigger. This allows you to check for the opposite instance of all triggers without needing an different trigger to do so. It also reverses the *x* or greater behaviour with numbers in triggers, making it less than *x*.

```
NOT = { stability = 1 }    # Returns true when stability is less than 1
```

**Note:** Multiple conditions in one NOT scope have the same effect as multiple NOT scopes which are combined with an AND scope.

**These three code samples are equivalent(but they have different tooltips in some situations)**

| NOT = { stability = 1 legitimacy = 90 } | AND = { NOT = { stability = 1 } NOT = { legitimacy = 90 } } | NOT = { OR = { stability = 1 legitimacy = 90 } } |
| --- | --- | --- |

#### implication

There is no "implication" scope. If you need to express one (e.g. P → Q, "if P then Q"), use the logical equivalent with OR and negation instead (¬P ∨ Q, "(not P) or Q"). For example, the game encodes one of the conditions for using various religious CBs - "If Art of War is active and attacker and defender are both members of the Holy Roman Empire: the Peace of Westphalia has not occurred" - as something like the following:

```
OR = {
    NOT = { has_dlc = "Art of War" }
    is_part_of_hre = no
    FROM = { is_part_of_hre = no }
    hre_religion_treaty = no
}
```

### Subscopes

Many scopes return multiple subscopes. For example, `every_owned_province = { }` returns every owned province scope. This means any effect within this scope is executed in every province subscope. Likewise for trigger scopes, just with comparison instead.

A quick reference on which scopes operate in this way:

| Scope Prefix | Type | Description |
| --- | --- | --- |
| all_&lt;scope&gt; | Trigger | Requires valid trigger matches for **all** subscopes. |
| any_&lt;scope&gt; | Trigger | Requires valid trigger matches for **one** subscope in the set. |
| every_&lt;scope&gt; | Effect | Applies effects to **all** subscopes. |
| random_&lt;scope&gt; | Effect | Applies effects to **one** random subscope. |

### Limit scope

For all effect scopes, you can nest a `limit = { }` to filter the returned subscopes.

For example, the following returns subscopes of countries that have 3 Stability:

```
every_country = {
    limit = {
        stability = 3
    }
}
```

Trigger scopes are inherently used for filtering, so do not require a limit scope.

### Tradenode scopes

Theoretically tradenode scopes are province scopes. However, in practice you need to be within a tradenode scope to use tradenode effect and trigger scopes.

This means you cannot do this:

```
ROOT = {
    every_privateering_country = {
    
    }
}
```

Rather, you need to do this:

```
ROOT = {
    random_active_trade_node = {
        every_privateering_country = {
            
        }
    }
}
```

## Dual scopes

Dual scopes can be used in both **effect** and **trigger** contexts. However they operate differently in either context.

In an effect scope, a dual scope will act like `every_<scope>` and apply effects to **all** subscopes.

In an trigger scope, a dual scope will act like `any_<scope>` and match for **one** subscope in the set.

You can alter this for dual scopes that return more than one subscope by including the `type = all` line within the dual scope. This will make the dual scope match for **all** subscopes.

```
<region> = {
    
    type = all
}
```

### Country and Province

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| &lt;province id&gt; | `110 = { }` | Refers to the province ids listed /Europa Universalis IV/map/definition.csv | No | Province | 1.1 |
| &lt;tag&gt; | `FRA = { }` | Refers to the country tags listed /Europa Universalis IV/common/country_tags | No | Country | 1.1 |
| &lt;area&gt; | `western_mediterrenean_area = { }` | Refers to any area found in /Europa Universalis IV/map/area.txt | Yes | Province | 1.14 |
| &lt;region&gt; | `france_region = { }` | Refers to any region found in /Europa Universalis IV/map/region.txt | Yes | Province | 1.1 |
| &lt;superregion&gt; | `india_superregion = { }` | Refers to any superregion found in /Europa Universalis IV/map/superregion.txt | Yes | Province | 1.14 (1.15 for trigger) |
| &lt;provincegroup&gt; | `my_prov_group = { }` | Refers to any province group found in /Europa Universalis IV/map/provincegroup.txt | Yes | Province | 1.14 (1.15 for trigger) |
| &lt;continent&gt; | `europe = { }` | Refers to any continent found in /Europa Universalis IV/map/continent.txt | Yes | Province | 1.1 |
| &lt;trade_company&gt; | `trade_company_west_africa = { }` | Refers to any trade company found in /Europa Universalis IV/common/trade_companies/ | Yes | Province | 1.6 |
| &lt;colonial_region&gt; | `colonial_alaska = { }` | Refers to any colonial region found in /Europa Universalis IV/common/colonial_regions/ | Yes | Province | 1.4 |
| &lt;event_target&gt; | `event_target:my_event_target_name = { }` | Refers to the saved event target scope. Potentially can be any scope internally. | Yes | Any | 1.8 |
| emperor | `emperor = { }` | Refers to the country (if it exists) that is currently the Holy Roman Emperor. | No | Country | 1.1 |
| revolution_target | `revolution_target = { }` | Refers to the country (if it exists) that is the current revolution target. | No | Country | 1.1 |
| crusade_target | `crusade_target = { }` | Refers to the country (if it exists) that is the current crusade target. | No | Country | 1.1 |
| papal_controller | `papal_controller = { }` | Refers to the country (if it exists) that is the current papal controller. | No | Country | 1.35 |

### Country

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| colonial_parent | `colonial_parent = { }` | Refers to the country (if it exists) that is the colonial parent of the current country scope. | No | Country | 1.4 |
| overlord | `overlord = { }` | Refers to the country (if it exists) that is the overlord of the current country scope. | No | Country | 1.1 |
| capital_scope | `capital_scope = { }` | Refers to the capital province of the current country scope. | No | Province | 1.1 |

### Province

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| owner | `owner = { }` | Refers to the country that owns the current province scope. | No | Country | 1.1 |
| controller | `controller = { }` | Refers to the country that controls the current province scope. | No | Country | 1.1 |
| sea_zone | `sea_zone = { }` | Refers to the sea province on which the current land province scope has a port. | No | Province | 1.1 |
| tribal_owner | `tribal_owner = { }` | Scopes to the country that has the current province as tribal land | No | Country | 1.32 |

### Trade node

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| most_province_trade_power | `most_province_trade_power = { }` | The country in the trade node that generates the most trade power from provinces. | No | Country | 1.1 |
| strongest_trade_power | `strongest_trade_power = { }` | The country with the most trade power in the node. | No | Country | 1.1 |

## Effect scopes

All effect scopes that potentially match multiple subscopes, plus `if`, can be limited with the `limit = { }` scope within. For example:

```
every_country = { 
    limit = {
        <triggers>
    }
    <effects>
}
```

Scopes that choose one random subscope (e.g. `random_owned_province`) make their choice after applying the limit.

### Country

Used within the country scopes--e.g., `FRA = { }`

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| every_ally | `every_ally = { }` | Scopes to **all** valid countries that meet the triggers in the limit. | Yes | Country | 1.1 |
| every_coalition_member | `every_coalition_member = { }` | Scopes to **all** members of the coalition against the current scope (if any). | Yes | Country | 1.1 |
| every_country | `every_country = { }` | Scopes to **all** countries in the world. Avoid this if you can use something more specific. | Yes | Country | 1.1 |
| every_country_including_inactive | `every_country_including_inactive = { }` | Scopes to **all** country tags, even countries that do not own any provinces on the map. Avoid this if you can use something more specific. | Yes | Country | 1.31.4 |
| every_elector | `every_elector = { }` | Scopes to **all** electors of the HRE. | Yes | Country | 1.1 |
| every_enemy_country | `every_enemy_country = { }` | Scopes to **all** countries that have rivalled the current scope. | Yes | Country | 1.1 |
| every_known_country | `every_known_country = { }` | Scopes to **all** countries that have been discovered by the current scope. | Yes | Country | 1.1 |
| every_local_enemy | `every_local_enemy = { }` | ??? | Yes | Country | 1.1 |
| every_neighbor_country | `every_neighbor_country = { }` | Scopes to **all** countries that share a land/strait border with the current scope. | Yes | Country | 1.1 |
| every_rival_country | `every_rival_country = { }` | Scopes to **all** countries that the current scope has rivalled. | Yes | Country | 1.1 |
| every_subject_country | `every_subject_country = { }` | Scopes to **all** subject nations under the current scope. | Yes | Country | 1.4 |
| every_war_enemy_country | `every_war_enemy_country = { }` | Scopes to **all** countries that are at war with the current scope. | Yes | Country | 1.34 |
| every_federation_member | `every_federation_member = { }` | Scopes to **all** countries in the same federation as the current scope. | Yes | Country |  |
| random_ally | `random_ally = { }` | Scopes to **one** valid country that meet the triggers in the limit. | No | Country | 1.1 |
| random_coalition_member | `random_coalition_member = { }` | Scopes to **one** random member of the coalition against the current scope. | No | Country | 1.1 |
| random_country | `random_country = { }` | Scopes to **one** random country among all countries in the world. Avoid this if you can use something more specific. | No | Country | 1.1 |
| random_elector | `random_elector = { }` | Scopes to **one** random elector of the HRE. | No | Country | 1.1 |
| random_enemy_country | `random_enemy_country = { }` | Scopes to **one** country that has rivalled the current scope. | No | Country | 1.1 |
| random_hired_mercenary_company | `random_hired_mercenary_company = { }`<br> Possible parameters:<br> `template = <string>`<br> Optional: Checks whether the mercenary company uses the specified template.<br> `is_foreign_company = yes`<br> Optional: Checks whether the mercenary company is of foreign origin.<br> `hired_for_months = <int>`<br> Optional: Checks how long the mercenary company has been hired.<br> `has_company_manpower = <int>`<br> Optional: Checks whether the company has X% of its manpower (can be negated by `NOT = { }`).<br> `home_province = { }`<br> Optional: Scopes to the company's home province if existing.<br> `location = { }`<br> Optional: Scopes to the current province location of the company. | Scopes to **one** random mercenary companies currently hired by the current scope. | No | Unit | 1.30 |
| random_known_country | `random_known_country = { }` | Scopes to **one** random country that has been discovered by the current scope. | No | Country | 1.1 |
| random_local_enemy | `random_local_enemy = { }` | ??? | No | Country | 1.1 |
| random_neighbor_country | `random_neighbor_country = { }` | Scopes to **one** random country that shares a land/strait border with the current scope. | No | Country | 1.1 |
| random_rival_country | `random_rival_country = { }` | Scopes to **one** country that the current scope has rivalled. | No | Country | 1.1 |
| random_subject_country | `random_subject_country = { }` | Scopes to **one** random subject country under the current scope. | No | Country | 1.4 |
| random_war_enemy_country | `random_war_enemy_country = { }` | Scopes to **one** random country that is at war with the current scope. | No | Country | 1.34 |
| every_core_province | `every_core_province = { }` | Scopes to **all** provinces that this country has a core on, whether owned or not. | Yes | Province | 1.1 |
| every_heretic_province | `every_heretic_province = { }` | Scopes to **all** provinces whose religion is heretic to the current scope. | Yes | Province | 1.1 |
| every_owned_province | `every_owned_province = { }` | Scopes to **all** provinces the current scope owns. | Yes | Province | 1.1 |
| every_owned_or_subject_province | `every_owned_or_subject_province = { }` | Scopes to **all** provinces the current scope or its subjects own. | Yes | Province |  |
| every_owned_or_non_tributary_subject_province | `every_owned_or_non_tributary_subject_province = { }` | Scopes to **all** provinces the current scope or its non-tributary subjects own. | Yes | Province |  |
| every_province | `every_province = { }` | Scopes to **all** provinces in the world.<br>**Note:** executing effects on every province without a limit will cause slowdown in game. Use something more specific if you can. | Yes | Province | 1.1 |
| random_core_province | `random_core_province = { }` | Scopes to **one** random province that the current scope has a core on, whether owned or not. | No | Province | 1.1 |
| random_heretic_province | `random_heretic_province = { }` | Scopes to **one** random province whose religion is heretic to the current scope. | No | Province | 1.1 |
| random_owned_area | `random_owned_area = { }` | Scopes to **one** valid area that meet the triggers in the limit. | No | Province | 1.18 |
| random_owned_province | `random_owned_province = { }` | Scopes to **one** random province the current scope owns. | No | Province | 1.1 |
| random_owned_or_subject_province | `random_owned_or_subject_province = { }` | Scopes to **one** random province the current scope or its subjects own. | No | Province |  |
| random_owned_or_non_tributary_subject_province | `random_owned_or_non_tributary_subject_province = { }` | Scopes to **one** random province the current scope or its non-tributary subjects own. | No | Province |  |
| random_active_trade_node | `random_active_trade_node = { }` | Scopes to **one** valid tradenode (province) that meet the triggers in the limit.<br>Active means the current scope is interacting with the trade node in some way. | No | Province | 1.18 |
| random_trade_node | `random_trade_node = { }` | Scopes to **one** random trade node. | No | Province | 1.1 |
| home_trade_node_effect_scope | `home_trade_node_effect_scope = { }` | Scopes to the trade node where the country has its main trading port. | No | Province |  |
| every_capital_province | `every_capital_province = { }` | Scopes to **all** capital provinces in the world. | Yes | Province | 1.34 |
| random_capital_province | `random_capital_province = { }` | Scopes to **one** random capital province. | No | Province | 1.34 |
| every_claimed_province | `every_claimed_province = { }` | Scopes to **all** provinces claimed by the current country scope. | Yes | Province | 1.34 |
| random_claimed_province | `random_claimed_province = { }` | Scopes to **one** random province claimed by the current country scope. | No | Province | 1.34 |

### Province

Used within the province scopes--e.g., `capital_scope = { }`. These generally only select land provinces.

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| every_empty_neighbor_province | `every_empty_neighbor_province = { }` | Scopes to **all** provinces sharing a land/strait border with the current scope that are colonizable and uncolonized. | No | Province | 1.1 |
| every_neighbor_province | `every_neighbor_province = { }` | Scopes to **all** provinces sharing a land/strait border with the current scope.<br>Does not include empty provinces. May also be used within country scope to specify all provinces which border the current scope. | No | Province | 1.1 |
| every_province_in_state | `every_province_in_state = { }` | Scopes to **all** provinces in the same state (Does not apply to provinces in territories, if you want to apply in territories, then use area = { limit = { owned_by = ROOT } ... }). | No | Province | 1.20 |
| random_empty_neighbor_province | `random_empty_neighbor_province = { }` | Scopes to **one** random province sharing a land/strait border with the current scope that is colonizable and uncolonized. | No | Province | 1.1 |
| random_neighbor_province | `random_neighbor_province = { }` | Scopes to **one** random province sharing a land/strait border with the current scope.<br>Does not include empty provinces. | No | Province | 1.1 |
| random_province_in_state | `random_province_in_state = { }` | Scopes to **one** random province in the same state as the current scope. | No | Province | 1.20 |
| random_area_province | `random_area_province = { }` | Scopes to **one** random province in the same area as the current scope. | No | Province | 1.35 |
| random_province | `random_province = { }` | Scopes to **one** random province among all provinces in the world. | No | Province | 1.1 |
| every_core_country | `every_core_country = { }` | Scopes to **all** countries that have a core on the current scope, whether existing or not. | Yes | Country | 1.1 |
| random_core_country | `random_core_country = { }` | Scopes to **one** random country that has a core on the current scope, whether existing or not. | No | Country | 1.1 |
| area | `area = { }` | Refers to all provinces in the area that the current province scope is in. | Yes | Province | 1.14 |
| region | `region = { }` | Refers to all provinces in the region that the current province scope is in. | Yes | Province | 1.14 |

### Tradenode

Used within the tradenode scopes--e.g., `random_active_trade_node = { }`

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| every_privateering_country | `every_privateering_country = { }` | Scopes to **all** countries that are sending privateers to the current scope. | Yes | Country | 1.6 |
| random_privateering_country | `random_privateering_country = { }` | Scopes to **one** random country that is sending privateers to the current scope. | No | Country | 1.6 |
| every_trade_node_member_country | `every_trade_node_member_country = { }` | Scopes to **all** countries that own a province in the current scope. | Yes | Country | 1.1 |
| random_trade_node_member_country | `random_trade_node_member_country = { }` | Scopes to **one** random country that owns a province in the current scope. | No | Country | 1.1 |
| every_trade_node_member_province | `every_trade_node_member_province = { }` | Scopes to **all** provinces in the current trade node. | Yes | Province | 1.1 |
| random_trade_node_member_province | `random_trade_node_member_province = { }` | Scopes to **one** random province in the current trade node. | No | Province | 1.1 |

### Unit

Used within the unit scopes.

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| unit_owner | `unit_owner = { }` | Scopes to the owner of the unit. | No | Country | 1.1 |
| enemy_unit | enemy_unit = { } | Scopes to units that are considered enemies. Only used within `on_battle_won_unit` and `on_battle_lost_unit` on actions. | No | Unit | 1.1 |
| location | location = { } | Scopes to the unit's current location. | No | Province | 1.30 |

### Missions

Only available in missions found in /Europa Universalis IV/missions.

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| every_target_province | `every_target_province = { }` | Scopes to **all** provinces among those specified as targets in the mission. | Yes | Province | 1.1 |
| random_target_province | `random_target_province = { }` | Scopes to **one** random province among those specified as targets in the mission. | No | Province | 1.1 |

## Trigger scopes

### Country

Used within the country scopes--e.g., `FRA = { }`

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| any_army | `any_army = { }` | Scopes to **all** armies currently fielded by the current scope. | No | Unit | 1.1 |
| all_ally | `all_ally = { }` | Scopes to **all** valid countries that meet the triggers. | Yes | Country | 1.1 |
| all_coalition_member | `all_coalition_member = { }` | Scopes to **all** members of the coalition against the current scope (if any). | Yes | Country | 1.1 |
| all_country | `all_country = { }` | Scopes to **all** countries in the world excluding your own country. Avoid this if you can use something more specific. | Yes | Country | 1.1 |
| all_countries_including_self | `all_countries_including_self = { }` | Scopes to **all** countries in the world including your own country. Avoid this if you can use something more specific. | Yes | Country | 1.26 |
| all_elector | `all_elector = { }` | Scopes to **all** electors of the HRE | Yes | Country | 1.1 |
| all_enemy_country | `all_enemy_country = { }` | Scopes to **all** countries that have rivalled the current scope. | Yes | Country | 1.1 |
| all_known_country | `all_known_country = { }` | Scopes to **all** countries that have been discovered by the current scope. | Yes | Country | 1.1 |
| all_local_enemy | `all_local_enemy = { }` | ??? | Yes | Country | 1.1 |
| all_neighbor_country | `all_neighbor_country = { }` | Scopes to **all** countries that own a province that shares a land/strait border with a province owned by the current scope. | Yes | Country | 1.1 |
| all_rival_country | `all_rival_country = { }` | Scopes to **all** countries that the current scope has rivalled. | Yes | Country | 1.1 |
| all_subject_country | `all_subject_country = { }` | Scopes to **all** subject countries under the current scope. | Yes | Country | 1.4 |
| all_war_enemy_countries | `all_war_enemy_countries = { }` | Scopes to **all** countries that are at war with the current scope. | Yes | Country | 1.34 |
| all_federation_members | `all_federation_members = { }` | Scopes to **all** countries in the same federation as the current scope. | Yes | Country |  |
| all_core_province | `all_core_province = { }` | Scopes to **all** provinces that the current scope has a core on, whether owned or not. | Yes | Province | 1.1 |
| all_heretic_province | `all_heretic_province = { }` | Scopes to **all** provinces whose religion is heretic to the current scope. | Yes | Province | 1.1 |
| all_owned_province | `all_owned_province = { }` | Scopes to **all** provinces owned by the current scope. | Yes | Province | 1.1 |
| all_owned_or_subject_province | `all_owned_or_subject_province = { }` | Scopes to **all** provinces owned by the current scope or its subjects. | Yes | Province |  |
| all_owned_or_non_tributary_subject_province | `all_owned_or_non_tributary_subject_province = { }` | Scopes to **all** provinces owned by the current scope or its non-tributary subjects. | Yes | Province |  |
| all_province | `all_province = { }` | Scopes to **all** provinces in the world. Avoid this if you can use something more specific. | Yes | Province | 1.1 |
| all_state_province | `all_state_province = { }` | Scopes to **all** provinces in states of the current scope. | Yes | Province | 1.20 |
| all_states | `all_states = { }` | Scopes to **all** states of the current scope. | Yes | Province | 1.20 |
| all_active_trade_node | `all_active_trade_node = { }` | Scopes to **all** active trade nodes. | Yes | Province | 1.18 |
| all_trade_node | `all_trade_node = { }` | Scopes to **all** trade nodes. | Yes | Province | 1.1 |
| any_ally | `any_ally = { }` | Scopes to **one** valid country that meet the triggers. | No | Country | 1.1 |
| any_coalition_member | `any_coalition_member = { }` | Scopes to **one** member of the coalition against the current scope. | No | Country | 1.1 |
| any_country | `any_country = { }` | Scopes to **one** country among all countries in the world. Avoid this if you can use something more specific. | No | Country | 1.1 |
| any_elector | `any_elector = { }` | Scopes to **one** elector of the HRE. | No | Country | 1.1 |
| any_enemy_country | `any_enemy_country = { }` | Scopes to **one** country that has rivalled the current scope. | No | Country | 1.1 |
| any_known_country | `any_known_country = { }` | Scopes to **one** country that has been discovered by the current scope. | No | Country | 1.1 |
| any_local_enemy | `any_local_enemy = { }` | ??? | No | Country | 1.1 |
| any_neighbor_country | `any_neighbor_country = { }` | Scopes to **one** country sharing a land/strait border with the current scope. | No | Country | 1.1 |
| any_rival_country | `any_rival_country = { }` | Scopes to **one** country that the current scope has rivalled. | No | Country | 1.1 |
| any_subject_country | `any_subject_country = { }` | Scopes to **one** subject country under the current scope. | No | Country | 1.4 |
| any_war_enemy_country | `any_war_enemy_country = { }` | Scopes to **one** country that is at war with the current scope. | No | Country | 1.34 |
| any_federation_members | `any_federation_members = { }` | Scopes to **one** country that is in the same federation as the current scope. | No | Country |  |
| any_core_province | `any_core_province = { }` | Scopes to **one** province that the current scope has a core on, whether owned or not. | No | Province | 1.1 |
| any_heretic_province | `any_heretic_province = { }` | Scopes to **one** province whose religion is heretic to the current scope. | No | Province | 1.1 |
| any_hired_mercenary_company | `any_hired_mercenary_company = { }`<br> Possible parameters:<br> `template = <string>`<br> Optional: Checks whether the mercenary company uses the specified template.<br> `is_foreign_company = yes`<br> Optional: Checks whether the mercenary company is of foreign origin.<br> `hired_for_months = <int>`<br> Optional: Checks how long the mercenary company has been hired.<br> `has_company_manpower = <int>`<br> Optional: Checks whether the company has X% of its manpower (can be negated by `NOT = { }`).<br> `home_province = { }`<br> Optional: Scopes to the company's home province if existing.<br> `location = { }`<br> Optional: Scopes to the current province location of the company. | Scopes to **one** mercenary companies currently hired by the current scope. | No | Unit | 1.30 |
| any_owned_province | `any_owned_province = { }` | Scopes to **one** province owned by the current scope. | No | Province | 1.1 |
| any_owned_or_subject_province | `any_owned_or_subject_province = { }` | Scopes to **one** province owned by the current scope or its subjects. | No | Province |  |
| any_owned_or_non_tributary_subject_province | `any_owned_or_non_tributary_subject_province = { }` | Scopes to **one** province owned by the current scope or its non-tributary subjects. | No | Province |  |
| any_province | `any_province = { }` | Scopes to **one** province from among all provinces in the world. Avoid this if you can use something more specific. | No | Province | 1.1 |
| any_state | `any_state = { }` | Scopes to **one** state of the current country. | No | Province | 1.20 |
| any_active_trade_node | `any_active_trade_node = { }` | Scopes to **one** valid tradenode (province) that meet the triggers.<br>Note: will return true if a merchant is placed, even without explicit triggers. | No | Province | 1.18 |
| any_trade_node | `any_trade_node = { }` | Scopes to **one** trade node among all trade nodes in the world. | No | Province | 1.1 |
| home_trade_node | `home_trade_node = { }` | Scopes to the trade node containing the current scope's main trade port. | No | Province | 1.1 |
| any_great_power | `any_great_power = { }` | Scopes to **one** great power among all great powers in the world **including** the ROOT country. | No | Country | 1.30 |
| any_other_great_power | `any_other_great_power = { }` | Scopes to **one** great power among all great powers in the world **except** the ROOT country. | No | Country | 1.30 |
| all_capital_provinces | `all_capital_provinces = { }` | Scopes to **all** capital provinces in the world. | Yes | Province | 1.34 |
| any_capital_province | `any_capital_province = { }` | Scopes to **one** capital province among all capitals in the world. | No | Province | 1.34 |
| all_claimed_provinces | `all_claimed_provinces = { }` | Scopes to **all** claimed provinces of the current country scope. | Yes | Province | 1.34 |
| any_claimed_province | `any_claimed_province = { }` | Scopes to **one** province claimed by the current country scope. | No | Province | 1.34 |
| any_tribal_land | `any_tribal_land = { }` | Scopes to tribal land provinces of the country | No | Province | 1.32 |

### Province

Used within the province scopes—e.g., `capital_scope = { }`

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| all_empty_neighbor_province | `all_empty_neighbor_province = { }` | Scopes to **all** provinces sharing a land/strait border with the current scope that are colonizable and uncolonized. | Yes | Province | 1.1 |
| all_province_in_state | `all_province_in_state = { }` | Scopes to **all** provinces in the same state as the current scope. | Yes | Province | 1.20 |
| all_neighbor_province | `all_neighbor_province = { }` | Scopes to **all** provinces sharing a land/strait border with the current scope. | Yes | Province | 1.1 |
| any_empty_neighbor_province | `any_empty_neighbor_province = { }` | Scopes to **one** province sharing a land/strait border with the current scope that is colonizable and uncolonized. | No | Province | 1.1 |
| any_province | `any_province = { }` | Scopes to **one** province among all provinces in the world. Avoid this if you can use something more specific. | No | Province | 1.1 |
| any_province_in_state | `any_province_in_state = { }` | Scopes to **one** province in the same state as the current scope. | No | Province | 1.20 |
| any_friendly_coast_border_province | `any_friendly_coast_border_province = { }` | Scopes to **one** province that shares a border or sea zone with the current scope that is friendly to the current scope (meaning its owner is the same or has positive relations). | No | Province | 1.18 |
| any_neighbor_province | `any_neighbor_province = { }` | Scopes to **one** province that shares a border with the current scope. May also be used within country scope to specify any province which borders the current scope. | No | Province | 1.1 |
| all_core_country | `all_core_country = { }` | Scopes to **all** countries that have a core on the current scope, whether existing or not. | Yes | Country | 1.1 |
| any_core_country | `any_core_country = { }` | Scopes to **one** country that has a core on the current scope, whether existing or not. | No | Country | 1.1 |
| area_for_scope_province | `area_for_scope_province = { }` | Scopes to the area that the current province scope is in. Used with `type = all` when you want to target all provinces of an area. | No | Province | 1.14 |
| region_for_scope_province | `region_for_scope_province = { }` | Scopes to the region that the current province scope is in. Used with `type = all` when you want to target all provinces of a region. | No | Province | 1.14 |
| colonial_region_for_scope_province | `colonial_region_for_scope_province = { }` | Scopes to the colonial region that the current province scope is in. Used with `type = all` when you want to target all provinces of a colonial region. | No | Province | 1.30 |

### Trade node

Used within the trade node scopes—e.g., `any_active_trade_node = { }`

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added |
| --- | --- | --- | --- | --- | --- |
| all_privateering_country | `all_privateering_country = { }` | Scopes to **all** countries that are sending privateers to the current scope. | Yes | Country | 1.6 |
| all_trade_node_member_country | `all_trade_node_member_country = { }` | Scopes to **all** countries that own a province in the current trade node. | Yes | Country | 1.1 |
| any_privateering_country | `any_privateering_country = { }` | Scopes to **one** country that is sending privateers to the current scope. | Yes | Country | 1.6 |
| any_trade_node_member_country | `any_trade_node_member_country = { }` | Scopes to **one** country that owns a province in the current trade node. | Yes | Country | 1.1 |
| all_trade_node_member_province | `all_trade_node_member_province = { }` | Scopes to **all** provinces in the current trade node. | No | Province | 1.1 |
| any_trade_node_member_province | `any_trade_node_member_province = { }` | Scopes to **one** province in the current trade node. | No | Province | 1.1 |

## Removed scopes

| Name | Example | Description | Version Removed | Alternatives |
| --- | --- | --- | --- | --- |
| every_trade_node | `every_trade_node = { }` | Scopes to **all** trade nodes. | 1.30 | Province group of one trade node member each, or loop with random_trade_node |

### Missions

They were only available in old-style missions found in /Europa Universalis IV/missions. These types of missions were removed in patch 1.25

| Name | Example | Description | Multiple Subscopes | Changes Scope To | Version Added | Version Removed |
| --- | --- | --- | --- | --- | --- | --- |
| all_target_province | `all_target_province = { }` | Scopes to **all** provinces specified as a target in the mission. | Yes | Province | 1.1 | 1.25 |
| any_target_province | `any_target_province = { }` | Scopes to **one** province specified as a target in the mission. | Yes | Province | 1.1 | 1.25 |

## References

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • Scopes • [Variables](variables.md) • [Localisation](localisation.md) • [Customizable localization](customizable-localization.md) • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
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
