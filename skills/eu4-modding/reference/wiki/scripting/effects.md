---
title: Effects
source: https://eu4.paradoxwikis.com/Effects
category: scripting
description: "Documents effects, the commands used to dynamically change game state within a specific scope."
---

# Effects

: *This page deals with the effect commands used for modding. [Console commands](../meta/console-commands.md) are ingame commands.*

**Effects** are used in order to affect the game dynamically from within a specific scope.

## Dual scope

These effects can be used in either country or province scope.

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| set_global_flag | `<flag>`<br>A unique string to identify the global flag with. | `set_global_flag = my_flag` <br> `set_global_flag = my_flag@ROOT` <br> `set_global_flag = my_flag@event_target:name` | Defines a global flag. | Flags can be appended with scopes or event targets | 1.1 |
| clr_global_flag | `<flag>`<br>The unique string of a global flag to clear. | `clr_global_flag = my_flag` | Clears a defined global flag. |  | 1.1 |
| custom_tooltip | `<string>`<br>An localized string to display in the tooltip | `custom_tooltip = my_tooltip_tt` | Displays a localized key in the effect tooltip. |  | 1.1 |
| log | `<string>`<br>An string to in the game.log | `log = "myVariable: [Root.myVariable.GetValue]"` | Displays a string in the game.log when executed. | Accepts all localization commands (i.e. [Root.GetName], etc.). Does not work in scripted effects unless you use a localisation key instead of raw text as the argument. | 1.37 |
| save_event_target_as | `<string>`<br>A unique string to identify the event target with. | capital_scope = { save_event_target_as = my_province } | Saves the current scope as a key. Is cleared once execution ends (i.e. end of event). | Use event_target:&lt;key&gt; to access the scope. | 1.8 |
| save_global_event_target_as | `<string>`<br>A unique string to identify the global event target with. | random_country = { save_global_event_target_as = my_country } | Saves the current scope as a key. Persists after execution until cleared via effect. | Use event_target:&lt;key&gt; to access the scope. | 1.8 |
| clear_global_event_target | `<string>`<br>The unique string of the global event target to clear. | `clear_global_event_target = my_country` | Clears a specific global event target. |  | 1.8 |
| clear_global_event_targets | `yes`<br>Boolean. | `clear_global_event_targets = yes` | Clears all global event targets. |  | 1.8 |
| show_ambient_object | `<string>`<br>The unique string of the ambient object to show. | `show_ambient_object = nammi2_hagia_sophia_minarets_entity` | Displays a hidden ambient object from the `map/ambient_objects.txt` file. |  | 1.19 |
| hide_ambient_object | `<string>`<br>The unique string of the ambient object to hide. | `hide_ambient_object = nammi2_hagia_sophia_minarets_entity` | Hides a visible ambient object from the `map/ambient_objects.txt` file. |  | 1.19 |
| enable_council | `yes`<br>Boolean | `enable_council = yes` | Starts the Council of Trent. |  | 1.30 |
| finish_council | `yes`<br>Boolean | `finish_council = yes` | Ends the Council of Trent. |  | 1.30 |

## Country scope

The effects can only be used when in a country scope.

### General

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| country_event | `id = <id>`<br> The event id to fire.<br> `days = <days>`<br> Optional. The number of days to wait after the effect is executed to fire the event.<br> `random = <days>`<br> Optional. The max number of additional days that can be added to the *days* parameter for randomness.<br> `tooltip = <string>`<br> Optional. The tooltip to display in the effect tooltip *country_event* is used in. | country_event = { id = celestial_empire_events.1 days = 30 random = 15 tooltip = CELESTIAL_EMPIRE_TOOLTIP } | Fire a country event for the current country scope. | You cannot fire the same event within itself with a delay of 0. | 1.1 |
| add_country_modifier | `name = <name>`<br> The event modifier to add.<br> `duration = <days>`<br> Optional. The number of days to add the country modifier for. -1 means until the end of the game.<br> `hidden = yes`<br> Optional. Whether the country modifier is hidden in the government view.<br> `desc = <string>`<br> Optional. The string used to override the automatic duration string. | add_country_modifier = { name = the_proper_old_ways duration = -1 desc = PROPER_OLD_WAYS_DESC_TOOLTIP hidden = yes } | Adds an event modifier to the current scope as a country modifier. | `duration` is optional, but the modifier will be removed after one day if it is not used. | 1.1 |
| extend_country_modifier | `name = <name>`<br> The event modifier to extend.<br> `duration = <days>`<br> The number of days to extend the country modifier for. -1 means until the end of the game.<br> | extend_country_modifier = { name = the_proper_old_ways duration = 365 } | Extends an existing event modifier upon the current scope for the specified duration. |  | 1.35 |
| remove_country_modifier | `<modifier>`<br> The event modifier to remove. | `remove_country_modifier = the_proper_old_ways` | Removes an already assigned country modifier from the current scope. | Can also be used to remove ruler modifier. | 1.1 |
| set_country_flag | `<flag>`<br>A unique string to identify the country flag with. | `set_country_flag = my_flag` <br> `set_country_flag = my_flag@ROOT` <br> `set_country_flag = my_flag@event_target:name` | Defines a country flag for the current scope. | Flags can be appended with scopes or event targets | 1.1 |
| clr_country_flag | `<flag>`<br>The unique string of a country flag to clear. | `clr_country_flag = my_flag` | Clears a defined country flag for the current scope. |  | 1.1 |
| change_tag | `<scope>`<br> The scope to change to. | `change_tag = FRA`<br>`change_tag = ROOT`<br>`change_tag = event_target:my_country` | Changes current scope to &lt;scope&gt; tag. |  | 1.1 |
| switch_tag | `<scope>`<br> The scope to switch to. | `switch_tag = FRA`<br>`switch_tag = ROOT`<br>`switch_tag = event_target:my_country` | Switches the player view to &lt;scope&gt; tag. Original country becomes controlled by AI. |  | 1.8 |
| change_graphical_culture | `<gfxculture>`<br> The graphical culture to assign. | `change_graphical_culture = westerngfx` | Changes the current scope's graphical culture. Graphical culture determines the unit models, advisor portraits, etc. that a country uses. | Graphical cultures are found in /Europa Universalis IV/common/graphicalculturetype.txt. | 1.11 |
| override_country_name | `<string>`<br> The localisation key to assign. | `override_country_name = KINGDOM_OF_GOD` | Changes the country name of current scope to &lt;string&gt;. |  | 1.30 |
| restore_country_name | `yes`<br> Boolean. | `restore_country_name = yes` | Restores the country name of current scope to its original. |  | 1.30 |
| change_country_color | `color = { <red> <green> <blue> }`<br> The RGB value to change to.<br> `country = <scope>`<br> The country who's color should be used. | change_country_color = { color = { 100 100 100 } } `change_country_color = { country = ROOT }` | Changes the country color of current scope to the specified color or to the color of the specified country. | Either `country` *or* `color` must be used, but not both. Can be used with `set_country_flag = has_overriden_color_flag`to enable the "Restore our Color" decision. | 1.35 |
| restore_country_color | `yes`<br>Boolean. | `restore_country_color = yes` | Restores the country color of the current scope to its original. |  |  |
| add_adm_power | `<int>`<br> The amount of power to add. | `add_adm_power = 100` | Adds administrative power to the current scope. |  | 1.1 |
| add_dip_power | `<int>`<br> The amount of power to add. | `add_dip_power = 100` | Adds diplomatic power to the current scope. |  | 1.1 |
| add_mil_power | `<int>`<br> The amount of power to add. | `add_mil_power = 100` | Adds military power to the current scope. |  | 1.1 |
| set_saved_name | `key = <string>`<br> The key that holds the name.<br> `type = advisor / simple`<br> The name generation type. Advisor draws from namelist, simple utilises name parameter.<br> `name = <string>`<br> The name to hold in the key. Only used with the *simple* type.<br> `scope = <scope>`<br> The country scope to draw the namelist from. Only used with the *advisor* type.<br> | **Simple:**<br> set_saved_name = { key = simple_name type = simple name = "My Simple Name" } define_ruler = { name = simple_name } **Advisor:**<br> set_saved_name = { key = noble_zealot type = advisor scope = ROOT } spawn_rebels = { size = 1 leader = noble_zealot type = religious_rebels } | Saves a name to a unique key for usage in other effects. | Usable with *define_admiral*, *define_explorer*, *define_conquistador*, *define_general*, *define_ruler*, *define_consort*, *define_heir*, *define_advisor* and *spawn_rebels*. | 1.23 |
| clear_saved_name | `<key>`<br> The name key to clear. | `clear_saved_name = noble_zealot` | Clears a saved name key. | Use this after using the saved name in an effect. | 1.23 |
| change_innovativeness | `<int>` The amount of innovativeness added. | `change_innovativeness = 3` | Adds innovativeness to the current scope. | Range [-100.0, 100.0]<br> capped to [0.0, 100.0] | 1.25 |
| complete_mission | `<key>` The identifier of the mission. | `complete_mission = expand_country_mission` | Marks a mission as completed. | Mission rewards are not given when using this effect. Instead, the mission is simply marked as complete. It will count towards any missions that require it, and it will count as completed in the `mission_completed` trigger. | 1.25 |
| swap_non_generic_missions | `yes`<br>Boolean. | `swap_non_generic_missions = yes` | Reloads the mission tree. Useful for flag-based mission trees. |  | ? |
| adm_power_cost | `<int>`<br> The amount of power to scale and then subtract. | `adm_power_cost = 100` | Scales the amount with the power cost modifier, then takes administrative power from the current scope. |  | 1.27 |
| dip_power_cost | `<int>`<br> The amount of power to scale and then subtract. | `dip_power_cost = 100` | Scales the amount with the power cost modifier, then takes diplomatic power from the current scope. |  | 1.27 |
| mil_power_cost | `<int>`<br> The amount of power to scale and then subtract. | `mil_power_cost = 100` | Scales the amount with the power cost modifier, then takes military power from the current scope. |  | 1.27 |
| remove_country | `yes` Boolean | remove_country = yes | The current country scope gets removed from existence. | All of the current country scope's provinces become uncolonized, all its subjects become independent, and all its units are disbanded. | 1.35 |
| play_sound | `<identifier>` | play_sound = heir_die | Plays a sound file. | Sound names are found in /Europa Universalis IV/sound/all_sounds.asset. | 1.36 |

### Economy

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_years_of_income | `<float>`<br> The amount of income to add or subtract. | `add_years_of_income = 0.5` | Adds ducats equal to the years of income defined. | *1* is equal to 1 year of income, based on a country's current monthly income. | 1.1 |
| add_treasury | `<int>`<br> The amount of ducats to add or subtract. | `add_treasury = 50` | Adds ducats to the current scope. |  | 1.1 |
| add_inflation | `<float>`<br> The amount of inflation to add or subtract. | `add_inflation = 2` | Adds inflation to the current scope. |  | 1.1 |
| add_mercantilism | `<int>`<br> The amount of mercantilism to add or subtract. | `add_mercantilism = 2` | Adds mercantilism to the current scope. |  | 1.1 |
| add_owned_provinces_development_ducats | `multiplier = <int>`<br> `age_multiplier = <int>`<br> `trigger = <scope>`<br> `custom_tooltip = <string>` | add_owned_provinces_development_ducats = { multiplier = 2 age_multiplier = 1 trigger = { culture = english } custom_tooltip = ENGLISH_CULTURE_PROV_TT } | Adds money scaling with the development of the current country's provinces multiplied by `multiplier`and `age_multiplier`. | `trigger`controls which provinces are taken into consideration. | 1.35 |
| add_owned_provinces_development_manpower | `multiplier = <int>`<br> `age_multiplier = <int>`<br> `trigger = <scope>`<br> `custom_tooltip = <string>` | add_owned_provinces_development_manpower = { multiplier = 2 age_multiplier = 1 trigger = { culture = english } custom_tooltip = ENGLISH_CULTURE_PROV_TT } | Adds manpower scaling with the development of the current country's provinces multiplied by `multiplier`and `age_multiplier`. | `trigger`controls which provinces are taken into consideration. | 1.35 |
| add_tariff_value | `<float>`<br> The amount of tariff value to add or subtract. | `add_tariff_value = 0.1` | Adds tariff value to the current scope. | Tariff value is the ducats sent to an overlord by subjects such as colonial nations. | 1.4 |
| loan_size | `<unsigned char>`<br> The value to change to. | `loan_size = 6` | Changes the loan size of the current scope. | Loan size is equal to floor(loan_size × (1/12) × total development) × (1 + trade efficiency from diplomatic technology), with the default value of loan_size being 6. Warning: This effect does not change the amount of ducats the nation gets from Debasing Currency, that value is hardcoded. Warning: The game stores this value as a single byte, which means only values between 0 and 255 will work properly. Trying to input, say, 270, will have the game treat it as 14 (because 270 modulo 256 = 14). | 1.1 |
| change_price | `trade_goods = <tradegood>`<br> The trade good to change.<br> `key = <string>`<br> The localisation key to display in the Trade Good's price tooltip.<br> `value = <float>`<br> The percentage to change the value by.<br> `duration = <days>`<br> The duration for the value to stay changed for. | change_price = { trade_goods = grain key = grain_shortage value = 0.5 duration = 3650 } | Changes the price of a trade good globally. | Tradegood prices are found in /Europa Universalis IV/common/prices/*.txt<br> The new price is the base price + (base price * value)<br> *duration* accepts -1 for unlimited duration. | 1.8 |
| add_loan | `interest_modifier = <value>` Additive interest modifier. `fixed_interest = <value>` optional, the loan uses this interest amount `duration = <integer>` The duration in months. | add_loan = { interest_modifier = -0.5 fixed_interest = 1.5 duration = 60 } | Takes a loan for the current scope. |  | 1.26 |
| raise_war_taxes | `yes` Boolean | raise_war_taxes = yes | Raises war taxes without spending military power |  | 1.26 |
| add_years_of_owned_provinces_production_income | `years = <value>` Years of production income to grant. `trigger = <scope>` Which provinces to include for the production income calculation. `custom_tooltip = <string>` The tooltip to display for this effect | add_years_of_owned_provinces_production_income = { years = 8 trigger = { OR = { trade_goods = cloth trade_goods = silk } } custom_tooltip = MONOPOLY_INCOME_CLOTH_DESC } | Grants the current scope immediate ducats based on the production income of the specified provinces over the specified duration. |  | 1.30 |
| add_years_of_owned_provinces_manpower | `years = <value>` Years of manpower to grant. `trigger = <scope>` Which provinces to include for the manpower calculation. `custom_tooltip = <string>` The tooltip to display for this effect | add_years_of_owned_provinces_manpower = { years = 4 trigger = { religion = ROOT has_tax_building_trigger = yes } custom_tooltip = liv_land_of_churches_tt } | Grants the current scope immediate manpower based on the manpower generation of the specified provinces over the specified duration. |  | 1.34 |
| add_years_of_owned_provinces_sailors | `years = <value>` Years of sailors to grant. `trigger = <scope>` Which provinces to include for the sailors calculation. `custom_tooltip = <string>` The tooltip to display for this effect | add_years_of_owned_provinces_sailors = { years = 10 trigger = { culture_group = iberian } custom_tooltip = "Gain 10 years of Iberian sailors" } | Grants the current scope immediate sailors based on the sailor generation of the specified provinces over the specified duration. |  | 1.34 |
| set_bankruptcy | `<scope>`<br> The scope to make bankrupt | set_bankruptcy = FRA | Makes the specified country go bankrupt. |  | 1.34 |

### Trade

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| steer_trade | `<scope>`<br> | `steer_trade = FRA` | The current country scope steers trade power to the specified country scope. |  | 1.35 |

### Government

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_absolutism | `<int>`<br> The amount of absolutism to add or subtract. | `add_absolutism = 10` | Adds absolutism to the current scope. | No effect if Absolutism isn't active. | 1.20 |
| add_government_reform | `<reform>`<br> The name of the reform to enact. | `add_government_reform = revolutionary_empire_reform` | If Dharma.png Dharma is active, enacts a government reform, replacing any existing reform at the same tier. If Dharma is *not* active, changes to the legacy government type that this reform has listed as its `legacy_equivalent`. |  | 1.26 |
| remove_government_reform | `<reform>`<br> The name of the reform to remove. | `remove_government_reform = revolutionary_empire_reform` | If Dharma.png Dharma is active, removes a government reform. If this reform was not in the highest achieved reform tier, the country can pick a new reform for free. | No effect if Dharma isn't active. | 1.26 |
| change_government_reform_progress | `<int>`<br> The amount of reform progress to add or subtract. | `change_government_reform_progress = 100` | Adds reform progress to the current scope. |  | 1.26 |
| lose_reforms | `<int>`<br>The number of the reforms to remove. | `lose_reforms = 2` | Removes government reforms from the current scope. |  |  |
| add_legitimacy | `<int>`<br> The amount of legitimacy to add or subtract.<br> `<scope>`<br> The amount of legitimacy to add or subtract, taking the value from the scope's current value.<br> | `add_legitimacy = 10`<br>`add_legitimacy = CAS` | Adds legitimacy to the current scope. | No effect if not a government *monarchy*. | 1.1 |
| add_republican_tradition | `<int>`<br> The amount of republican tradition to add or subtract.<br> | `add_republican_tradition = 10` | Adds republican tradition to the current scope. | No effect if not a government using *republic*. | 1.1 |
| add_scaled_republican_tradition | `<int>`<br> The amount of republican tradition to add or subtract.<br> | `add_scaled_republican_tradition = 10` | Adds republican tradition to the current scope. | Scales to the government's election cycle duration.<br>No effect if not a government using *republic*. | 1.7 |
| add_devotion | `<int>`<br> The amount of devotion to add or subtract.<br> | `add_devotion = 10` | Adds devotion to the current scope. | No effect if not a government using *has_devotion*. | 1.12 |
| add_horde_unity | `<int>`<br> The amount of horde unity to add or subtract.<br> | `add_horde_unity = 10` | Adds horde unity to the current scope. | No effect if not a government using *nomad*. | 1.14 |
| add_meritocracy | `<int>`<br> The amount of meritocracy to add or subtract.<br> | `add_meritocracy = 10` | Adds meritocracy to the current scope. | No effect if not a government using *has_meritocracy*. | 1.20 |
| set_meritocracy | `<int>`<br> The amount of meritocracy to set.<br> | `set_meritocracy = 10` | Sets the current meritocracy for the current scope. | No effect if not a government using *has_meritocracy*. | 1.20 |
| add_revolutionary_zeal | `<int>`<br> The amount of revolutionary zeal to add or subtract.<br> | `add_revolutionary_zeal = 10` | Adds revolutionary zeal to the current scope. | No effect if not a government using *revolutionary zeal*. | 1.30 |
| adopt_reform_progress | `<scope>`<br> Adopts the government reform progress from the target country scope.<br> | `adopt_reform_progress = FROM` | Adopts the government reform progress from the target country scope. | Used when the Papal States is released. | ??? |
| change_statists_vs_orangists | `<int>`<br> The amount of swing towards statists or orangists.<br> | `change_statists_vs_orangists = 0.1` | Changes the Organist-Statist balance. | Positive moves towards Orangist, negative moves towards Statists. In percent form. | 1.7 |
| change_statists_vs_monarchists | `<int>`<br> The amount of swing towards statists or monarchists.<br> | `change_statists_vs_monarchists = 0.1` | Changes the Monarchist-Statist balance. | Positive moves towards Monarchist, negative moves towards Statists. In percent form. |  |
| change_government | `<government>`<br> The government to change to. | `change_government = dictatorship` | Changes the government of the current scope. | Governments are found in /Europa Universalis IV/common/governments/*.txt. | 1.1 (1.28.3 - will now always refund reform progress) |
| set_government_rank | `<int>`<br> The rank to change to. | `set_government_rank = 3` | Changes the government rank of the current scope. | Default range is 1 to 3. | 1.12 |
| add_government_power | `mechanic_type = <type>`<br> Which government mechanic the power belongs to.<br> `power_type = <type>`<br> Which power type to add the power to.<br> `value = <float>`<br> The amount of power to add. | add_government_power = { mechanic_type = russian_modernization_mechanic power_type = russian_modernization value = 10 } | Changes the value of the specified power for the specified government mechanic. | [Government mechanics](../mechanics/government-mechanic-modding.md) can be found in `common/government_mechanics` | 1.35 Initially added in 1.23 with a different syntax and for hardcoded government mechanics. |
| add_government_power_scaled_to_seats | `mechanic_type = <type>`<br> Which government mechanic the power belongs to.<br> `power_type = <type>`<br> Which power type to add the power to.<br> `value = <float>`<br> The amount of power to add. | add_government_power_scaled_to_seats = { mechanic_type = russian_modernization_mechanic power_type = russian_modernization value = 10 } | Changes the value of the specified power for the specified government mechanic scaled to the amount of parliament seats the country has. | [Government mechanics](../mechanics/government-mechanic-modding.md) can be found in `common/government_mechanics` | 1.35 |
| set_government_power | `mechanic_type = <type>`<br> Which government mechanic the power belongs to.<br> `power_type = <type>`<br> Which power type to set the value of.<br> `value = <float>`<br> The amount of power to set to. | set_government_power = { mechanic_type = russian_modernization_mechanic power_type = russian_modernization value = 10 } | Sets the specified power for the specified government mechanic to the specified value. | [Government mechanics](../mechanics/government-mechanic-modding.md) can be found in `common/government_mechanics` | 1.35 |
| freeze_government_power | `mechanic_type = <type>`<br> Which government mechanic the power belongs to.<br> `power_type = <type>`<br> Which power type to freeze.<br> | freeze_government_power = { mechanic_type = russian_modernization_mechanic power_type = russian_modernization } | Freezes the specified power of the specified government mechanic, so that it cannot be changed anymore. | [Government mechanics](../mechanics/government-mechanic-modding.md) can be found in `common/government_mechanics` | 1.35 |
| unfreeze_government_power | `mechanic_type = <type>`<br> Which government mechanic the power belongs to.<br> `power_type = <type>`<br> Which power type to freeze.<br> | unfreeze_government_power = { mechanic_type = russian_modernization_mechanic power_type = russian_modernization } | Unfreezes the specified power of the specified government mechanic, so that it can be changed again. | [Government mechanics](../mechanics/government-mechanic-modding.md) can be found in `common/government_mechanics` | 1.35 |
| regenerate_government_mechanics | `yes`<br> Boolean. | `regenerate_government_mechanics = yes` | Regenerates the country's government mechanics. | Used for UI purposes. | 1.35 |
| set_government_and_rank | `government = <government>`<br> The government to change to.<br> `rank = <int>`<br> The rank to change to. | set_government_and_rank = { government = celestial_empire rank = 3 } | Changes the current scope's government and rank at the same time. | Governments are found in /Europa Universalis IV/common/governments/*.txt.<br> Will respect that governments have fixed ranks and the maximum ranks for subject types. | 1.22 (obsolete as of 1.26?) |
| set_legacy_government | `government = <government>`<br> The pre-Dharma government type to change to. | `set_legacy_government = despotic_monarchy` | Switches to the given government type. | No effect if Dharma.png Dharma is active. Use add_government_reform or change_government_via_reform instead. Combine this with effects that change government only if Dharma is active, e.g. `change_government_via_reform`. | 1.26 |
| dissolve_parliament | `yes`<br> Boolean. | `dissolve_parliament = yes` | Disables the Parliament mechanic. | Only effects governments with *has_parliament*. | 1.15 |
| reinstate_parliament | `yes`<br> Boolean. | `reinstate_parliament = yes` | Re-enables the Parliament mechanic after *dissolve_parliament*. | Only effects governments with *has_parliament*. | 1.15 |
| start_debate | `<identifier>` The parliament issue to debate. | `start_debate = support_ruling_dynasty` | Starts a debate in the parliament for the specified issue. | Parliament issues can be found in `common/parliament_issues`.<br> Ongoing debates will be canceled (canceling a debate should NOT activate the prestige loss). | 1.35 |
| end_current_debate | `<yes>/<no>`<br> Boolean. | `remove_enacted_issue = yes` | Ends the current debate immediately. If `yes` then the debate succeeds and the issue gets enacted. If `no` then the debate fails and the failure penalty is applied. |  | 1.35 |
| cancel_current_debate | `yes`<br> Boolean. | `cancel_current_debate = yes` | Cancels the current debate in parliament, allowing a new debate to be started. |  | 1.35 |
| remove_enacted_issue | `yes`<br> Boolean. | `remove_enacted_issue = yes` | Removes the currently enacted parliament issue, allowing a new debate to be started. |  | 1.35 |
| enact_issue | `<identifier>` The parliament issue to enact. | `enact_issue = support_ruling_dynasty` | Enacts the parliament issue and skips the whole process of debating. | Parliament issues can be found in `common/parliament_issues`. | 1.35 |

### Culture

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_accepted_culture | `<culture>`<br> The culture to add.<br> `<scope>`<br> The culture to add, derived from the scope. | `add_accepted_culture = english`<br> `add_accepted_culture = ENG`<br> `add_accepted_culture = event_target:my_event_target`<br> `add_accepted_culture = variable:my_variable`<br> | Adds a new accepted culture to the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt.<br> Can utilise [Event Scope Values](variables.md). | 1.1 |
| add_accepted_culture_or_dip_power | `culture = <string>`<br> The name of the culture to add as an accepted culture. `free = yes` If yes, the specified culture will not consume an accepted culture slot. (*Irreversible*) <br> `dip_reward = yes` Grants 100 diplomatic power if there are insufficient accepted culture slots. `value = <int>` Grants the specified diplomatic power if there are insufficient accepted culture slots. | **Free culture slot:** add_accepted_culture_or_dip_power = { culture = french free = yes } **Diplomatic power rewards:**add_accepted_culture_or_dip_power = { culture = french dip_reward = yes } add_accepted_culture_or_dip_power = { culture = french value = 75 } | Adds a new accepted culture to the current scope. | In contrast to the standalone effect, this variant requires the culture to be specified by name. The dip reward will only be granted if the country has zero remaining promoted culture slots. The effect will not grant a dip reward if `free = yes` is specified. A culture granted with `free = yes` will never take a culture slot and this cannot be reversed. The culture can still be promoted and demoted normally. Only the last used argument of `dip_reward = yes` and `value = <int>` will be used. | 1.37 |
| change_primary_culture | `<culture>`<br> The culture to change to, from /Europa Universalis IV/common/cultures/. `<scope>`<br> The culture to change to, derived from the scope. | `change_primary_culture = english`<br> `change_primary_culture = ENG`<br> `change_primary_culture = event_target:my_event_target`<br> `change_primary_culture = variable:my_variable`<br> | Changes the primary culture of the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt.<br> Can utilise [Event Scope Values](variables.md). | 1.1 |
| remove_accepted_culture | `<culture>`<br> The culture to remove, from /Europa Universalis IV/common/cultures/. `<scope>`<br> The culture to remove, derived from the scope. | `remove_accepted_culture = english`<br> `remove_accepted_culture = ENG`<br> `remove_accepted_culture = event_target:my_event_target`<br> `remove_accepted_culture = variable:my_variable`<br> | Removes an accepted culture from the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt.<br> Can utilise [Event Scope Values](variables.md). | 1.1 |

### Religion

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| change_religion | `<religion>`<br> The religion to change to.<br> `<scope>`<br> The religion to change to, derived from the scope. | `change_religion = catholic`<br> `change_religion = event_target:my_event_target`<br> `change_religion = variable:my_variable`<br> | Changes the religion of the current scope. | Religions are found in /Europa Universalis IV/common/religions/*.txt<br> Can utilise [Event Scope Values](variables.md).<br> Does not accept *TAG* scopes. | 1.1 |
| enable_religion | `<religion>`<br> The religion to change to. | `enable_religion = reformed`<br> | Enables an religion that has been restricted with the *date* parameter. | Religions are found in /Europa Universalis IV/common/religions/*.txt | 1.1 |
| force_converted | `yes`<br> Boolean. | `force_converted = yes`<br> | Sets whether the current scope has been force converted. |  | 1.1 |
| add_authority | `<int>`<br> The amount of authority to add. | `add_authority = 10`<br> | Adds authority to the current scope. Used in Religious Reforms that use *authority*. | No effect if the country does not hold a religion using *authority*. | 1.10 |
| add_doom | `<int>`<br> The amount of doom to add. | `add_doom = 10`<br> | Adds doom to the current scope. Used in Religious Reforms that use *doom*. | No effect if the country does not hold a religion using *doom*. | 1.10 |
| remove_religious_reforms | `<int>`<br> The amount of religious reforms to remove. | `remove_religious_reforms = 2`<br> | Removes taken religious reforms from the current scope. | No effect if the country does not hold a religion using *religious_reforms*. | 1.10 |
| add_fervor | `<int>`<br> The amount of fervor to add or subtract. | `add_fervor = 10`<br> | Adds Fervor to the current scope. | No effect if the country does not hold a religion using *fervor*. | 1.6 |
| add_karma | `<int>`<br> The amount of karma to add or subtract. | `add_karma = 10`<br> | Adds Karma to the current scope. | No effect if the country does not hold a religion using *uses_karma*. | 1.12 |
| set_karma | `<int>`<br> The amount of karma to set. | `set_karma = 10`<br> | Sets the Karma value for the current scope. | No effect if the country does not hold a religion using *uses_karma*. | 1.12 |
| add_church_power | `<int>`<br> The amount of church power to add or subtract. | `add_church_power = 10`<br> | Adds Church Power to the current scope. | No effect if the country does not hold a religion using *uses_church_power*. | 1.12 |
| add_church_aspect | `<aspect>`<br> The church aspect to add. | `add_church_aspect = adult_baptism_aspect`<br> | Adds the defined aspect to the current scope. | Church Aspects are found in /Europa Universalis IV/common/church_aspects/00_church_aspects.txt.<br> No effect if the country does not hold a religion using *uses_church_power* and the aspect set in *aspects*.<br> Does not work with Blessings. | 1.12 |
| remove_church_aspect | `<aspect>`<br> The church aspect to remove. You can also use *random* here to pick a random aspect. | `remove_church_aspect = adult_baptism_aspect`<br> | Removes the defined aspect from the current scope. | Church Aspects are found in /Europa Universalis IV/common/church_aspects/00_church_aspects.txt.<br> No effect if the country does not have the aspect.<br> Does not work with Blessings. | 1.12 |
| set_defender_of_the_faith | `who = <scope>`<br> The country to set as Defender of the Faith.<br> `religion = <religion>` Optional. The religion for which to set Defender of the Faith. | set_defender_of_the_faith = { who = FRA religion = catholic } | Sets the defined scope as the Defender of the Faith of the specified religion. | If `religion` is not defined, uses the current religion of `who`.<br> Works even for religions that do not normally allow Defender of the Faith. | 1.32 |
| remove_defender_of_the_faith | `who = <scope>`<br> The country to remove as Defender of the Faith.<br> `religion = <religion>` Optional. The religion from which to remove Defender of the Faith. | remove_defender_of_the_faith = { who = FRA religion = catholic } | Removes the defined scope as the Defender of the Faith of the specified religion. | If `religion` is not defined, uses the current religion of `who`. | 1.32 |
| set_papal_controller | `<scope>`<br> | `set_papal_controller = FRA` | Sets the defined scope as the new Papal Controller. | Current Pope will die. | 1.35 |
| transfer_papal_controller | `<scope>`<br> | `transfer_papal_controller = FRA` | Sets the defined scope as the new Papal Controller without killing the current Pope. |  | 1.36 |
| add_papal_influence | `<int>`<br> The amount of papal influence to add or subtract. | `add_papal_influence = 10`<br> | Adds Papal Influence to the current scope. | No effect if the country does not hold a religion using *papacy*. | 1.1 |
| add_reform_desire | `<float>`<br> The amount reform desire to add or subtract. | `add_reform_desire = 0.5`<br> | Adds Reform Desire to the country's religion. |  | 1.1 |
| excommunicate | `<scope>`<br> The scope to excommunicate. | `excommunicate = FRA` | Excommunicates the defined scope. If already excommunicated, removes excommunication. |  | 1.12 |
| set_papacy_active | `yes``no`<br> Boolean. | `set_papacy_active = yes` | Enables or disables the Papacy mechanic. |  | 1.1 |
| add_piety | `<float>`<br> The amount of piety to add or subtract. | `add_piety = 0.5`<br> | Adds Piety to the current scope. | No effect if the country does not hold a religion using *uses_piety*. | 1.1 |
| add_curia_treasury | `<float>`<br> The amount of money to add or subtract to the curia treasury. | `add_curia_treasury = 100`<br> | Adds money to the curia treasury |  | 1.30 |
| set_school_opinion | `who = <who>`<br> Which country to alter opinion with.<br> `opinion = <opinion>`<br> Which opinion state to change to.<br> | set_school_opinion = { who = TUR opinion = -1 } set_school_opinion = { group = muslim school = hanafi_school opinion = -1 } | Changes the current scope's school opinion towards the defined scope's school. Changes the current scope's school opinion towards the defined school. | *-1* for negative, *0* for netural and *1* for positive. | 1.23 |
| set_religious_school | `group = <religious group>`<br> Which religious group to take the school from.<br> `school = <school>`<br> Which school to change to.<br> | set_religious_school = { group = muslim school = hanafi_school } | Changes the current scope's religious school. | Religious Schools are found in /Europa Universalis IV/common/religions/00_religions.txt. | 1.23 |
| add_patriarch_authority | `<float>`<br> The amount of patriarch authority to add or subtract. | `add_patriarch_authority = 0.5`<br> | Adds Patriarch Authority to the current scope. | No effect if the country does not hold a religion using *has_patriarchs*. | 1.1 |
| change_personal_deity | `<deity>`<br> The personal deity to add. | `change_personal_deity = odin`<br> | Changes the current personal deity for the current scope. | Personal Deities are found in /Europa Universalis IV/common/personal_deities/*.txt.<br> No effect if the country does not hold a religion using *personal_deity*. | 1.6 |
| add_harmony | `<int>`<br> The amount of harmony to add or subtract. | `add_harmony = 10`<br> | Adds Harmony to the current scope. | No effect if the country does not hold a religion using *uses_harmony*. | 1.20 |
| add_harmonized_religion | `<religion>`<br> The religion to harmonize. | `add_harmonized_religion = catholic`<br> | Adds a religion to the list of Harmonized religions for the current scope. | No effect if the country does not hold a religion using *uses_harmony*. | 1.20 |
| add_harmonization_progress | `<int>`<br> The amount of progress to add or subtract. | `add_harmonization_progress = 10`<br> | Adds Harmonization Progress for the current harmonization target to the current scope. | No effect if the country does not hold a religion using *uses_harmony*. | 1.20 |
| unlock_cult | `<cult>`<br> The cult to unlock. | `unlock_cult = yemoja_cult`<br> | Adds the defined cult to the current scope. | Cults can be found in /Europa Universalis IV/common/fetishist_cults/*.txt.<br> No effect if the country does not hold a religion using *fetishist_cult*. | 1.18 |
| change_cult | `<cult>` <br> The cult to change to. | `change_cult = yemoja_cult`<br> | Changes the current cult for the current scope. | Cults can be found in /Europa Universalis IV/common/fetishist_cults/*.txt.<br> No effect if the country does not hold a religion using *fetishist_cult*. | 1.32 |
| add_isolationism | `<int>`<br> The amount of isolationism to add or subtract. | `add_isolationism = 1`<br> | Adds Isolationism to the current scope. | No effect if the country does not hold a religion using *uses_isolationism*. | 1.20 |
| set_isolationism | `<int>`<br> The amount of isolationism to set. | `set_isolationism = 2`<br> | Sets Isolationism for the current scope. | Do not use. Not used in vanilla EU4, and appears to set the isolationism to the lowest value, regardless of the number used. No effect if the country does not hold a religion using *uses_isolationism*. | 1.20 |
| add_incident_variable_value | `incident = <incident>`<br> The incident to change.<br> `value = <int>`<br> The amount to add to the incident variable. | add_incident_variable_value = { incident = incident_urbanization value = -1 } | Changes the value of an Incident for the current scope. | Incidents are found in /Europa Universalis IV/common/isolationism/*.txt<br> No effect if the country does not hold a religion using *uses_isolationism*. | 1.20 |
| set_incident_variable_value | `incident = <incident>`<br> The incident to change.<br> `value = <int>`<br> The amount to set the incident variable to. | set_incident_variable_value = { incident = incident_urbanization value = 1 } | Sets the value of an Incident for the current scope. | Incidents are found in /Europa Universalis IV/common/isolationism/*.txt<br> No effect if the country does not hold a religion using *uses_isolationism*. | 1.20 |

### Technology

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_idea | `<idea>`<br> The idea to add. | `add_idea = military_traditions` | Adds an idea for the current scope. | Ideas are found in /Europa Universalis IV/common/ideas/*.txt.<br> Won't work if the idea isn't present in a National Idea set or a taken Ideagroups set for the country. | 1.6 |
| add_idea_group | `<ideagroup>`<br> The ideagroup to add. | `add_idea_group = aristocracy_ideas` | Adds an ideagroup for the current scope. | Ideagroups are found in /Europa Universalis IV/common/ideas/*.txt.<br> Won't work if the country doesn't have any free ideagroup slots. | 1.6 |
| add_active_policy | `<policy>`<br> The policy to add. | `add_active_policy = the_statute_of_monopolies` | Adds a policy for the current scope. | Policies are found in /Europa Universalis IV/common/policies/*.txt.<br> Won't work if the policy triggers are not met by the country, or there are no free policy slots. | 1.21 |
| change_technology_group | `<technology group>`<br> The technology group to change to. | `change_technology_group = western` | Changes the technology group of the current scope. | Technology Groups are found in /Europa Universalis IV/common/technology.txt.<br> Doesn't change units, use *change_unit_type*. | 1.1 |
| remove_idea | `<idea>`<br> The idea to remove. | `remove_idea = military_traditions` | Removes an idea for the current scope. | Ideas are found in /Europa Universalis IV/common/ideas/*.txt.<br> Won't work if the idea isn't held. | 1.6 |
| remove_idea_group | `<ideagroup>`<br> The ideagroup to remove. | `remove_idea_group = military_traditions` | Removes an ideagroup for the current scope. | Ideagroups are found in /Europa Universalis IV/common/ideas/*.txt.<br> Won't work if the ideagroup isn't held. | 1.6 |
| set_primitive | `yes / no`<br> Boolean. | `set_primitive = no` | Toggles Primitive status for the current scope. | Primitive status controls whether a country has ships and if they can see Primitive-only mechanics, such as Religious Reforms. | 1.18 |
| swap_free_idea_group | `yes`<br> Boolean. | `swap_free_idea_group = yes` | Re-evaluates the current scope's national idea set assignment, if they match a different set, they will switch to it. | Used after tag changes to change Nationa Idea sets. | 1.1 |
| add_next_institution_embracement | `<int>`<br> The amount of embracement to add. | `add_next_institution_embracement = 10` | Adds embracement for the current progressing institution within the current scope. | Institutions are found in /Europa Universalis IV/common/institutions/*.txt.<br> | 1.21 |
| add_next_institution_embracement_scaled | `<int>`<br> The amount of embracement to add. An integer of 5 equates 1/6th of a province's development in percentage points of increase. | `add_next_institution_embracement = 5` | Adds embracement for the current progressing institution within the current scope, scaled to province development. | Institutions are found in /Europa Universalis IV/common/institutions/*.txt. | 1.27 |
| add_adm_tech | `<int>`<br> The amount of technologies to add. | `add_adm_tech = 1` | Adds *ADM* technologies to the current scope. | You cannot remove technologies. | 1.21 |
| add_dip_tech | `<int>`<br> The amount of technologies to add. | `add_dip_tech = 1` | Adds *DIP* technologies to the current scope. | You cannot remove technologies. | 1.21 |
| add_mil_tech | `<int>`<br> The amount of technologies to add. | `add_mil_tech = 1` | Adds *MIL* technologies to the current scope. | You cannot remove technologies. | 1.21 |

### Court

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_prestige | `<float>`<br> The amount to add or subtract. `<scope>`<br> The value to take from *scope*, to add or subtract. | `add_prestige = 50` | Adds prestige to the current scope. |  | 1.1 |
| set_capital | `<province_id>`<br> Province ID of the new capital. | `set_capital = 118` | Changes the capital of the scoped country to the selected province ID. | Can also use the scripted effect move_capital_effect = yes in a province scope nested in a country scope to accomplish the same thing as well as remove province form HRE. | 1.1 |
| add_corruption | `<float>`<br> The amount to add or subtract. | `add_corruption = 2` | Adds corruption to the current scope. |  | 1.16 |
| add_splendor | `<int>`<br> The amount to add or subtract. | `add_splendor = 2` | Adds splendor to the current scope. | Splendor is used to purchase Age abilities. | 1.20 |
| create_advisor | `<advisor>`<br> The advisor to create. | `create_advisor = philosopher` | Adds the defined advisor to the current scope. | Defaults the advisor's location to the capital, and religion and culture to the current scope's. | 1.1 |
| kill_advisor | `random`<br> Kill a random advisor.<br> `<advisor>`<br> Kill a specific advisor type.<br> `<advisor id>`<br> Kill a specific advisor id.<br> | `kill_advisor = philosopher`<br> `kill_advisor = random`<br> `kill_advisor = 30` | Kills a hired advisor for the current scope. | Advisor types are found in /Europa Universalis IV/common/advisortypes/*.txt<br> Displays the advisor death message box when used.<br>Only works for advisors that have been hired. | 1.1 |
| remove_advisor | `random`<br> Remove a random advisor. `<advisor>`<br> Remove a specific advisor type<br> `<advisor id>`<br> Remove a specific advisor id.<br> | `remove_advisor = philosopher`<br> `remove_advisor = random`<br> `remove_advisor = 30` | Removes a hired advisor for the current scope. | Advisor types are found in /Europa Universalis IV/common/advisortypes/*.txt<br> Does not display the advisor death message box when used.<br>Only works for advisors that have been hired. | 1.1 |
| remove_advisor_by_category | `<type>`<br> Removes an advisor by monarch power type: *ADM*, *DIP* or *MIL*. | `remove_advisor_by_category = ADM` | Removes a hired advisor of a monarch power type for the current scope. | Only works for advisors that have been hired. | 1.20 |
| define_advisor | `type = <type>`<br> The advisor type to create.<br> `skill = <int>`<br> The amount of skill the advisor has. Limited to 3 maximum.<br> `name = <string>`<br> Optional. The name to use.<br> `location = <province id>`<br> Optional. The province that the advisor comes from.<br> `discount = yes`<br> Optional. If the SCRIPTED_ADVISOR_DISCOUNT cost reduction applies to this advisor.<br> `cost_multiplier = <int>`<br> Optional. Modifiers the cost of the advisor.<br> `female = yes`<br> Optional. Makes this advisor female.<br> `culture = <culture> / <scope>`<br> Optional. The culture of this advisor.<br> `religion = <religion> / <scope>`<br> Optional. The religion of this advisor. `age = <int>`<br> Optional. The age of this advisor. `min_age = <int>`<br> Optional. The minimum age of this advisor. `max_age = <int>`<br> Optional. The maximum age of this advisor. | define_advisor = { type = treasurer name = "John Smith" skill = 3 culture = english religion = catholic } define_advisor = { type = treasurer name = rising_star_advisor skill = 2 culture = event_target:wrong_religion_province religion = event_target:wrong_religion_province } define_advisor = { type = recruitmaster skill = 3 discount = yes culture = variable:new_ruler_culture } | Adds the defined advisor to the current scope. | Advisor types are found in /Europa Universalis IV/common/advisortypes/*.txt<br> Can utilise [Event Scope Values](variables.md) for the *culture* and *religion* parameters.<br>The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |
| hire_advisor | `type = <type>`<br> The advisor type to hire.<br> `skill = <int>`<br> The amount of skill the advisor has. Limited to 3 maximum.<br> `name = <string>`<br> Optional. The name to use.<br> `location = <province id>`<br> Optional. The province that the advisor comes from.<br> `discount = yes`<br> Optional. If the SCRIPTED_ADVISOR_DISCOUNT cost reduction applies to this advisor.<br> `cost_multiplier = <int>`<br> Optional. Modifiers the cost of the advisor.<br> `female = yes`<br> Optional. Makes this advisor female.<br> `culture = <culture> / <scope>`<br> Optional. The culture of this advisor.<br> `religion = <religion> / <scope>`<br> Optional. The religion of this advisor. `age = <int>`<br> Optional. The age of this advisor. `min_age = <int>`<br> Optional. The minimum age of this advisor. `max_age = <int>`<br> Optional. The maximum age of this advisor. | hire_advisor = { type = treasurer name = "John Smith" skill = 3 culture = english religion = catholic } hire_advisor = { type = treasurer name = rising_star_advisor skill = 2 culture = event_target:wrong_religion_province religion = event_target:wrong_religion_province } hire_advisor = { type = recruitmaster skill = 3 discount = yes culture = variable:new_ruler_culture } | Forcefully hires an advisor, putting it into the court of the current scope. The old advisor gets fired if the space is preoccupied already. | Advisor types are found in /Europa Universalis IV/common/advisortypes/*.txt<br> Can utilise [Event Scope Values](variables.md) for the *culture* and *religion* parameters.<br>The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. <br>From a scripting point of view, this effect works exactly like `define_advisor` with all the same parameters. | 1.35 |
| extend_regency | `<int>`<br> The amount of years to extend the regency by. | `extend_regency = 5` | Extends an ongoing regency for the current country scope by the specified amount in years. |  | 1.31 |
| regency | `<int>`<br> The amount of years to extend the regency by. | `extend_regency = 5` | Extends an ongoing regency for the current country scope by the specified amount in years. |  | 1.31 |
| change_national_focus | Skill type to use.&lt;ADM&gt; &lt;DIP&gt; &lt;MIL&gt; | change_national_focus = ADM | Changes the national focus of the current country scope. |  | 1.32 |
| add_power_projection | `type = <name>`<br> The power projection modifier to use. Power projection modifiers are located in the static modifiers.<br> `amount = <int>`<br> The amount of power projection to add.<br> | add_power_projection = { type = 25_permanent_power_projection amount = 25 } | Adds the amount of power projection to the current scope. |  | 1.30 |
| remove_power_projection | `key = <name>`<br> The power projection modifier to use. Power projection modifiers are located in the static modifiers.<br> `amount = <int>`<br> Optional. The amount of power projection to remove.<br> | remove_power_projection = { key = 25_permanent_power_projection amount = 25 } | Removes the amount of power projection from the current scope. | If `amount` is not defined, the entire amount of the specified key is removed instead. | 1.35 |

### Stability

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_stability | `<int>`<br> The amount to add or subtract. | `add_stability = 1` | Adds stability to the current scope. |  | 1.1 |
| add_war_exhaustion | `<int>`<br> The amount to add or subtract. | `add_war_exhaustion = 2` | Adds war exhaustion to the current scope. |  | 1.1 |
| add_liberty_desire | `<int>`<br> The amount to add or subtract. | `add_liberty_desire = 10` | Adds liberty desire to the current scope. | Used on the subject to raise liberty desire for the overlord. | 1.4 |
| disband_rebels | `<type>`<br> The rebel type to disband. | `disband_rebels = anti_tax_rebels` | Disbands all active rebels of the specified type in the provinces of the current scope. | Rebel types are found in /Europa Universalis IV/common/rebel_types/*.txt | 1.1 |
| collapse_nation | `yes`<br> Boolean | `collapse_nation = yes` | Gives a percentage of the current scope's owned provinces to random native countries. |  | 1.10 |
| add_disaster_modifier | `name = <modifier>`<br> The event modifier to add.<br> `disaster = <disaster>`<br> The disaster to apply the modifier to.<br> `duration = <days>`<br> The duration for the modifier to be active for. | add_disaster_modifier = { name = "restrict_serfdom" duration = -1 disaster = internal_conflicts } | Applies an event modifier to the current scope that is removed when the disaster is over, or the duration runs out. | Disasters are found in /Europa Universalis IV/common/disasters/*.txt | 1.10 |
| add_disaster_progress | `disaster = <disaster>`<br> The disaster to alter.<br> `value = <int>`<br> The amount of progress to add or subtract. | add_disaster_progress = { disaster = internal_conflicts value = 10 } | Adds progress towards an already declared (conditions for disaster are met since at least a month) disaster | Disasters are found in /Europa Universalis IV/common/disasters/*.txt | 1.16 |
| end_disaster | `<disaster>`<br> The disaster to end. | `end_disaster = internal_conflicts` | Immediately ends an active disaster for the current scope. | Disasters are found in /Europa Universalis IV/common/disasters/*.txt | 1.9 |
| add_rebel_progress | `rebel_type = <identifier>`<br> `value = <int>`<br> | add_rebel_progress = { rebel_type = pretender_rebels value = 10 } | Adds progress to a specified rebel type spawning in the current country. | If no rebel type is defined then progress is added to all rebels. | 1.35 |

### Military

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_army_tradition | `<int>`<br> The amount of army tradition to add or subtract. | `add_army_tradition = 10` | Adds Army Tradition to the current scope. |  | 1.1 |
| add_navy_tradition | `<int>`<br> The amount of navy tradition to add or subtract. | `add_navy_tradition = 10` | Adds Navy Tradition to the current scope. |  | 1.1 |
| add_army_professionalism | `<float>`<br> The amount of army professionalism to add or subtract. | `add_army_professionalism = 0.05` | Adds Army Professionalism to the current scope. | 1 is equal to 100% army professionalism. | 1.23 |
| set_army_professionalism | `<float>`<br>The amount of army professionalism to set. | `set_army_professionalism = 0.10` | Sets the Army Professionalism value for the current scope. | 1 is equal to 100% army professionalism. | 1.23 |
| add_manpower | `<float>`<br> The amount of manpower to add or subtract. | `add_manpower = 1` | Adds manpower to the current scope. | 1 is equal to 1000 manpower. | 1.1 |
| add_sailors | `<int>`<br> The amount of sailors to add or subtract. | `add_sailors = 10` | Adds sailors to the current scope. | 1 is equal to 1 sailor. | 1.16 |
| add_yearly_manpower | `<float>`<br> The amount of manpower to add or subtract. | `add_yearly_manpower = 0.5` | Adds manpower to the current scope, as a percentage of total yearly manpower. | 1 is equal to 100% of total yearly manpower. | 1.4 |
| add_yearly_sailors | `<float>`<br> The amount of sailors to add or subtract. | `add_yearly_sailors = 10` | Adds sailors to the current scope, as a percentage of total yearly sailors. | 1 is equal to 100% of total yearly sailors. | 1.16 |
| create_admiral | `tradition = <int>` The amount of navy tradition to use in generation. `add_fire = <int>` (optional) Additional fire pips. `add_shock = <int>` (optional) Additional shock pips. `add_manuever = <int>` (optional) Additional manuever pips. `add_siege = <int>` (optional) Additional siege pips. `culture = <identifier>` (optional) Give the general a random name from the specified culture. `name = <string>` (optional) The name of the leader. female = yes (optional) Makes the leader female. | `create_admiral = { tradition = 50 }` | Generates an new admiral for the current scope. | changed with 1.1 | 1.1 |
| create_explorer | `<int>`<br> The amount of navy tradition to use in generation. | `create_explorer = { tradition = 50 }` | Generates an new explorer for the current scope. | Accepts the same arguments as *create_admiral*. | 1.3 |
| create_conquistador | `<int>`<br> The amount of army tradition to use in generation. | `create_conquistador = { tradition = 50 }` | Generates an new conquistador for the current scope. | Accepts the same arguments as *create_general*. | 1.3 |
| create_general | `tradition = <int>` The amount of army tradition to use in generation. `add_fire = <int>` (optional) Additional fire pips. `add_shock = <int>` (optional) Additional shock pips. `add_manuever = <int>` (optional) Additional manuever pips. `add_siege = <int>` (optional) Additional siege pips. `culture = <identifier>` (optional) Give the general a random name from the specified culture. `name = <string>` (optional) The name of the leader. female = yes (optional) Makes the leader female. | `create_general = { tradition = 50 }` | Generates an new general for the current scope. | changed with 1.26 | 1.1 |
| change_unit_type | `<type>`<br> The unit type to change to. | `change_unit_type = western` | Change the unit type for the current scope. | The unit types correspond to the technology groups found in /Europa Universalis IV/common/technology.txt. | 1.1 |
| kill_leader | `type = <type>`<br> The leader type to kill. *name* is the specific leader name to target. | kill_leader = { type = random } kill_leader = { type = general } kill_leader = { type = "John Smith" } | Kills a leader held by the current scope matching the type used. | Possible types: general admiral conquistador explorer random &lt;leader name&gt; | 1.1 |
| define_admiral | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader.<br> `name = <string>`<br> Optional. The name of the leader.<br> `female = yes`<br> Optional. Makes the leader female.<br> `trait = <trait>`<br> Optional. A trait automatically assigned to the leader. | define_admiral = { shock = 2 fire = 2 manuever = 2 siege = 2 } | Creates an admiral with the defined attributes for the current scope. | Leader traits can be found in /Europa Universalis IV/common/leader_personalities/*.txt.<br> Siege improves Blockade Efficiency for admirals.<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |
| define_explorer | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader.<br> `name = <string>`<br> Optional. The name of the leader.<br> `female = yes`<br> Optional. Makes the leader female.<br> `trait = <trait>`<br> Optional. A trait automatically assigned to the leader. | define_explorer = { shock = 2 fire = 2 manuever = 2 siege = 2 } | Creates an explorer with the defined attributes for the current scope. | Leader traits can be found in /Europa Universalis IV/common/leader_personalities/*.txt.<br> Siege improves Blockade Efficiency for explorers.<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |
| define_conquistador | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader.<br> `name = <string>`<br> Optional. The name of the leader.<br> `female = yes`<br> Optional. Makes the leader female.<br> `trait = <trait>`<br> Optional. A trait automatically assigned to the leader. | define_conquistador = { shock = 2 fire = 2 manuever = 2 siege = 2 } | Creates a conquistador with the defined attributes for the current scope. | Leader traits can be found in /Europa Universalis IV/common/leader_personalities/*.txt.<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |
| define_general | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader.<br> `name = <string>`<br> Optional. The name of the leader.<br> `female = yes`<br> Optional. Makes the leader female.<br> `trait = <trait>`<br> Optional. A trait automatically assigned to the leader. | define_general = { shock = 2 fire = 2 manuever = 2 siege = 2 } | Creates a general with the defined attributes for the current scope. | Leader traits can be found in /Europa Universalis IV/common/leader_personalities/*.txt.<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |
| add_company_manpower | &lt;percent&gt; Add or subtract company manpower | random_hired_mercenary_company = { add_company_manpower = -0.25 } | Changes the defined Mercenary Company's manpower by x percent. | Only works within Mercenary Company scopes. | 1.30 |
| disband_mercenary_company | &lt;scope&gt; Disbands the scoped Mercenary company | random_hired_mercenary_company = { disband_mercenary_company = THIS } | Disbands the scoped Mercenary Company. |  | 1.30 |
| convert_leader_to_general | &lt;scope&gt; Converts Mercenary company leader to general | random_hired_mercenary_company = { convert_leader_to_general = THIS } | The leader of the scoped Mercenary company becomes a general of the previous scope. | Only works within Mercenary Company scopes. |  |
| kill_mercenary_leader | &lt;scope&gt; Kills Mercenary company leader | random_hired_mercenary_company = { kill_mercenary_leader = THIS } | Kills the leader of the scoped Mercenary company. | Only works within Mercenary Company scopes. |  |
| disband_all_units | `yes` Boolean | `disband_all_units = yes` | the current country scope disbands all units it has. No matter where they are. Units, which are in battle while this effect fires are "stack wiped". | Applies to both land and naval units. | 1.35 |
| disband_all_regiments | `yes` Boolean | `disband_all_regiments = yes` | the current country scope disbands all troops it has. No matter where they are. Units, which are in battle while this effect fires are "stack wiped". | Applies only to land units. | 1.35 |
| disband_all_ships | `yes` Boolean | `disband_all_ships = yes` | the current country scope disbands all ships it has. No matter where they are. Units, which are in battle while this effect fires are "stack wiped". |  | 1.35 |
| create_unit_forcelimit_percentage | `type = <type>` Which type of unit to build. `special_unit_category = <type>` Accepts any special unit. `force_limit_percentage = <int>` percentage of the forcelimit to build. | create_unit_forcelimit_percentage = { type = heavy_ship special_unit_category = janissaries force_limit_percentage = 0.5 } | Builds the defined units as a percentage of the owner's forcelimit in capital of the current country scope. | Possible types: infantry cavalry artillery heavy_ship light_ship galley transport Special Units: janissaries cawa musketeer banner cossacks streltsy rajput marines hussars carolean mercenary revolutionary_guard tercio samurai man_of_war galleon caravel voc_indiamen geobukseon galleass mamluks qizilbash | 1.35 |
| set_naval_doctrine | `<type>` | `set_naval_doctrine = merchant_navy` | Sets the country's naval doctrine to the specified type. |  | 1.36 |

### Diplomacy

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_historical_friend | `<scope>`<br> The country to add the friendship to. | `add_historical_friend = FRA` | Makes the defined scope a historical friend of the current scope. |  | 1.12 |
| add_historical_rival | `<scope>`<br> The country to add the rivalry to. | `add_historical_rival = FRA` | Makes the defined scope a historical rival of the current scope. |  | 1.12 |
| remove_historical_friend | `<scope>`<br> The country to remove the friendship from. | `remove_historical_friend = FRA` | Removes the historical friendship between the defined scope and the current scope. |  | 1.12 |
| remove_historical_rival | `<scope>`<br> The country to remove the rivalry from. | `remove_historical_rival = FRA` | Removes the historical rivalry between the defined scope and the current scope. |  | 1.12 |
| add_rival | `<scope>`<br>The country to that will be added as rival. | `add_rival = FRA` | Makes the defined scope a rival of the current scope. |  | 1.30 |
| remove_rival | `<scope>`<br>The country to that will be removed as rival. | `remove_rival = FRA` | Removes the defined scope as a rival of the current scope. |  | 1.30 |
| force_remove_rival | `<scope>`<br>The country to that will be removed as rival. | `force_remove_rival = FRA` | Removes the defined scope as a rival of the current scope. That country cannot be picked as a rival again for the next 15 years. |  | 1.30 |
| add_trust | `who = <scope>`<br> The country trust will be added with.<br> `value = <int>`<br> The amount of trust to add or subtract.<br> `mutual = yes`<br> Optional. Whether to apply the trust change to both countries. | add_trust = { who = FRA value = 25 mutual = yes } | Adds trust with the defined scope for the current scope. | Used in conjunction with the Diplomatic Feedback mechanic from The Cossacks DLC. | 1.20 |
| add_favors | `who = <scope>` <br> The country favors are added with. `value = <int>` The amount of favors to add or subtract. | add_favors = { who = TUR amount = 10 } | Adds favors with the defined scope for the current scope. |  | 1.32 |
| add_opinion | `who = <scope>`<br> The country the opinion modifier is for.<br> `modifier = <modifier>`<br> The opinion modifier to use.<br> `years = <int>`<br> Optional. Whether the modifier expires after a set amount of years.<br> `months = <int>`<br> Optional. Whether the modifier expires after a set amount of months.<br> `multiplier = <float>`<br> Optional. The extra amount to add. Multiplies with the opinion value. | add_opinion = { who = FRA modifier = renounced_as_heretics } add_opinion = { who = FRA modifier = aggressive_expansion multiplier = 50 } | Adds an opinion modifier for the current scope held against the defined scope. | Opinion modifiers are found in /Europa Universalis IV/common/opinion_modifiers/*.txt | 1.1 |
| reverse_add_opinion | `who = <scope>`<br> The country the opinion modifier is added to.<br> `modifier = <modifier>`<br> The opinion modifier to use.<br> `years = <int>`<br> Optional. Whether the modifier expires after a set amount of years.<br> `months = <int>`<br> Optional. Whether the modifier expires after a set amount of months.<br> `multiplier = <float>`<br> Optional. The extra amount to add. Multiplies with the opinion value. | reverse_add_opinion = { who = FRA modifier = renounced_as_heretics } reverse_add_opinion = { who = FRA modifier = aggressive_expansion multiplier = 50 } | Adds an opinion modifier for the defined scope held against the current scope. | Opinion modifiers are found in /Europa Universalis IV/common/opinion_modifiers/*.txt | 1.1 |
| remove_opinion | `who = <scope>`<br> The country the opinion modifier is held against.<br> `modifier = <modifier>`<br> The opinion modifier to use.<br> | remove_opinion = { who = FRA modifier = renounced_as_heretics } | Removes an opinion modifier for the current scope held against the defined scope. | Opinion modifiers are found in /Europa Universalis IV/common/opinion_modifiers/*.txt | 1.1 |
| reverse_remove_opinion | `who = <scope>`<br> The country the opinion modifier holds.<br> `modifier = <modifier>`<br> The opinion modifier to use.<br> | reverse_remove_opinion = { who = FRA modifier = renounced_as_heretics } | Removes an opinion modifier for the defined scope held against the current scope. | Opinion modifiers are found in /Europa Universalis IV/common/opinion_modifiers/*.txt | 1.1 |
| create_alliance | `<scope>`<br> The country to create an alliance with. | `create_alliance = FRA` | Creates an alliance between the current scope and the defined scope. |  | 1.1 |
| remove_alliance | `<scope>`<br> The country to remove an alliance with. | `remove_alliance = FRA` | Removes an existing alliance between the current scope and the defined scope. |  | 1.34 |
| create_guarantee | `<scope>`<br> The country to create a guarantee with. | `create_guarantee = FRA` | Creates a guarantee over the defined scope for the current scope. |  | 1.8 |
| remove_guarantee | `<scope>`<br> The country to remove the guarantee from. | `remove_guarantee = FRA` | Removes guarantee from the defined scope for the current scope. |  | 1.35 |
| create_marriage | `<scope>`<br> The country to create an royal marriage with. | `create_marriage = FRA` | Creates a royal marriage between the current scope and the defined scope. |  | 1.1 |
| force_create_marriage | `<scope>`<br>The country to create an royal marriage with. | `force_create_marriage = FRA``force_create_marriage = FROM` | Creates a royal marriage between the current scope and the defined scope. | Allows the creation of royal marriages between nations and religions disallowing it. | 1.37 |
| create_union | `<scope>`<br> The country to make into the junior partner. | `create_union = FRA` | Makes the defined scope a junior partner in a personal union with the current scope. |  | 1.1 |
| create_vassal | `<scope>`<br> The country to create as a vassal. | `create_vassal = FRA` | Creates the defined vassal out of the scopes territory if possible. | Uses the *vassal* subject type.<br>Target country must not exist. Will be created by this command out of the scopes territory. | 1.22 |
| create_march | `<scope>`<br> The country to make into a march. | `create_march = FRA` | Makes the defined scope a march subject of the current scope. | Uses the *march* subject type.<br>Target country must already exist. | 1.12 |
| vassalize | `<scope>`<br> The country to vassalize. | `vassalize = FRA` | Makes the defined scope a vassal subject of the current scope. | Uses the *vassal* subject type.<br>Target country must already exist. | 1.1 |
| create_subject | `subject_type = <type>`<br> The subject type to use.<br> `subject = <scope>`<br> The scope to make the subject. | create_subject = { subject_type = tributary_state subject = FRA } | Makes the defined scope into the defined subject type under the current scope. | Subject types are found in /Europa Universalis IV/common/subject_types/*.txt. | 1.20 |
| break_marriage | `<scope>`<br> The country to break the marriage with. | `break_marriage = FRA` | Breaks the current scope's royal marriage with the defined scope. |  | 1.11 |
| break_alliance | `<scope>`<br> The country to break the alliance with. | break_alliance = FRA | Breaks the current scope's alliance with the defined scope. |  | 1.34 |
| break_union | `<scope>`<br> The country to break the union with. | `break_union = FRA` | Breaks the current scope's union with the defined scope. |  | 1.1 |
| inherit | `<scope>`<br> The country to inherit. | `inherit = FRA` | The current scope inherits all of the defined scope's provinces. |  | 1.1 |
| release | `<scope>`<br> The country to release. | `release = FRA` | The current scope releases all provinces with the defined scope's cores. | Target country must not exist. Unlike 'create_vassal' the released country will not be a vassal. | 1.1 |
| release_all_subjects | `yes`<br> Boolean. | `release_all_subjects = yes` | The current scope grants independence to all their subjects. |  | 1.10 |
| release_all_possible_countries | `yes`<br> Boolean. | `release_all_possible_countries = yes` | The current scope releases all countries which can be released from its owned provinces. | If possible, the order should go from the smallest releasable to the largest. If that is not possible then it should be just random. | 1.35 |
| grant_independence | `yes`<br> Boolean. | `grant_independence = yes` | The current scope is granted independence from their overlord. |  | 1.22 |
| free_vassal | &lt;scope&gt; The country to free. | every_subject_country = { BUR = { free_vassal = PREV } } | Frees a vassal from the current scope. |  | 1.22 |
| declare_war | `<scope>`<br> The country to declare against. | `declare_war = FRA` | Creates a no casus belli war against the defined scope for the current scope. |  | 1.1 |
| declare_war_with_cb | `who = <scope>`<br> The country declared against.<br> `casus_belli = <cb>`<br> The casus belli to use.<br> `war_goal_province = <province id>`<br> Optional. Defines the province the war was declared for, if required by the casus belli.<br> | declare_war_with_cb = { who = FRA casus_belli = cb_annex } | Declares war for the current scope against the defined scope, using the defined casus belli. | `war_goal_province`is has to be specified if the CB has a wargoal of the following types: take_province, take_core, take_border or take_colony(all which allow the player to select a province as the wargoal when declaring the war). The province has to be a valid province for the CB. Casus belli are found in /Europa Universalis IV/common/cb_types/*.txt | 1.1 |
| add_truce_with | `<scope>`<br> The country to add a truce against. | `add_truce_with = FRA` | Creates a truce between the defined scope and the current scope. | The truce length is the default white peace truce length. | 1.1 |
| white_peace | `<scope>`<br> The country to force white peace against. | `white_peace = FRA` | Forces the defined scope into a white peace truce with the current scope. |  | 1.1 |
| form_coalition_against | `<scope>`<br> The country to form against. | `form_coalition_against = FRA` | The current scope creates or joins a coalition against the defined scope. |  | 1.1 |
| add_casus_belli | `target = <scope>`<br> The country to add the casus belli against.<br> `type = <cb>`<br> The casus belli to add.<br> `months = <months>`<br> The number of months the casus belli lasts for. | add_casus_belli = { target = FRA type = cb_annex months = 12 } | Adds a casus belli for the current scope against the defined scope. | Casus belli are found in /Europa Universalis IV/common/cb_types/*.txt | 1.1 |
| reverse_add_casus_belli | `target = <scope>`<br> The country to that gains the casus belli.<br> `type = <cb>`<br> The casus belli to add.<br> `months = <months>`<br> The number of months the casus belli lasts for. | reverse_add_casus_belli = { target = FRA type = cb_annex months = 12 } | Adds a casus belli against the current scope for the defined scope. | Casus belli are found in /Europa Universalis IV/common/cb_types/*.txt | 1.1 |
| remove_casus_belli | `target = <scope>`<br> The country the casus belli is against.<br> `type = <cb>`<br> The casus belli to remove.<br> | remove_casus_belli = { target = FRA type = cb_annex } | Removes a casus belli held against the defined scope for the current scope. | Casus belli are found in /Europa Universalis IV/common/cb_types/*.txt | 1.1 |
| reverse_remove_casus_belli | `target = <scope>`<br> The country that holds the casus belli.<br> `type = <cb>`<br> The casus belli to remove.<br> | reverse_remove_casus_belli = { target = FRA type = cb_annex } | Removes a casus belli held by the defined scope against the current scope. | Casus belli are found in /Europa Universalis IV/common/cb_types/*.txt | 1.1 |
| remove_fow | `<months>`<br> The number of months to remove fog of war. | random_rival_country = { limit = { war_with = ROOT } remove_fow = 3 } | Removes the fog of war in the current scope for the ROOT scope (not PREV scope, as previously written). |  | 1.1 |
| remove_hegemon | `yes`<br> Boolean.<br> `<scope>` | remove_hegemon = yes remove_hegemon = FRA | Removes hegemony status from the current or specified country scope. | Supports country scope as of 1.35. | 1.34 |
| add_spy_network_from | `who = <scope>`<br> The country to add spy network for.<br> `value = <int>`<br> The amount of spy network to add or subtract. | add_spy_network_from = { who = FRA value = 10 } | Adds spy network in the current scope for the defined scope. |  | 1.16 |
| add_spy_network_in | `who = <scope>`<br> The country to add spy network in.<br> `value = <int>`<br> The amount of spy network to add or subtract. | add_spy_network_in = { who = FRA value = 10 } | Adds spy network for the current scope in the defined scope. |  | 1.16 |
| join_all_offensive_wars_of | `<scope>`<br> The country to join the offensive wars of.<br> | join_all_offensive_wars_of = NED | Makes the current scope join all offensive wars of the specified scope. | Fails and throws a script error if the current scope (the tag using this) has a truce with any allies of the defender, even non-co-belligerents. | 1.30 |
| join_all_defensive_wars_of | `<scope>`<br> The country to join the defensive wars of.<br> | join_all_defensive_wars_of = NED | Makes the current scope join all defensive wars of the specified scope. |  | 1.30 |
| add_aggressive_expansion | `who = <scope>``The country to add aggressive expansion towards.` `value = <int>` `apply_calc = yes / no` | add_aggressive_expansion = { who = FRA value = 50 apply_calc = yes } | The current country scope adds X amount of aggressive expansion towards the specified country. | `apply_calc`determines whether culture & religion modify the value. | 1.34 |
| reverse_add_aggressive_expansion | `who = <scope>``The country to add aggressive expansion with.` `value = <int>` `apply_calc = yes / no` | reverse_add_aggressive_expansion = { who = ENG value = -50 apply_calc = no } | The specified country adds X amount of aggressive expansion towards the current country scope. | `apply_calc`determines whether culture & religion modify the value. | 1.34 |
| add_subjects_development_ducats | `multiplier = <int>` `age_multiplier = <int>` | add_subjects_development_ducats = { multiplier = 2.5 trigger = { is_subject_of_type = vassal } } | The current country scope gains ducats equaling the total development owned by subject countries multiplied by `multiplier`and `age_multiplier`. | `trigger`controls which subjects get factored into the total development. | 1.34 |
| add_subjects_development_manpower | `multiplier = <int>` `age_multiplier = <int>` | add_subjects_development_manpower = { multiplier = 5 trigger = { is_subject_of_type = personal_union } } | The current country scope gains manpower equaling 1k times the total development owned by subject countries multiplied by `multiplier`and `age_multiplier`. | `trigger`controls which subjects get factored into the total development. | 1.34 |

### Estates and Factions

| Name | Parameters | Examples | Description | Notes | Version added |
| --- | --- | --- | --- | --- | --- |
| create_independent_estate | `estate = [estate]`<br> The estate to create the independent nation from.<br> `play_as = no`<br> If the country is player-controlled, whether to give the player an opportunity to play as the new country. | `create_independent_estate = {<br>estate = estate_cossacks<br>play_as = no<br>}` | Creates an independent nation from among the current scope's owned provinces. | The amount of development it gets is based on the estate's land share at the time the effect happens. The specific choice of provinces is governed by the `province_independence_weight` clause in the estate's file, found in /Europa Universalis IV/common/estates/*.txt. | 1.14 |
| create_independent_estate_from_religion | `<estate>`<br> The estate to create the independent nation from. | `create_independent_estate = estate_dhimmi` | Creates an independent nation from among the current scope's owned provinces. | The amount of development it gets is based on the estate's land share at the time the effect happens. The specific choice of provinces is governed by the `province_independence_weight` clause in the estate's file, found in /Europa Universalis IV/common/estates/*.txt. It is created with the majority religion of its provinces. | 1.14 |
| add_estate_influence_modifier | `estate = <estate>`<br> The estate to apply the modifier to.<br> `desc = <string>`<br> The text to display in the Influence tooltip for this modifier.<br> `influence = <int>`<br> The amount of influence to add or subtract.<br> `duration = <days>`<br> The duration for which this modifier is active. | add_estate_influence_modifier = { estate = estate_nobles desc = EST_VAL_FURTHERED_SPOUSES_FAMILY_NOBLES influence = 10 duration = 7300 } | Adds an influence modifier for the defined estate used by the current scope. | Estates are found in /Europa Universalis IV/common/estates/*.txt | 1.14 |
| add_estate_loyalty | `estate = <estate>`<br> The estate to apply the loyalty to.<br> `loyalty = <int>`<br> The amount of loyalty to add or subtract. | add_estate_loyalty = { estate = estate_nobles loyalty = 10 } | Adds loyalty for the defined estate used by the current scope. | Estates are found in /Europa Universalis IV/common/estates/*.txt | 1.14 |
| add_estate_loyalty_modifier | `estate = <estate>`<br> The estate to apply the modifier to.<br> `desc = <string>`<br> The text to display in the loyalty tooltip for this modifier.<br> `loyalty = <int>`<br> The amount of loyalty equilibrium to add or subtract.<br> `duration = <days>`<br> The duration for which this modifier is active. | add_estate_loyalty_modifier = { estate = estate_nobles desc = EST_VAL_EXAMPLE loyalty = 10 duration = 7300 } | Adds a loyalty equilibrium modifier for the defined estate used by the current scope. | Estates are found in /Europa Universalis IV/common/estates/*.txt | 1.14 |
| add_faction | `<faction>`<br> The faction to add. | `add_faction = temples` | Adds a faction to the current scope. | Factions are found in /Europa Universalis IV/common/factions/. | 1.1 |
| remove_faction | `<faction>`<br> The faction to remove. | `add_faction = temples` | Removes a faction from the current scope. | Factions are found in /Europa Universalis IV/common/factions/. | 1.1 |
| add_faction_influence | `faction = <faction>`<br> The faction to add influence to.<br> `influence = <int>`<br> The amount of influence to add. | add_faction_influence = { faction = temples influence = 10 } | Adds influence for the defined faction. | Mimics the influence boost from pressing the button in the faction window. | 1.1 |
| set_estate_privilege | `<privilege>`<br> The estate privilege to add.<br> | set_estate_privilege = estate_burghers_monopoly_of_textiles | Adds the specified estate privilege for the current scope. |  | 1.30 |
| remove_estate_privilege | `<privilege>`<br> The estate privilege to remove.<br> | remove_estate_privilege = estate_burghers_monopoly_of_textiles | Removes the specified estate privilege for the current scope. |  | 1.30 |
| set_estate_led_regency_privilege | `random`<br> A random privilege (regent estate only) will be selected.<br> `<privilege>`<br> The estate privilege (regent estate only) to add. | set_estate_led_regency_privilege = random set_estate_led_regency_privilege = estate_nobles_right_of_counsel | Adds the specified estate privilege for the current regent estate. | Must be in an estate-led regency. | 1.31 |
| change_estate_land_share | `estate = <estate>`<br> The estate to modify land share for.<br> `share = <float>`<br> The amount of land share to change by.<br> | change_estate_land_share = { estate = estate_church share = 5 } | Modifies the current land share percentage for the specified estate in the current scope. |  | 1.30 |
| start_estate_agenda | `start_estate_agenda = <agenda>`<br> | `start_estate_agenda = estate_nobles` | Starts the specified estate agenda. |  | 1.30 |

### Ruler

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| change_adm | `<int>`<br> The amount to add or subtract from the ruler's ADM skill. | `change_adm = 1` | Adds ADM skill to the current ruler. |  | 1.1 |
| change_dip | `<int>`<br> The amount to add or subtract from the ruler's DIP skill. | `change_dip = 1` | Adds DIP skill to the current ruler. |  | 1.1 |
| change_mil | `<int>`<br> The amount to add or subtract from the ruler's MIL skill. | `change_mil = 1` | Adds MIL skill to the current ruler. |  | 1.1 |
| add_ruler_personality | `<personality>`<br> The ruler personality to add. | `add_ruler_personality = righteous_personality` | Adds the defined personality to the current ruler. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt. NOTE: Does nothing if the country's religion uses the ancestor mechanic (e.g. Totemist), as this disables the usual ruler personality system. | 1.18 |
| remove_ruler_personality | `<personality>`<br> The ruler personality to remove. | `remove_ruler_personality = righteous_personality` | Removes the defined personality from the current ruler. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt. |  |
| clear_scripted_personalities | `yes`<br> Boolean. | `clear_scipted_personalities = yes` | Removes all defined personalities from both the ruler and heir. |  | 1.? |
| set_ruler_flag | `<flag>`<br> A unique string to identify the ruler flag with. | `set_ruler_flag = my_flag`<br> `set_ruler_flag = my_flag@ROOT`<br> `set_ruler_flag = my_flag@event_target:name` | Defines a ruler flag for the current scope's ruler. | Flags can be appended with scopes or event targets | 1.7 |
| clr_ruler_flag | `<flag>`<br> The unique string of the flag to clear. | `clr_ruler_flag = my_flag`<br> | Clears a ruler flag for the current scope's ruler. |  | 1.7 |
| set_dynasty | `<string> / <scope> / original_dynasty`<br> The dynasty to set.<br> | `set_dynasty = "Smith"`<br> `set_dynasty = FRA`<br> `set_dynasty = original_dynasty` | Sets the dynasty of the current scope's ruler. | If &lt;string&gt; is used it must exist in dynasty_names of any culture or culture group. | 1.1 |
| set_ruler_culture | `<culture>`<br> The culture to change to.<br> | `set_ruler_culture = english`<br> `set_ruler_culture = CAS`<br> `set_ruler_culture = event_target:my_event_target`<br> `set_ruler_culture = variable:my_variable`<br> | Changes the ruler culture of the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| set_ruler_religion | `<religion>`<br> The religion to change to.<br> | `set_ruler_religion = catholic`<br> `set_ruler_religion = CAS`<br> `set_ruler_religion = event_target:my_event_target`<br> `set_ruler_religion = variable:my_variable`<br> | Changes the ruler religion of the current scope. | Religions are found in /Europa Universalis IV/common/religions/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| exile_ruler_as | `<string>`<br> The unique string to identify the exiled ruler with. | `exile_ruler_as = { name = my_exiled_ruler }`<br> | Removes the current ruler of the current scope, saving them to the unique string. |  | 1.12 |
| clear_exiled_ruler | `<string>`<br>The unique string of an exiled ruler. | `clear_exiled_ruler = my_exiled_ruler`<br> | Clears a saved exiled ruler. | Can use this after using the saved exiled ruler in an effect. |  |
| set_ruler | `<string>`<br> The unique string of an exiled ruler. | `set_ruler = my_exiled_ruler`<br> | Makes the exiled ruler the ruler of the current scope. |  | 1.12 |
| kill_ruler | `yes`<br> Boolean. | `kill_ruler = yes`<br> | Kills the ruler of the current scope. |  | 1.1 |
| convert_female_ruler_to_general | `yes`<br> Boolean. | `convert_female_ruler_to_general = yes`<br> | Converts a female ruler into a general. |  | 1.15 |
| convert_ruler_to_general | `yes / <int>`<br> Boolean or Integer. | `convert_ruler_to_general = yes` `convert_ruler_to_general = 50` | Converts a male ruler into a general. If an integer is given then it is used as army tradition during generation. | Supports integer as army tradition as of 1.34. | 1.8 |
| convert_ruler_to_admiral | `yes / <int>`<br> Boolean or Integer. | `convert_ruler_to_admiral = yes` `convert_ruler_to_admiral = 50` | Converts a male ruler into an admiral. If an integer is given then it is used as navy tradition during generation. |  | 1.35 |
| add_ruler_modifier | `name = <name>`<br> The event modifier to add.<br> `duration = <days>`<br> Optional. The number of days to add the ruler modifier for.<br> `hidden = yes`<br> Optional. Whether the ruler modifier is hidden in the government view.<br> `desc = <string`<br> Optional. The string used to override the automatic duration string. | add_ruler_modifier = { name = mad_and_bad duration = -1 desc = MAD_AND_BAD_DESC hidden = yes } | Adds an event modifier to the current scope as a ruler modifier. | Ruler modifiers are cleared when the ruler dies. | 1.1 |
| define_ruler_to_general | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader. `trait = <trait>`<br> Optional. A trait automatically assigned to the leader. `female = <yes/no>`<br> Optional. Defines gender which is NOT inherited from the ruler. Defaults to no/male. | define_ruler_to_general = { fire = 3 shock = 3 manuever = 3 siege = 3 trait = glory_seeker_personality female = yes } | Creates a general from the ruler for the current scope. | Leader traits can be found in /Europa Universalis IV/common/leader_personalities/*.txt. | 1.8 |
| define_leader_to_ruler | `type = general / conquistador / admiral / explorer`<br> The leader type to pick a leader from.<br> `name = <string>`<br> The specific leader to use. Used instead of the *type* parameter.<br> `claim = <int>`<br> Optional. The starting legitimacy of the ruler.<br> `adm = <int>`<br> Optional. The minimum ADM skill roll for the ruler.<br> `dip = <int>`<br> Optional. The minimum DIP skill roll for the ruler.<br> `mil = <int>`<br> Optional. The minimum MIL skill roll for the ruler.<br> `fixed = yes`<br> Optional. Makes the ruler skill roll fixed to the defined minimums.<br> | define_leader_to_ruler = { type = general adm = 3 dip = 3 mil = 3 fixed = yes claim = 100 } define_leader_to_ruler = { name = "John Smith" } | Creates a ruler from a leader for the current scope. |  | 1.12 |
| define_ruler | `name = <string>`<br> Optional. The name of the ruler.<br> `dynasty = <string> / <scope> / original_dynasty`<br> Optional. The dynasty of the ruler. Last name for republican leaders.<br> `age = <years>`<br> Optional. The age of the ruler.<br> `min_age = <int>`<br> Optional. The minimum age of the ruler.<br> `max_age = <int>`<br> Optional. The maximum age of the ruler.<br> `claim = <int>`<br> Optional. The starting legitimacy of the ruler.<br> `adm = <int>`<br> Optional. The minimum ADM skill roll for the ruler.<br> `dip = <int>`<br> Optional. The minimum DIP skill roll for the ruler.<br> `mil = <int>`<br> Optional. The minimum MIL skill roll for the ruler.<br> `fixed = yes`<br> Optional. Makes the ruler skill roll fixed to the defined minimums.<br> `max_random_adm = <int>`<br> Optional. The maximum ADM skill roll for the ruler.<br> `max_random_dip = <int>`<br> Optional. The maximum DIP skill roll for the ruler.<br> `max_random_mil = <int>`<br> Optional. The maximum MIL skill roll for the ruler.<br> `hide_skills = yes`<br> Optional. Hides the skill values for this ruler.<br> `regency = yes`<br> Optional. Makes this ruler as a regent.<br> `regency = { estate = estate_church }`<br> Optional. Defines an estate as regency.<br> `attach_leader = <string>`<br> Optional. The name of the leader to generate with the ruler.<br> `female = yes`<br> Optional. Forces the ruler to be female.<br> `male = yes`<br> Optional. Forces the ruler to be male.<br> `culture = <culture> / <scope>`<br> Optional. The culture of the ruler.<br> `religion = <religion> / <scope>`<br> Optional. The religion of the ruler.<br> `leader = { <leader parameters> }`<br> Optional. Defines the ruler as a general with the defined parameters. | define_ruler = { name = "Ntare I Kivimira" dynasty = "Cambarantama" adm = 5 dip = 4 mil = 4 age = 20 claim = 95 } define_ruler = { culture = event_target:first_ruler_alternative_province hide_skills = yes age = 30 } define_ruler = { dynasty = ROOT culture = ROOT religion = ROOT } define_ruler = { dip = 4 adm = 1 mil = 1 fixed = yes } | Creates the defined ruler for the current scope. | The *culture* and *religion* attributes can utilise [Event Scope Values](variables.md).<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. <br> The *leader* parameter works like the *define_ruler_to_general* effect, and accepts the *trait* argument. | 1.1 |
| define_exiled_ruler | `<string>`The unique string to identify the exiled ruler with. `option = <int>` Optional. Causes different stats to be rolled for each instance of this effect. | define_exiled_ruler = { exiled_as = my_exiled_ruler random_gender = yes min_age = 50 max_age = 75 change_adm = 3 change_dip = -1 change_mil = -1 option = 1 } | Defines a new exiled ruler, saving them to the unique string. | Works similarly to *define_ruler* and accepts the same arguments. |  |

### Consort

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_queen_personality | `<personality>`<br> The consort personality to add. | `add_queen_personality = righteous_personality` | Adds the defined personality to the current consort. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt | 1.18 |
| remove_queen_personality | `<personality>`<br> The consort personality to remove. | `remove_queen_personality = righteous_personality` | Removes the defined personality from the current consort. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt | 1.18 |
| set_consort_flag | `<flag>`<br> A unique string to identify the consort flag with. | `set_consort_flag = my_flag`<br> `set_consort_flag = my_flag@ROOT`<br> `set_consort_flag = my_flag@event_target:name` | Defines a consort flag for the current scope's consort. | Flags can be appended with scopes or event targets | 1.18 |
| clr_consort_flag | `<flag>`<br> The unique string of the flag to clear. | `clr_consort_flag = my_flag`<br> | Clears a consort flag for the current scope's consort. |  | 1.18 |
| set_consort_culture | `<culture>`<br> The culture to change to.<br> | `set_consort_culture = english`<br> `set_consort_culture = CAS`<br> `set_consort_culture = event_target:my_event_target`<br> `set_consort_culture = variable:my_variable`<br> | Changes the consort culture for the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| set_consort_religion | `<religion>`<br> The religion to change to.<br> | `set_consort_religion = catholic`<br> `set_consort_religion = CAS`<br> `set_consort_religion = event_target:my_event_target`<br> `set_consort_religion = variable:my_variable`<br> | Changes the consort religion for the current scope. | Religions are found in /Europa Universalis IV/common/religions/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| change_consort_regent_to_ruler | `yes`<br> Boolean. | `change_consort_regent_to_ruler = yes`<br> | Makes a consort regent into the current ruler for the current scope. |  | 1.18 |
| remove_consort | `yes`<br> Boolean. | `remove_consort = yes`<br> | Removes the current consort for the current scope. |  | 1.18 |
| define_consort | `name = <string>`<br> Optional. The name of the consort.<br> `country_of_origin = <scope>`<br> Optional. The origin country of the consort.<br> `dynasty = <string> / <scope> / original_dynasty`<br> Optional. The dynasty of the consort. `birth_date = <date>`<br> Optional. The birth date of the consort. Can be used instead of the *age* parameter.<br> `age = <years>`<br> Optional. The age of the consort.<br> `adm = <int>`<br> Optional. The ADM skill for the consort.<br> `dip = <int>`<br> Optional. The DIP skill for the consort.<br> `mil = <int>`<br> Optional. The MIL skill for the consort.<br> `hide_skills = yes`<br> Optional. Hides the skill values for this consort. `female = yes`<br> Optional. Forces the consort to be female.<br> `male = yes`<br> Optional. Forces the consort to be male.<br> `culture = <culture> / <scope>`<br> Optional. The culture of the consort.<br> `religion = <religion> / <scope>`<br> Optional. The religion of the consort.<br> | define_consort = { country_of_origin = ROOT religion = ROOT culture = ROOT } define_consort = { name = "Kösem Sultan" culture = greek adm = 5 dip = 4 mil = 5 female = yes } | Creates the defined consort for the current scope. | The skill values are not rolled for consorts, meaning the values set are the exact values a consort gets.<br> The *culture* and *religion* attributes can utilise [Event Scope Values](variables.md).<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.18 |
| exile_consort_as | `<string>` The unique string to identify the exiled ruler with. | `exile_consort_as = my_exiled_consort` | Removes the current consort of the current scope, saving them to the unique string. |  | 1.33 |
| set_consort | `<string>` The unique string of an exiled ruler. | `set_consort = my_exiled_consort` | Makes the exiled consort the consort of the current scope. |  | 1.33 |

### Heir

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| change_heir_adm | `<int>`<br> The amount to add or subtract from the heir's ADM skill. | `change_heir_adm = 1` | Adds ADM skill to the current heir. |  | 1.14 |
| change_heir_dip | `<int>`<br> The amount to add or subtract from the heir's DIP skill. | `change_heir_dip = 1` | Adds DIP skill to the current heir. |  | 1.14 |
| change_heir_mil | `<int>`<br> The amount to add or subtract from the heir's MIL skill. | `change_heir_mil = 1` | Adds MIL skill to the current heir. |  | 1.14 |
| add_heir_personality | `<personality>`<br> The heir personality to add. | `add_heir_personality = righteous_personality` | Adds the defined personality to the current heir. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt | 1.18 |
| remove_heir_personality | `<personality>`<br> The heir personality to remove. | `remove_heir_personality = righteous_personality` | Removes the defined personality from the current heir. | Ruler personalities are found in /Europa Universalis IV/common/ruler_personalities/00_core.txt | 1.18 |
| set_heir_flag | `<flag>`<br> A unique string to identify the heir flag with. | `set_heir_flag = my_flag`<br> `set_heir_flag = my_flag@ROOT`<br> `set_heir_flag = my_flag@event_target:name` | Defines an heir flag for the current scope's heir. | Flags can be appended with scopes or event targets | 1.1 |
| clr_heir_flag | `<flag>`<br> The unique string of the flag to clear. | `clr_heir_flag = my_flag`<br> | Clears an heir flag for the current scope's heir. |  | 1.1 |
| add_heir_claim | `<int>`<br> The amount to add or subtract from the claim. | `add_heir_claim = 10` | Adds to the current scope's heir claim. |  | 1.1 |
| add_heir_support | `<int>`<br> The amount of support to add or subtract to the local heir | `add_heir_support = 10` | Adds to the local heir's support in an Elective Monarchy. |  | 1.7 |
| set_heir_culture | `<culture>`<br> The culture to change to.<br> | `set_heir_culture = english`<br> `set_heir_culture = CAS`<br> `set_heir_culture = event_target:my_event_target`<br> `set_heir_culture = variable:my_variable`<br> | Changes the heir culture of the current scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| set_heir_religion | `<religion>`<br> The religion to change to.<br> | `set_heir_religion = catholic`<br> `set_heir_religion = CAS`<br> `set_heir_religion = event_target:my_event_target`<br> `set_heir_religion = variable:my_variable`<br> | Changes the heir religion of the current scope. | Religions are found in /Europa Universalis IV/common/religions/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.23 |
| exile_heir_as | `<string>`<br> The unique string to identify the exiled heir with. | `exile_heir_as = my_exiled_heir`<br> | Removes the current heir of the current scope, saving them to the unique string. |  | 1.12 |
| set_heir | `<string>`<br> The unique string of an exiled heir. | `set_heir = my_exiled_heir`<br> | Makes the exiled heir the heir of the current scope. |  | 1.12 |
| kill_heir | `allow_new_heir = yes / no`<br> Optional. Whether a new heir is allowed to spawn immediately or not. A new heir is **not** guaranteed. | `kill_heir = {}`<br>`kill_heir = { allow_new_heir = no }` | Kills the heir of the current scope. | Displays heir death message. | 1.1 |
| remove_heir | `allow_new_heir = yes / no`<br> Optional. Whether a new heir is allowed to spawn immediately or not. A new heir is **not** guaranteed. | `remove_heir = {}`<br>`remove_heir = { allow_new_heir = no }` | Removes the heir of the current scope. | Does not display the heir death message. | 1.1 |
| convert_female_heir_to_general | `yes`<br> Boolean. | `convert_female_heir_to_general = yes`<br> | Converts a female heir into a general. |  | 1.15 |
| convert_heir_to_general | `yes`<br> Boolean. | `convert_heir_to_general = yes`<br> | Converts a male heir into a general. |  | 1.8 |
| define_heir_to_general | `shock = <int>`<br> The shock pips of the leader.<br> `fire = <int>`<br> The fire pips of the leader.<br> `manuever = <int>`<br> The maneuver pips of the leader.<br> `siege = <int>`<br> The siege pips of the leader.<br> | define_heir_to_general = { fire = 3 shock = 3 manuever = 3 siege = 3 } | Creates a general from the heir of the current scope. |  | 1.8 |
| define_heir | `name = <string>`<br> Optional. The name of the heir.<br> `dynasty = <string> / <scope> / original_dynasty`<br> Optional. The dynasty of the heir.<br> `age = <years>`<br> Optional. The age of the heir. `monarch_name = <string>`<br> Optional. The monarch name of the heir. This is the name that will be granted to them once the heir's rule starts, which the base game utilizes for regnal numbers.<br> `birth_date = <date>`<br> Optional. The birth date of the heir. Can be used instead of the *age* parameter.<br> `claim = <int>`<br> Optional. The starting legitimacy of the heir.<br> `adm = <int>`<br> Optional. The minimum ADM skill roll for the heir.<br> `dip = <int>`<br> Optional. The minimum DIP skill roll for the heir.<br> `mil = <int>`<br> Optional. The minimum MIL skill roll for the heir.<br> `max_random_adm = <int>`<br> Optional. The maximum ADM skill roll for the heir.<br> `max_random_dip = <int>`<br> Optional. The maximum DIP skill roll for the heir.<br> `max_random_mil = <int>`<br> Optional. The maximum MIL skill roll for the heir.<br> `hide_skills = yes`<br> Optional. Hides the skill values for this heir.<br> `hidden = yes`<br> Optional. Hides the skill values for this heir. Legacy version of *hide_skills*.<br> `no_consort_with_heir = yes`<br> Optional. Makes the heir a child not of the consort, i.e. a bastard<br> `female = yes`<br> Optional. Forces the heir to be female.<br> `male = yes`<br> Optional. Forces the heir to be male.<br> `culture = <culture> / <scope>`<br> Optional. The culture of the heir.<br> `religion = <religion> / <scope>`<br> Optional. The religion of the heir.<br> | define_heir = { dynasty = "Kamegere" claim = 100 } define_heir = { male = yes dynasty = ROOT name = "Viracocha" monarch_name = "Viracocha III" claim = 100 adm = 6 } define_heir = { dynasty = ROOT age = 13 adm = 3 dip = 3 mil = 3 claim = 50 female = yes no_consort_with_heir = yes } | Creates the defined heir for the current scope. | The *culture* and *religion* attributes can utilise [Event Scope Values](variables.md).<br> The *name* parameter can accept a saved name variable, see *set_saved_name* for more context. | 1.1 |

### Holy Roman Empire

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_imperial_influence | `<int>`<br> The amount of influence to add or subtract. | `add_imperial_influence = 10` | Adds Imperial Influence for the current scope. | No effect if not emperor. | 1.1 |
| add_scaled_imperial_influence | `<int>`<br> The amount of influence to add or subtract. | `add_scaled_imperial_influence = 10` | Adds Imperial Influence for the current scope, scaled by the current Imperial Authority value. | No effect if not emperor. | 1.1 |
| elector | `<scope>`<br> The country to make elector.<br> `yes / no`<br> Boolean. | `elector = FRA`<br> `elector = yes` | Makes the defined scope an elector of the Holy Roman Empire. |  | 1.1 |
| revoke_reform | `<reform>`<br> The reform to remove. | `revoke_reform = reichsreform` | Removes an Imperial Reform. | Imperial Reforms are found in /Europa Universalis IV/common/imperial_reforms/00_hre.txt. | 1.1 |
| set_in_empire | `yes`<br> Boolean. | `set_in_empire = yes` | Places the current scope and all owned provinces (if valid) in the empire. |  | 1.12 |
| hre_inheritable | `yes`<br> Boolean. | `hre_inheritable = yes` | Makes the seat of the Emperor inheritable. |  | 1.1 |
| imperial_ban_allowed | `yes`<br> Boolean. | `imperial_ban_allowed = yes` | Enables the Imperial Ban casus belli. |  | 1.1 |
| internal_hre_cb | `no`<br> Boolean. | `internal_hre_cb = no` | Disables casus belli creation for HRE members against one another. |  | 1.1 |
| set_allow_female_emperor | `yes`<br> Boolean. | `set_allow_female_emperor = yes` | Enables female rulers to become emperor. |  | 1.1 |
| dismantle_hre | `yes`<br> Boolean. | `dismantle_hre = yes` | Disbands the HRE and removes all members from it. |  | 1.1 |
| enable_hre_leagues | `yes`<br> Boolean. | `enable_hre_leagues = yes` | Enables the Religious Leagues. |  | 1.8 |
| set_hre_religion | `<religion>`<br> Which religion to set. | `set_hre_religion = catholic` | Makes the defined religion the official religion of the HRE. |  | 1.8 |
| set_hre_heretic_religion | `<religion>`<br> Which religion to set. | `set_hre_heretic_religion = catholic` | Makes the defined religion the heretic religion of the HRE. |  | 1.8 |
| set_hre_religion_locked | `yes`<br> Boolean. | `set_hre_religion_locked = yes` | Locks the official and heretic religion assignments, ending the Religious Leagues. |  | 1.8 |
| set_hre_religion_treaty | `yes`<br> Boolean. | `set_hre_religion_treaty = yes` | Ends the Religious Leagues with no set religions. |  | 1.8 |
| join_league | `<league>`<br> Which league to join. | `join_league = protestant` | Makes the current scope join the specific League. Does not appear to accept scopes like ROOT. | League name is case sensitive. | 1.8 |
| leave_league | `<league>`<br> Which league to leave. | `leave_league = protestant` | Makes the current scope leave the specific League. Does not appear to accept scopes like ROOT. | League name is case sensitive. | 1.8 |
| dismantle_empire_of_china | `yes / no`<br> Boolean. | `dismantle_empire_of_china = yes` | Removes the Empire of China and the Mandate system. |  | 1.20 |
| set_emperor_of_china | `<scope>`<br> Which country to set. | `set_emperor_of_china = MNG` | Sets the current Emperor of China. |  | 1.20 |
| add_mandate | `<int>`<br> The amount of mandate to add or subtract. | `add_mandate = 10` | Adds mandate to the current scope. | No effect if not the emperor of china. | 1.20 |
| set_mandate | `<int>`<br> The amount of mandate to set. | `set_mandate = 10` | Sets the mandate value for the current scope. | No effect if not the emperor of china. | 1.20 |
| set_revolution_target | `<scope>`<br> The country to set. | `set_revolution_target = FRA` | Makes the defined scope the new revolutionary target. | Use **---** to remove the target and not reassign. | 1.1 |
| set_emperor | yes / no <br> Boolean. | set_emperor = yes | Makes the country scope emperor if `yes`, or removes the current emperor if `no`. | `no` will remove the current emperor regardless of scope. NOTE: No popup for this effect. | 1.32 |

### AI

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| set_ai_personality | `personality = <type>`<br> The personality to use.<br> `locked = yes / no`<br> Whether the personality can be re-evaluated and changed. | set_ai_personality = { personality = ai_capitalist locked = yes } | Makes the current scope (if AI) the defined personality. | AI personalities are found in /Europa Universalis IV/common/ai_personalities/00_ai_personalities.txt. | 1.1 |
| set_ai_attitude | `attitude = <type>`<br> The attitude to use.<br> `who = <scope>`<br> Who the attitude is directed against.<br> `locked = yes / no`<br> Whether the attitude can be re-evaluated and changed. | set_ai_attitude = { attitude = attitude_friendly who = FRA locked = yes } | Makes the current scope (if AI) have the defined attitude against the defined scope. | AI attitudes are found in /Europa Universalis IV/common/ai_attitudes/00_ai_attitudes.txt. | 1.1 |

## Province scope

The effects can only be used when in a province scope.

### General

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| province_event | `id = <id>`<br> The event id to fire.<br> `days = <days>`<br> Optional. The number of days to wait after the effect is executed to fire the event.<br> `random = <days>`<br> Optional. The max number of additional days that can be added to the *days* parameter for randomness.<br> `tooltip = <string>`<br> Optional. The tooltip to display in the effect tooltip *country_event* is used in. | province_event = { id = uprising.1 days = 30 random = 15 tooltip = UPRISING_TOOLTIP } | Fire a province event for the current province scope. Appears for the owner of the province scope. | You cannot fire the same event within itself with a delay of 0. | 1.1 |
| add_province_modifier | `name = <name>`<br> The event modifier to add.<br> `duration = <days>`<br> Optional. The number of days to add the province modifier for.<br> `hidden = yes`<br> Optional. Whether the province modifier is hidden in the province view.<br> `desc = <string>`<br> Optional. The string used to override the automatic duration string. | add_province_modifier = { name = annoyed_people duration = -1 desc = annoyed_people_tooltip hidden = yes } | Adds an event modifier to the current province scope as a province modifier. | Modifiers added with this effect are cleared automatically when the province changes ownership. | 1.1 |
| add_permanent_province_modifier | `name = <name>`<br> The event modifier to add.<br> `duration = <days>`<br> Optional. The number of days to add the province modifier for.<br> `desc = <string>`<br> Optional. The string used to override the automatic duration string. `hidden = yes`<br> Optional. Whether this effect is hidden in the tooltip. I does not hide the modifier in the province window.<br> | add_permanent_province_modifier = { name = annoyed_people duration = -1 desc = annoyed_people_tooltip } | Adds an event modifier to the current province scope as a province modifier. | Modifiers added with this effect persist through ownership changes. Take note that you cannot set permanent province modifiers as hidden! | 1.1 |
| extend_province_modifier | `name = <name>`<br> The event modifier to extend.<br> `duration = <days>`<br> | extend_province_modifier = { name = annoyed_people duration = 365 } | Extends the duration of an existing province modifier held by the current province scope. | Modifiers added with this effect persist through ownership changes. | 1.1 |
| remove_province_modifier | `<modifier>`<br> The event modifier to remove. | `remove_province_modifier = annoyed_people` | Removes an already assigned province modifier from the current province scope. |  | 1.1 |
| add_province_triggered_modifier | `<modifier>`<br> The province triggered modifier to add.<br> | add_province_triggered_modifier = test_modifier | Adds a province triggered modifier to the current province scope. |  | 1.24 |
| remove_province_triggered_modifier | `<modifier>`<br> The province triggered modifier to remove.<br> | remove_province_triggered_modifier = test_modifier | Removes a province triggered modifier from the current province scope. |  | 1.24 |
| set_province_flag | `<flag>`<br> A unique string to identify the province flag with. | `set_province_flag = my_flag`<br> `set_province_flag = my_flag@ROOT`<br> `set_province_flag = my_flag@event_target:name` | Defines a province flag for the current province scope. | Flags can be appended with scopes or event targets. Province flags are cleared when a province is decolonised, either through the `decolonize`effect or `cede_province = ---` | 1.1 |
| clr_province_flag | `<flag>`<br> The unique string of a province flag to clear. | `clr_province_flag = my_flag` | Clears a defined province flag for the current province scope. |  | 1.1 |
| change_province_name | `<string>`<br> The name to change to. | `change_province_name = "Paris"` | Changes the province name of the current province scope to the defined name. |  | 1.1 |
| rename_capital | `<string>`<br> The name to change to. | `rename_capital = "Paris"` | Changes the capital name of the current province scope to the defined name. | The capital name is the second name that appears under the province name within the province window. | 1.1 |
| remove_revolution_from_province_effect | `yes / no` Boolean. | remove_revolution_from_province_effect = yes | Removes revolutionary ideas from scoped provice. |  |  |
| change_tribal_land | `<scope>`The scope to give the province as tribal land to. | `change_tribal_land = ROOT` | Changes the tribal owner of the current province scope province to the defined scope. | The tooltip for the effect is bugged as the yellow coloring of the country name doesn't properly stop, potentially making unrelated tooltips yellow. |  |
| set_state_edict | `<string>`<br> The edict to enact. | if = { limit = { is_state = yes } set_state_edict = edict_encourage_development } | Enacts the specified edict in the state of the current province scope. | Will cause a crash if the province scope is not in a state. It must be used in combination with the `is_state = yes` trigger. | 1.37 |
| set_revolution_in_province | `yes`Boolean. | set_revolution_in_province = yes | Sets revolutionary ideas in the province. |  |  |

### Development

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_base_tax | `<int>`<br> The amount of base tax to add or subtract. | `add_base_tax = 1` | Adds base tax to the current province scope. |  | 1.1 |
| add_base_production | `<int>`<br> The amount of base production to add or subtract. | `add_base_production = 1` | Adds base production to the current province scope. |  | 1.1 |
| add_base_manpower | `<int>`<br> The amount of base manpower to add or subtract. | `add_base_manpower = 1` | Adds base manpower to the current province scope. |  | 1.1 |
| add_prosperity | `<int>`<br> The amount of prosperity to add or subtract. | `add_prosperity = 1` | Adds prosperity to the current province scope. |  | 1.20 |
| add_devastation | `<int>`<br> The amount of devastation to add or subtract. | `add_devastation = 1` | Adds devastation to the current province scope. |  | 1.20 |
| add_local_autonomy | `<int>`<br> The amount of local autonomy to add or subtract. | `add_local_autonomy = 10` | Adds local autonomy to the current province scope. |  | 1.8 |
| set_local_autonomy | `<int>`<br> The amount of local autonomy to set. | `set_local_autonomy = 50` | Sets local autonomy for the current province scope. |  | 1.12 |
| change_trade_goods | `<good>`<br> The trade good to set. | `change_trade_goods = grain` | Sets the trade good for the current province scope. | Trade Goods are found in /Europa Universalis IV/common/tradegoods/*.txt. | 1.1 |
| add_latent_trade_goods | `<goods>`<br> The latent trade goods to set. | `add_latent_trade_goods = { coal }` | Sets the latent trade good for the current province scope. | Do not specify `trade_goods = coal` as each item between the braces is interpreted as a trade good, and the tooltip will be bugged. |  |
| remove_latent_trade_goods | `<good>`<br> The latent trade good to remove. | `remove_latent_trade_goods = coal`<br> `remove_latent_trade_goods = all` | Removes the latent trade good for the current province scope. |  |  |
| add_scaled_local_adm_power | `<int>`<br> The amount of administrative power to add or subtract. | `add_scaled_local_adm_power = 10` | Adds Administrative power to the owner of the current province scope, scaling with the base tax. | 1 power per point of yearly base tax. | 1.12 |
| add_scaled_local_dip_power | `<int>`<br> The amount of diplomatic power to add or subtract. | `add_scaled_local_dip_power = 10` | Adds Diplomatic power to the owner of the current province scope, scaling with the base production. | 1 power per point of yearly base production. | 1.12 |
| add_scaled_local_mil_power | `<int>`<br> The amount of military power to add or subtract. | `add_scaled_local_mil_power = 10` | Adds Military power to the owner of the current province scope, scaling with the base manpower. | 1 power per point of yearly base manpower. | 1.12 |
| cancel_construction | `yes`<br> Boolean. | `cancel_construction = yes` | Cancels any construction ongoing in the current province scope. | Constructions are coring, religious conversion, cultural conversion, buildings and great projects. | 1.6 |
| add_great_project | `type = <project>` The great project to add.<br> `instant = yes / no`<br> Defines will Great Project be built instantly or not. | add_great_project = { type = kiel_canal instant = no } | Starts construction of a great project in the current province scope. | Great projects are found in /Europa Universalis IV/common/great_projects/*.txt. | 1.6 |
| move_great_project | `type = <project>` The great project to move. `province = <id>` The province id to move the project to.<br> `instant = yes / no`<br> Defines will Great Project be moved instantly or not. | move_great_project = { type = alhambra province = 370 instant = yes } | Moves defined great project to desired province in the current province scope. Works only if the great project is moveable. | Great projects are found in /Europa Universalis IV/common/great_projects/*.txt. | 1.32 |
| destroy_great_project | `type = <project>`<br> The great project to destroy. | destroy_great_project = { type = chichen_itza } | Destroys the great project defined. | Great projects are found in /Europa Universalis IV/common/great_projects/*.txt. | 1.32 |
| add_great_project_tier | `type = <project>` The Great Project whose tier will be modified `tier = <int>` The amount to modify the tier by | add_great_project_tier = { type = chichen_itza tier = 1 } | Adds `tier` tiers to the Great Project referenced by `type`. If a negative value is given, that many tiers will be removed instead. | Great projects are found in /Europa Universalis IV/common/great_projects/*.txt. `FROM` must be a country scope. |  |
| add_construction_progress | `<float>`<br> The amount of progress to add or subtract. | `add_construction_progress = 0.05` | Changes the construction progress of a building or great project in the current province scope. | Previously affected great projects only but now applies to any construction as of 1.35. | 1.6 |
| add_building | `<building>`<br> The building to add. | `add_building = temple` | Adds the defined building to the current province scope. | Buildings are found in /Europa Universalis IV/common/buildings/*.txt. | 1.1 |
| remove_building | `<building>`<br> The building to remove. | `remove_building = temple` | Removes the defined building to the current province scope. | Buildings are found in /Europa Universalis IV/common/buildings/*.txt. | 1.1 |
| add_building_construction | `building = <building>`<br> The building to construct.<br> `speed = <float>`<br> The speed percentage of the base building speed to use.<br> `cost = <float>`<br> The cost percentage of the base building cost to use.<br> | add_building_construction = { building = temple speed = 0.5 cost = 0.5 } | Starts building construction in the current province scope. | *cost* and *speed* are a percentage of the base value, i.e. *0.5* is 50% of the base value. | 1.11 |
| set_base_tax | `<int>`<br> The amount to set base tax to. | `set_base_tax = 1` | Sets base tax of the current province scope. |  | 1.27 |
| set_base_production | `<int>`<br> The amount to set base production to. | `set_base_production = 1` | Sets base production of the current province scope. |  | 1.27 |
| set_base_manpower | `<int>`<br> The amount to set base manpower to. | `set_base_manpower = 1` | Sets base manpower of the current province scope. |  | 1.27 |
| add_random_development | `<int>`<br> The amount of development to add. | `add_random_development = 1` | Randomly adds the specified amount of base tax, base production, or base manpower to the current province scope. |  | 1.36 |

### Society

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| create_advisor | `<advisor>`<br> The advisor to add. | `create_advisor = treasurer` | Adds the defined advisor for the owner of the current province scope. | Advisors are found in /Europa Universalis IV/common/advisors/*.txt. | 1.1 |
| set_seat_in_parliament | `yes / no`<br> Boolean. | `set_seat_in_parliament = yes` | Adds the current province scope to Parliament. | No effect if the owner of the province does not have a government using **has_parliament**. | 1.12 |
| back_current_issue | `yes / no`<br> Boolean. | `back_current_issue = yes` | Backs or blocks the current issue in Parliament, if the current province scope has a seat. | No effect if the owner of the province does not have a government using **has_parliament**. | 1.12 |
| change_culture | `<culture>`<br> The culture to change to. | `change_culture = english`<br> `change_culture = ENG`<br> `change_culture = event_target:my_event_target`<br> `change_culture = variable:my_variable`<br> | Changes the culture of the current province scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt.<br> Can utilise [Event Scope Values](variables.md). | 1.1 |
| change_original_culture | `<culture>`<br>The culture to change original culture to. | `change_original_culture = english`<br>`change_original_culture = ENG`<br> `change_original_culture = event_target:my_event_target`<br> `change_original_culture = variable:my_variable` | Changes the original culture of the current province scope. | Cultures are found in /Europa Universalis IV/common/cultures/*.txt.<br>Can utilise [Event Scope Values](variables.md). |  |
| add_culture_construction | `yes`<br> Boolean.<br> `speed = <float>`<br> The speed percentage of the base conversion speed to use.<br> `cost = <float>`<br> The cost percentage of the base conversion cost to use.<br> | `add_culture_construction = yes`<br>add_culture_construction = { speed = 0.5 cost = 0.5 } | Starts culture conversion in the current province scope, for the current owner. Target culture is always(?) the primary culture. | Attention: Uses ADM power instead of DIP power.<br>*cost* and *speed* are a percentage of the base value, i.e. *0.5* is 50% of the base value. | 1.12 |
| change_religion | `<religion>`<br> The religion to change to.<br> `<scope>`<br> The religion to change to, derived from the scope. | `change_religion = catholic`<br> `change_religion = CAS`<br> `change_religion = event_target:my_event_target`<br> `change_religion = variable:my_variable`<br> | Changes the religion of the current province scope. | Religions are found in /Europa Universalis IV/common/religions/*.txt<br> Can utilise [Event Scope Values](variables.md). | 1.1 |
| change_to_secondary_religion | `yes`<br> Boolean. | `change_to_secondary_religion = yes` | Changes the religion in the current province scope to the syncretic religion of its owner. |  | 1.14 |
| send_missionary | `yes`<br> Boolean. | `send_missionary = yes` | Starts religious conversion in the current province scope, for the current owner. |  | 1.12 |
| add_cardinal | `yes`<br> Boolean. | `add_cardinal = yes` | Adds a Cardinal to the current province scope, for the current owner. |  | 1.8 |
| remove_cardinal | `yes`<br> Boolean. | `remove_cardinal = yes` | Removes a Cardinal in the current province scope. |  | 1.8 |
| add_reform_center | `<religion>`<br> The religion to use. | `add_reform_center = reformed` | Adds a Center of Reformation for the defined religion in the current province scope. |  | 1.8 |
| remove_reform_center | `<religion>`<br> The religion to use. | `remove_reform_center = reformed` | Removes the Center of Reformation for the defined religion in the current province scope. |  | 1.8 |
| set_in_empire | `yes / no`<br> Boolean. | `set_in_empire = yes` | Places the current province scope in the Holy Roman Empire. |  | 1.1 |
| add_institution_embracement | `which = <institution>`<br> The institution to add to.<br> `value = <int>`<br> The amount of embracement to add or subtract. | add_institution_embracement = { which = feudalism value = 10 } | Adds institution embracement progress for the defined institution in the current province scope. | The defined institution must be enabled for the owner of the province first. | 1.18 |
| reset_golden_age | `yes / no`<br>Boolean. | `reset_golden_age = yes` | Allows the country to click the golden age button again. | No effect if the country is already in golden age. | 1.34 |
| extend_golden_age | `<months>` | `extend_golden_age = 360` | Extends the current golden age by X months. | No effect if the country is not in a golden age. | 1.34 |

### Unrest

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| add_nationalism | `<int>`<br> The amount to add or subtract. | `add_nationalism = 10` | Adds Nationalism to the current province scope. |  | 1.1 |
| add_unrest | `<int>`<br> The amount to add or subtract. | `add_unrest = 10` | Adds Local Unrest to the current province scope. | Appears under *Base Unrest*. | 1.8 |
| create_native | `<int>`<br> The multiplier to use. | `create_native = 1` | Spawns (native population * multiplier) natives in the current province scope, rounded up to nearest 1k stack. | Only useful in colonies; will immediately disappear in cities or uncolonized provinces. | 1.1 |
| create_pirate | `<int>`<br> The size to use. | `create_pirate = 1` | Spawns pirates in the current province scope. | Only spawnable in sea zones and land provinces with ports. | 1.1 |
| create_revolt | `<int>`<br> The size to use. | `create_revolt = 1` | Spawns the most likely rebel type in the current province scope. |  | 1.1 |
| &lt;rebel type&gt; | `<int>`<br> The size to use. | `anti_tax_rebels = 1` | Spawns the defined rebel type in the current province scope. | Rebel types found in /Europa Universalis IV/common/rebel_types/*.txt. | 1.1 |
| spawn_rebels | `type = <type>`<br> The size type to use.<br> `size = <int>`<br> The size to use.<br> `culture = <culture> / <scope>`<br> Optional. The culture the rebels belong to.<br> `religion = <religion> / <scope>`<br> Optional. The religion the rebels belong to.<br> `unrest = <int>`<br> Optional. Adds this amount of unrest to the province the rebels spawn in.<br> `win = yes`<br> Optional. Changes control of the province the rebels spawn in to the rebels.<br> `friend = <scope>`<br> Optional. Associate a country with the rebels.<br> `leader = <string>`<br> Optional. Assigns the rebel leader a specific name. Can use *set_saved_name*.<br> `leader_dynasty = <string>`<br> Optional. Assigns the rebel leader a specific dynasty.<br> `female = yes`<br> Optional. Makes the rebel leader female.<br> `use_heir_as_leader = yes`<br> Optional. Makes the owner's heir the rebel leader. Removes heir.<br> `use_consort_as_leader = yes`<br> Optional. Makes the owner's consort the rebel leader. Removes consort. `separatists_target = <scope>`<br> Optional. Associates the Rebels with a specific target country. `estate = <estate>`<br> Optional. Associates the Rebels with a specific estate. `as_if_faction = yes`<br> Optional. Makes the Rebel size scale with its associated estate. `should_take_capital = yes`<br> Optional. Forces the rebels to always try and take the capital. | spawn_rebels = { type = noble_rebels size = 1 } spawn_rebels = { type = pretender_rebels size = 2 leader = rebel_preacher } spawn_rebels = { type = catholic_rebels size = 2 friend = FROM } | Spawns the defined rebels in the current province scope. | Rebel types found in /Europa Universalis IV/common/rebel_types/*.txt. | 1.1 |

**Note:** The formula for the size of revolts is currently unknown, but likely similar to this:

: number of regiments  = m i n  (   owner forcelimit  , r o u n d  [   (  4.8 + 0.085 ⋅  total development   )  ⋅ ( 1 + 0.03 ⋅  technology level  ) ⋅  (   rebellion size  ⋅ 0.95 + 0.05  )   ]   )     {\displaystyle {{\text{number of regiments}}=min\left({\text{owner forcelimit}},round\left[\left(4.8+0.085\cdot {\text{total development}}\right)\cdot (1+0.03\cdot {\text{technology level}})\cdot \left({\text{rebellion size}}\cdot 0.95+0.05\right)\right]\right)}}  {\displaystyle {{\text{number of regiments}}=min\left({\text{owner forcelimit}},round\left[\left(4.8+0.085\cdot {\text{total development}}\right)\cdot (1+0.03\cdot {\text{technology level}})\cdot \left({\text{rebellion size}}\cdot 0.95+0.05\right)\right]\right)}}

### Colonisation

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| create_colony | `<int>`<br> The initial size of the colony. | random_empty_neighbor_province = { create_colony = 200 } | Starts a colony belonging to the owner of the ROOT province scope. |  | 1.1 |
| add_colonysize | `<int>`<br> The amount of settlers to add. | `add_colonysize = 10` | Adds settlers to the current province scope if a colony. |  | 1.1 |
| multiply_colonysize | `<float>`<br> The multiplier to use. | `multiply_colonysize = 2` | Multiplies the settler count in the current province scope if a colony. |  | 1.1 |
| add_siberian_construction | `<int>`<br> The initial size of the colony. | `add_siberian_construction = 400` | Starts a siberian colony in the current province scope. |  | 1.22 |
| change_native_ferocity | `<int>`<br> The amount to add or subtract. | `change_native_ferocity = 5` | Adds to the Native Ferocity within an uncolonized province. |  | 1.1 |
| change_native_hostileness | `<int>`<br> The amount to add or subtract. | `change_native_hostileness = 5` | Adds to the Native Hostileness within an uncolonized province. |  | 1.1 |
| change_native_size | `<int>`<br> The amount to add or subtract. | `change_native_size = 50` | Adds to the amount of natives within an uncolonized province. |  | 1.1 |
| discover_country | `<scope>`<br> The country that gains vision. | upper_peru_region = { discover_country = FRA } | The defined scope gains vision over the current province scope. | Best used within areas, regions, etc. to add vision. | 1.1 |
| undiscover_country | `<scope>`<br> The country that loses vision. | upper_peru_region = { undiscover_country = FRA } | The defined scope loses vision over the current province scope. | Best used within areas, regions, etc. to remove vision. | 1.1 |
| native_policy | &lt;type&gt; The type of Native Policy to set. | native_policy = native_policy_trade | Changes the current scope's native policy to X. | Note when used within a trigger scope this will instead check if the country has the specific native policy active. | 1.28 |

### Diplomacy

| Name | Parameters | Examples | Description | Notes | Version Added |  |
| --- | --- | --- | --- | --- | --- | --- |
| add_claim | `<scope>`<br> The country that gains the claim. | capital_scope = { add_claim = FRA } | The defined scope gains a claim on the current province scope. |  | 1.1 |  |
| add_core | `<scope>`<br> The country that gains the core. | capital_scope = { add_core = FRA } | The defined scope gains a core on the current province scope. |  | 1.1 |  |
| add_core_construction | `yes`<br> Boolean.<br> `speed = <float>`<br> The speed percentage of the base coring speed to use.<br> `cost = <float>`<br> The cost percentage of the base coring cost to use. | `add_core_construction = yes` add_core_construction = { speed = 0.5 cost = 1 } | Starts core construction in the current province scope, for the current owner.<br>Second instance starts core construction at double the speed and full coring cost. | Minimum core construction time is 1 month | 1.11 |  |
| add_permanent_claim | `<scope>`<br> The country that gains the permanent claim. | capital_scope = { add_permanent_claim = FRA } | The defined scope gains a permanent claim on the current province scope. |  | 1.14 |  |
| add_territorial_core | `<scope>`<br> The country that gains the territorial core. | capital_scope = { add_territorial_core = FRA } | The defined scope gains a territorial core on the current province scope. |  | 1.18 |  |
| cede_province | `<scope>`<br> The country that gains ownership. | capital_scope = { cede_province = FRA } | The defined scope gains ownership of the current province scope. | *previous_owner* can be used to cede ownership to the last previous owner of a province. If you're using an event target, and the event target points to an uncolonized province, this province will become uncolonized. |  | 1.1 |
| change_controller | `<scope>`<br> The country that gains control. | capital_scope = { change_controller = FRA } | The defined scope gains control over the current province scope. | Control here means occupation, not ownership. | 1.1 |  |
| decolonize | &lt;scope&gt; The province that gets decolonized. | 1 = { decolonize = THIS } | The current scope is decolonized. | Can also accept province IDs. | 1.34 |  |
| remove_claim | `<scope>`<br> The country that loses their claim. | capital_scope = { remove_claim = FRA } | The defined scope loses their claim on the current province scope. | Works for both types of claims. | 1.1 |  |
| remove_core | `<scope>`<br> The country that loses their core. | capital_scope = { remove_core = FRA } | The defined scope loses their core on the current province scope. |  | 1.1 |  |
| remove_territorial_core | `<scope>`<br> The country that loses their territorial core. | capital_scope = { remove_territorial_core = FRA } | The defined scope loses their territorial core on the current province scope. |  | 1.18 |  |

### Military

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| artillery | `<scope>`<br> The country scope the artillery belongs to | capital_scope = { artillery = FRA } | Spawns an artillery unit in the current province scope for the defined country scope. | Uses the currently selected artillery unit. | 1.1 |
| revolutionary_guard_artillery | `<scope>`<br>The country scope the revolutionary artillery belongs to | capital_scope = { revolutionary_guard_artillery = FRA } | Spawns a revolutionary artillery unit in the current province scope for the defined country scope. | Uses the currently selected artillery unit. | 1.35 |
| cavalry | `<scope>`<br> The country scope the cavalry belongs to | capital_scope = { cavalry = FRA } | Spawns an cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.1 |
| mercenary_cavalry | `<scope>`<br>The country scope the mercenary cavalry belongs to | capital_scope = { mercenary_cavalry = FRA } | Spawns a mercenary cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.11 |
| cossack_cavalry | `<scope>`<br>The country scope the cossack cavalry belongs to | capital_scope = { cossack_cavalry = ZAZ } | Spawns a cossack cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.33 |
| hussars_cavalry | `<scope>`<br>The country scope the hussars cavalry belongs to | capital_scope = { hussars_cavalry = POL } | Spawns a hussars cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.35 |
| revolutionary_guard_cavalry | `<scope>`<br>The country scope the revolutionary cavalry belongs to | capital_scope = { revolutionary_guard_cavalry = FRA } | Spawns a revolutionary cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.35 |
| banner_cavalry | `<scope>`<br>The country scope the banner cavalry belongs to | capital_scope = { banner_cavalry = MCH } | Spawns a banner cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.35 |
| qizilbash_cavalry | `<scope>`<br>The country scope the qizilbash cavalry belongs to | capital_scope = { qizilbash_cavalry = PER } | Spawns a qizilbash cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.36 |
| mamluks_cavalry | `<scope>`<br>The country scope the mamluks cavalry belongs to | capital_scope = { mamluks_cavalry = MAM } | Spawns a mamluks cavalry unit in the current province scope for the defined country scope. | Uses the currently selected cavalry unit. | 1.36 |
| infantry | `<scope>`<br> The country scope the infantry belongs to | capital_scope = { infantry = FRA } | Spawns an infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.1 |
| mercenary_infantry | `<scope>`<br> The country scope the mercenary infantry belongs to | capital_scope = { mercenary_infantry = FRA } | Spawns an mercenary infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.11 |
| streltsy_infantry | `<scope>`<br> The country scope the streltsy infantry belongs to | capital_scope = { streltsy_infantry = FRA } | Spawns an streltsy infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.22 |
| rajput_infantry | `<scope>`<br> The country scope the rajput infantry belongs to | capital_scope = { rajput_infantry = FRA } | Spawns a rajput infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.26 |
| cawa_infantry | &lt;scope&gt; The country scope the cawa infantry belongs to | capital_scope = { cawa_infantry = ETH } | Spawns a cawa infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.32 |
| carolean_infantry | &lt;scope&gt; The country scope the carolean infantry belongs to | capital_scope = { carolean_infantry = ROOT } | Spawns a carolean infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.34 |
| marine_infantry | `<scope>`<br> The country scope the marine infantry belongs to | capital_scope = { marine_infantry = FRA } | Spawns a marine infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.30 |
| janissary_infantry | `<scope>`<br>The country scope the janissary infantry belongs to | capital_scope = { janissary_infantry = TUR } | Spawns a janissary infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| revolutionary_guard_infantry | `<scope>`<br>The country scope the revolutionary infantry belongs to | capital_scope = { revolutionary_guard_infantry=FRA } | Spawns a revolutionary infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| tercio_infantry | `<scope>`<br>The country scope the tercio infantry belongs to | capital_scope = { tercio_infantry = SPA } | Spawns a tercio infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| musketeer_infantry | `<scope>`<br>The country scope the musketeer infantry belongs to | capital_scope = { musketeer_infantry = FRA } | Spawns a musketeer infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| samurai_infantry | `<scope>`<br>The country scope the samurai infantry belongs to | capital_scope = { samurai_infantry = JAP } | Spawns a samurai infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| cossack_infantry | `<scope>`<br>The country scope the cossack infantry belongs to | capital_scope = { cossack_infantry = ZAZ } | Spawns a cossack infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| banner_infantry | `<scope>`<br>The country scope the banner infantry belongs to | capital_scope = { banner_infantry = MCH } | Spawns a banner infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.35 |
| qizilbash_infantry | `<scope>`<br>The country scope the qizilbash infantry belongs to | capital_scope = { qizilbash_infantry = PER } | Spawns a qizilbash infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.36 |
| mamluks_infantry | `<scope>`<br>The country scope the mamluks infantry belongs to | capital_scope = { mamluks_infantry = MAM } | Spawns a mamluks infantry unit in the current province scope for the defined country scope. | Uses the currently selected infantry unit. | 1.36 |
| heavy_ship | `<scope>`<br> The country scope the ship belongs to | random_owned_province = { limit = { has_port = yes } heavy_ship = FRA } | Spawns a heavy ship unit in the current province scope for the defined country scope. | Uses the defined scope's current heavy ship unit.<br>Requires the current province scope to have a port. | 1.1 |
| man_of_war_heavy | `<scope>`<br>The country scope the ship belongs to | capital_scope = { man_of_war_heavy = GBR } | Spawns a man of war heavy ship unit in the current province scope for the defined country scope. | Uses the defined scope's current heavy ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| galleon_heavy | `<scope>`<br>The country scope the ship belongs to | capital_scope = { galleon_heavy = SPA } | Spawns a galleon heavy ship unit in the current province scope for the defined country scope. | Uses the defined scope's current heavy ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| create_flagship | `<scope>`<br> The province scope in which the flagship spawns. name = "Vittoria" type = galley | random_owned_province = { limit = { has_port = yes } ROOT = { create_flagship = { name = "Vittoria" type = galley } } } | Spawns a flagship unit for the current scope in the defined province scope. | Types light_ship, galley, heavy_ship and transport.<br>Requires the province scope to have a port. | 1.28 |
| light_ship | `<scope>`<br> The country scope the ship belongs to | random_owned_province = { limit = { has_port = yes } light_ship = FRA } | Spawns an light ship unit in the current province scope for the defined country scope. | Uses the defined scope's current light ship unit.<br>Requires the current province scope to have a port. | 1.1 |
| man_of_war_light | `<scope>`<br>The country scope the ship belongs to | capital_scope = { man_of_war_light = GBR } | Spawns a man of war light ship unit in the current province scope for the defined country scope. | Uses the defined scope's current light ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| caravel_light | `<scope>`<br>The country scope the ship belongs to | capital_scope = { caravel_light = SPA } | Spawns a caravel light ship unit in the current province scope for the defined country scope. | Uses the defined scope's current light ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| voc_indiamen_light | `<scope>`<br>The country scope the ship belongs to | capital_scope = { voc_indiamen_light = NED } | Spawns a voc indiamen light ship unit in the current province scope for the defined country scope. | Uses the defined scope's current light ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| galley | `<scope>`<br> The country scope the ship belongs to | random_owned_province = { limit = { has_port = yes } galley = FRA } | Spawns an galley ship unit in the current province scope for the defined country scope. | Uses the defined scope's current galley ship unit.<br>Requires the current province scope to have a port. | 1.1 |
| geobukseon_galley | `<scope>`<br>The country scope the ship belongs to | capital_scope = { geobukseon_galley = KOR } | Spawns a geobukseon galley ship unit in the current province scope for the defined country scope. | Uses the defined scope's current galley ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| galleass_galley | `<scope>`<br>The country scope the ship belongs to | capital_scope = { galleass_galley = VEN } | Spawns a galleass galley ship unit in the current province scope for the defined country scope. | Uses the defined scope's current galley ship unit.<br>Requires the current province scope to have a port. | 1.35 |
| transport | `<scope>`<br> The country scope the ship belongs to | random_owned_province = { limit = { has_port = yes } transport = FRA } | Spawns an transport ship unit in the current province scope for the defined country scope. | Uses the defined scope's current transport ship unit.<br>Requires the current province scope to have a port. | 1.1 |
| &lt;unit name&gt; | `<scope>`<br> The country scope the unit belongs to | capital_scope = { british_redcoat = FRA } | Spawns a specific unit in the current province scope for the defined country scope. | Units can be found in /Europa Universalis IV/common/units/*.txt. | 1.1 |
| kill_leader | `<type>`<br> The leader type to kill. *name* is the specific leader name to target. | `kill_leader = general`<br> `kill_leader = random`<br> `kill_leader = "John Smith` | Kills a leader in the current province scope if they match the type used. | Only works if the leader is assigned to a unit that is stationed in the current province.<br> Possible types: general admiral conquistador explorer random &lt;leader name&gt; | 1.1 |
| kill_units | `who = <scope>`<br> Optional. Which country scopes should be affected.<br> `type = <type>`<br> Optional. Which type of units that should be affected.<br> `amount = <int>`<br> Optional. The specific amount to kill. | kill_units = { who = enemy } kill_units = { who = owner type = infantry } kill_units = { who = controller type = artillery amount = 5 } | Kills units following the defined parameters in the current province scope. | In the *who* parameter, you can use *enemy*, *owner* and *controller*.<br> When used with no parameters, will kill all units within the current province scope.<br> Possible types: infantry cavalry artillery heavy_ship light_ship galley transport &lt;unit_name&gt; | 1.12 |
| add_unit_construction | `type = <type>`<br> Which type of unit to build.<br> `amount = <int>`<br> The amount to build.<br> `speed = <float>`<br> The speed percentage of the base unit construction speed to use.<br> `cost = <float>`<br> The cost percentage of the base unit construction cost to use.<br> `mercenary = yes`<br> Optional. Makes the constructed units mercenaries.<br> | add_unit_construction = { type = light_ship amount = 20 speed = 0.1 cost = 0 } | Constructs the defined units in the current province scope. | Possible types: infantry cavalry artillery heavy_ship light_ship galley transport &lt;unit_name&gt; | 1.1 |
| build_to_forcelimit | `<type> = <float>`<br> The type is any of the base unit types. The value is the percentage of forcelimit. | build_to_forcelimit = { heavy_ship = 0.3 light_ship = 0.3 transport = 0.2 } | Builds the defined units as a percentage of the owner's forcelimit in the current province scope. | 1 is equal to 100% of the owner's forcelimit.<br> Possible types: infantry cavalry artillery heavy_ship light_ship galley transport &lt;unit_name&gt; | 1.1 |
| remove_loot | `who = <scope>`<br> The country scope that receives the loot.<br> `amount = <int>`<br> The amount of loot to take. | remove_loot = { who = ROOT amount = 5 } | Removes loot from the current province scope and grants it to the defined country scope. | The *who* parameter accepts *enemy*, which distributes the loot to all current enemies of the province owner. | 1.15 |
| change_siege | `<int>`<br> The process adjustment to add or subtract. | `change_siege = 5` | Changes the siege progress in the current province scope. |  | 1.1 |
| add_garrison | `<int>`<br>The value to add or subtract from the garrison. | `add_garrison = 1000` | Changes the garrison size in the current province scope. |  | 1.36 |
| clear_rebels | `yes`<br> Boolean | `clear_rebels = yes` | Clears all rebels in the current province scope. |  | 1.29 |

### Trade

| Name | Parameters | Examples | Description | Notes | Version Added |
| --- | --- | --- | --- | --- | --- |
| recall_merchant | `<scope>`<br> The country scope to use. | `recall_merchant = FRA` | Recalls a placed merchant in the current tradenode province scope. | Only works when the current province scope is the location of a tradenode center. | 1.1 |
| add_trade_node_income | `<float>`<br> The amount to add or subtract. | `add_trade_node_income = 10` <br> `add_trade_node_income = 0.5` | Gives money to the country based on its trade income in the node. | Only works when the current province scope is the location of a tradenode center. | 1.1 |
| add_trade_modifier | `who = <scope>`<br> The country scope that receives the modifier.<br> `duration = <days>`<br> The duration of the modifier.<br> `power = <float>`<br> The amount of trade power to add or subtract.<br> `key = <string>`<br> The key to display as the modifier in the tooltip.<br> | add_trade_modifier = { who = ROOT duration = 5475 power = 15 key = STRONG_MERCHANTS } | Adds a trade modifier for the defined country scope in the current tradenode province scope. | Can be added to any province within a tradenode. | 1.1 |
| remove_trade_modifier | `who = <scope>`<br> The country scope that has the trade modifier.<br> `name = <string>`<br> The trade modifier to remove.<br> | remove_trade_modifier = { who = ROOT key = STRONG_MERCHANTS } | Removes a trade modifier for the defined country scope in the current tradenode province scope. |  | 1.1 |
| add_to_trade_company | `<scope>`<br> The country scope to use. | add_to_trade_company = ROOT | Adds province to scopes trade company.will remove state first if it exists. | Will remove state first if it exists. | 1.26 |
| add_trade_company_investment | `investment = <investment_key>`<br> The investment to make.<br> `investor = <scope>`<br> The country investing.<br> | south_lanka_area = { add_trade_company_investment = { investor = ROOT investment = company_warehouse } } | Adds a trade company investment in the provinces area. | investment keys are found in common/tradecompany_investments | 1.26 |
| center_of_trade | `<int>`<br> Center of trade level.<br> | center_of_trade = 2 | Creates a center of trade in the province. Only works if there is no existing center of trade. |  | 1.27 |
| add_center_of_trade_level | `<int>`<br> Amount to increase center of trade level.<br> | add_center_of_trade_level = 1 | Increases the level of a center of trade in the province. A negative number decreases the level of the center of trade. |  | 1.27 |

## Flow control

These are effect scopes that alter the flow of execution in some way.

### Hidden effect

It is possible to hide the automatic tooltip that effect generate, especially if you want the result of the effect to be hidden to the player.

You can do this by using the *hidden_effect* scope around the effects you wish to hide. The format is as follows:

```
hidden_effect = {
    <effects>
}
```

### Tooltip

It is possible to display the automatic tooltip that effects generate without actually executing the effects.

You can do this by using the *tooltip* scope around the effects. The format is as follows:

```
tooltip = {
    <effects>
}
```

### If, Else if and Else

The *if*, *else_if* and *else* scopes are used to introduce effects within an effect scope that hidge on a set of trigger values.

The *if* scope was introduced in Patch 1.1. The format is as follows:

```
if = {
    limit = {
        <triggers>
    }
    
    <effects>
}
```

In Patch 1.23, support for *else_if* and *else* was added. The format is as follows:

```
if = {
    limit = {
        <triggers>
    }
    <effects>
}   
 
# optional - executed when the trigger values return false, and the else_if trigger values return true
else_if = {
    limit = {
        <triggers>
    }
    <effects>
}
    
# optional - executed when the trigger values return false
else = {
    <effects>
}
```

Note that you can nest *if* scopes, allowing for multiple layers of triggers and effects.

### While

The *while* scope is used to repeat execution of a set of effects while a set of trigger values remain true.

Introduced in Patch 1.18, the format is as follows:

```
while = {
    limit = {
        <triggers>
    }
    
    <effects>
}
```

Note:

- A *while* scope loop will continue for 100,000 loops if the trigger values never become false. After which, it will terminate.
- A *while* scope will produce no tooltip.

Due to the nature of execution flow in game, you ideally need to add effects **within** the while scope effect section that make the trigger values false. There is no way to reduce the execution rate, so the effects will be triggered multiple times a second otherwise.

### Trigger switch

The *trigger_switch* scope is used in conjunction with triggers that return single, discrete values. You list each trigger value you wish to act on, and add the effects within. The first valid trigger from the top will occur, the rest are skipped.

The format is as follows:

```
trigger_switch = {
    on_trigger = <trigger>
    <trigger value> = { <effect> }
    <trigger value> = { <effect> }
}
```

As an example, let's say you want to add 1 stability for western countries, and remove 1 stability for eastern countries. You can do this with an *if* scope, but it will be more verbose compared to a *trigger_switch*:

```
trigger_switch = {
    on_trigger = technology_group
    western = { add_stability = 1 }
    eastern = { add_stability = -1 }
}
```

### Random and random lists

It is possible to randomly execute effects with both the *random* and *random_list* scopes.

The *random* scope is used to add a single random roll to a set of effects. The format is as follows:

```
random = { 
    chance = 50 

    <effects>
}
```

The chance is out of 100, and only displays integer values in game, although it does accept decimal values.

The *random_list* scope is used to add different sets of effects to a single random roll. The format is as follows:

```
random_list = {
    <chance> = {
        <effects>
    }
    <chance> = {
        <effects>
    }
}
```

Note that the chance total will be out of 100. If the chance values used do not add up to 100, they will be scaled to maintain the same ratio.

The *random_list* accepts parameters as chance values when in a file in a *scripted_effect*. For example:

```
random_list = {
    $chance_of_secondary$ = { set_country_flag = jewish_advisor }
    $chance_of_primary$ = { set_country_flag = state_religion_advisor }
    $chance_of_secondary$ = { set_country_flag = protestant_or_coptic_advisor }
    $chance_of_secondary$ = { set_country_flag = reformed_or_orthodox_advisor }
    $chance_of_tertiary$ = { set_country_flag = heathen_advisor }
}
```

The *random_list* also accepts 'trigger' and 'modifier' parameters, which can be used to control the the specified &lt;chance&gt;, For example:

```
random_list = {
	20 = {
		add_prestige = 40
		modifier = {
			factor = 2
			tag = CAS
		}
	}
	80 = {
		trigger = {
			alliance_with = FRA
		}
		add_stability = 1
	}
}
```

In this scenario, the chance of receiving 40 prestige is 100%, unless allied to France, in which case it will be 20%. If the country is Castile, then the `<chance>` is multiplied by 2, becoming 40 which will result in a 40 40 + 80 = 33.33 % {\displaystyle {\frac {40}{40+80}}=33.33\%} {\displaystyle {\frac {40}{40+80}}=33.33\%} chance for this outcome if it is also allied with France.

**Note:** It is important to understand that both of these scopes may not always return a random result. This occurs when they are used in a non-seeded script location. An example of this are decisions and any events in the same event chain, using a random scope there will always return the same result everytime the decision is done. To get around this, use a temporary province triggered modifier anywhere to trigger a (separate) event in its on_activation on the next day, or use an on action like on_adm_development for same-day results.

### Scripted effects

Scripted effects are essentially macros that can be used in events, decisions, etc. to improve readability. By keeping the messy code within a scripted effect, it can be easier to maintain readability.

Scripted effects are found in /Europa Universalis IV/common/scripted_effects/*.txt.

Here is a scripted effect that reduces 7 lines down to one:

```
clear_religious_scholar_modifiers_effect = {
	remove_country_modifier = hanafi_scholar_modifier
	remove_country_modifier = hanbali_scholar_modifier
	remove_country_modifier = maliki_scholar_modifier
	remove_country_modifier = shafii_scholar_modifier
	remove_country_modifier = ismaili_scholar_modifier
	remove_country_modifier = jafari_scholar_modifier
	remove_country_modifier = zaidi_scholar_modifier
}
```

In the event the following is added to execute the scripted effect:

```
clear_religious_scholar_modifiers_effect = yes
```

Scripted effects now accepted parameters in Patch 1.23. This means you can pass along data into the scripted effect, allowing for much more generalized usage.

To define a parameter within a scripted effect, simply surround the key with *$* marks. i.e. *$DURATION$*.

Here is a scripted effect that adds or extends **any** province modifier passed to it:

```
add_or_extend_province_modifier_effect = {
	if = {
		limit = {
			has_province_modifier = $MODIFIER$
		}
		extend_province_modifier = { name = $MODIFIER$ duration = $DURATION$ }
	}
	else = {
		add_province_modifier = { name = $MODIFIER$ duration = $DURATION$ }
	}
}
```

In the event the following is added to execute the scripted effect:

```
add_or_extend_province_modifier_effect = { MODIFIER = pasha_removed_modifier DURATION = 3650 }
```

Scripted Effects/Triggers can also accept a special type of argument trigger, which enables a certain block of code when called from in the original event location. This allows for specific actions to be run by the script without the usage of extensive if/else statements.

To define such an argument within a scripted effect, surround the block of code with square brackets [. i.e. [[fort]]

Here is an example of such an argument:

```
add_latest_building = {
	[[fort] # enabled by: "fort = yes"
            $builder$ = {
                trigger_switch = {
                    on_trigger = mil_tech

                    24 = { PREV = { add_building = fort_18th } }
                    19 = { PREV = { add_building = fort_17th } }
                    14 = { PREV = { add_building = fort_16th } }
                    1  = { PREV = { add_building = fort_15th } }
                }
            }
	]
	[[tax] # enabled by: "tax = yes"
            $builder$ = {
                trigger_switch = {
                    on_trigger = adm_tech

                    19 = { PREV = { add_building = cathedral } }
                    1  = { PREV = { add_building = temple    } }
                }
            }
	]
}
```

In the event file we can use this syntax to enable the fort logic, building a fort for ROOT. It supports multiple parameters, so we could in theory enable the tax logic too.

```
add_latest_building = { 
    builder = ROOT # becomes $builder$ in script 
    fort = yes # enables the code inside [[fort]]
    tax = yes # enables the code inside [[tax]]
}
```

## Removed effects

| Effect | Example | Version removed |
| --- | --- | --- |
| add_province_manpower | `add_province_manpower = 1` | 1.12 |
| add_militarised_society | `add_militarised_society = 10` | 1.35 |
| add_revolt_risk | `add_revolt_risk = 5` | 1.8 |
| add_tribal_allegiance | `add_tribal_allegiance = 10` | 1.35 |
| culture_group_union | `culture_group_union = ROOT` | 1.14 |
| create_protectorate | `create_protectorate = ROOT` | 1.20 |
| remove_estate | `remove_estate = estate_nobles` | 1.30 |
| set_estate | `set_estate = estate_nobles` | 1.30 |

**[Modding](../meta/modding.md)**

| Documentation | Effects • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • [Localisation](localisation.md) • [Customizable localization](customizable-localization.md) • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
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
