---
title: List of Effects, Modifiers, Scopes, Triggers, and Localization Strings (Oh My!) _ Paradox Interactive Forums
source: https://forum.paradoxplaza.com/forum/threads/list-of-effects-modifiers-scopes-triggers-and-localization-strings-oh-my.722090/
category: scripting
description: "Community mega-list of effects, modifiers, scopes, triggers and localization strings (forum thread, first post)."
---

# List of Effects, Modifiers, Scopes, Triggers, and Localization Strings (Oh My!) _ Paradox Interactive Forums

**###LAST UPDATED ON 10/19/18###** These are my own personal lists, thus they have some commentary next to some of them and I often write down different variations of effects and triggers to remind myself of all the possible combinations. They have also been categorized in a way that makes sense to me but may be confusing to others. Most effects also have an example of the format, such add_patriarch_authority = 0.25 to show whether they use decimals or whole numbers. If anybody knows of anything that I've missed than post it in this thread and I'll add it to this post. Also, if you notice that I have something wrong than please correct me so that I'm not setting anyone up for failure.

Effects​

```
#############################
# List of EU IV Effects
#############################

clr_global_flag =
set_global_flag =
log = #example log = "change_reform_progress_effect failed!"

tooltip = { } #If you put tooltip = {} around an effect it only shows the tooltip and doesn't actually carry out the effect when the option is selected
custom_tooltip = # Creates a custom tooltip (as in words that the player will see when they look at the options effects). Found in elections, natives, and elsewhere
hidden_effect = {
 
}
highlight = yes #Used in an event option, this highlights the option. Vanilla uses it for options unlocked by ruler personalities.
required_personality = #Place this in an event option and it will add a tooltip that states the option is available due to having that personality

#Only happens if limit is fulfilled
if = {
    limit = {
 
    }
 
}

#Place after an "if" effect. This effect happens when the previous "if" limits return false, but only if the else_if limit returns true
else_if = {
    limit = {
 
    }
 
}
#Place after an "if" effect. This effect happens when any previous "if" and "else_if" limits return false
else = {
 
}

#Scripted Effects (defined in common\scripted_effects)
scripted_effects_name = yes

hide_ambient_object =
show_ambient_object =

#############################
# Other Country Effects
#############################
add_accepted_culture =
change_graphical_culture =
change_primary_culture =
change_tag =
clear_global_event_target =
clear_global_event_targets =
clr_country_flag =
collapse_nation = yes
disband_rebels = #rebel type here, this should disband all rebels of this type in your landsremove_accepted_culture =
remove_country_modifier =
save_event_target_as =
save_global_event_target_as =
set_country_flag = #Can append a scope or event target to the end of a script flag, such as flag_name_@ROOT or flag_name_@event_target:target_name
set_primitive = no
set_revolution_target = #use ROOT, tag, FROM, etc.  Can also use xxx to make it so that no country is the revolution target (i.e. set_revolution_target = xxx )
switch_tag =

add_country_modifier = {
    name = _
    duration = 365
}

#hidden country modifier, usually name of modifier is something timer, i.e. roman_fever_timer
hidden_effect = {
    add_country_modifier = {
        name = _
        duration = 3650
        hidden = yes
    }
}

#Can add a description of the duration, such as "the 18th century"
#Then (with a modifier titled "Prestige Loss") the tooltip will read "England will have Prestige Loss until the 18th century"
add_country_modifier = {
    name =
    duration = -1
    desc = "_"
}

country_event = { id = _ }
country_event = { id = _ tooltip = _ }
country_event = { id = _ days = 3 }
#Example event using all 3
country_event = { id = flavor_fra.3004 days = 10 tooltip = "flavor_fra.EVTTOOLTIP3002" }
#Can randomize the amount of days it'll take to fire
country_event = {
    id = _
    days = 1
    random = 5
}
#Example of all being used from flavorBOH events
#tooltip is most likely the localization
country_event = {
    id = flavor_boh.3
    days = 2500
    random = 100
    tooltip = flavor_boh.2.3
}

change_price = {
    trade_goods =
    key =
    value =
    duration = -1
}
#Value is a modifier, e.g. 0.2 would increase the price of the good by 20%
#Can also have duration be the number of days it lasts until expiring

#Example
change_price = {
    trade_goods = slaves
    key = TRIANGLE_TRADE
    value = 0.5
    duration = -1
}

#Use this feature to create and save a character name, which can be used to define rulers, heirs, consorts, leaders, advisors, and rebel leaders
#Can also use the character name in localization using [Scope.key.GetName]
#The simple type allows you to write out a specific name
set_saved_name = {
    key =
    type = simple
    name = ""
}
#While the adviser type creates a character using a first and last name from the country file
set_saved_name = {
    key =
    type = advisor
    scope =
}
#key = #this is the name you'll use as left side argument and for localization call
#scope = #ROOT, FROM, PREV, TAG, THIS, event_target:name
#Can use the scope to use a name from a particular country's name list

#Remove a saved name
clear_saved_name = key_name

#The on_trigger is the trigger/left side argument, and each set of brackets below represent a left side argument for that trigger.
#Allows you to cut down on your IF brackets by applying a specific effect to each left side argument
#Kind of hard to explain, see the example below
trigger_switch = {
    on_trigger =
 
}
#Example
trigger_switch = {
    on_trigger = technology_group
    western = { set_variable = { which = test value = 1 } }
    eastern = { set_variable = { which = test value = 2 } }
    scandinavian_tech = { set_variable = { which = test value = 3 } }
    muslim = { set_variable = { which = test value = 4 } }
    indian = { set_variable = { which = test value = 5 } }
}

while = {
    limit = {
        check_variable = { which = variable_name value = 1 }
    }
    subtract_variable = { which = variable_name value = 1 }
    add_treasury = 5
}
#The while effect will not produce any tooltip. Also make sure you don't create an endless loop (although there is a fail-safe at 100K loops)

#############################
# Advisors
#############################
create_advisor = #advisor type
kill_advisor = #random, type of advisor, probably can also use specific advisor id, I'm guessing kill advisor completely removes from game
remove_advisor = #random, type of advisor, probably can also use specific advisor id, I'm guessing remove advisor just puts advisor back in the pool.
remove_advisor_by_category = #ADM, DIP, MIL

define_advisor = {
    type =
    name = "_"
    skill = 2
}

#As of 1.11 we can now make female advisers
female = yes

#Can make an adviser 50% cheaper with discount = yes
define_advisor = {
    type =
    skill = 2
    discount = yes
}
#Or specify how much cheaper
define_advisor = {
    type =
    skill = 2
    cost_multiplier = 0.75
}

#Can set religion and culture, but don't have to
define_advisor = {
    type =
    skill =
    culture =
    religion =
}
#For religion and culture, can use ROOT, FROM, PREV, specific religion/culture, event_target:target_name, variable:variable_name, variable:SCOPE:variable_name

#Can also add location of advisor home province, location = #province id, ROOT, FROM, PREV, THIS, etc.
#Example
define_advisor = {
    type = spymaster
    name = "Francis Walsingham"
    location = 235
    skill = 3
}

#############################
# AI Effects (not used in code)
#############################
add_ai_strategy = #never found in code
fixed_ai_strategy = #never found in code
rebuild_ai_attitudes = #never found in code
rebuild_ai_priorities = #never found in code

set_ai_personality = {
    personality =
    locked = no
}

set_ai_attitude = {
    attitude =
    who =
    locked = yes/no
}

#############################
# Diplomatic - most accept TAG, ROOT, FROM, PREV, etc
#############################
add_historical_friend =
add_historical_rival =
add_liberty_desire = 5
add_opinion = { who = _ modifier = _ } #Adds an opinion modifier of the who = to the scope country
add_spy_network_from = { who = _ value = 25 }
add_spy_network_in = { who = _ value = -25 }
add_truce_with =
add_trust = { who = ROOT value = -10 }
add_trust = { who = ROOT value = 10 mutual = yes } #can make trust gain mutual
break_marriage =
break_union =
create_alliance =
create_guarantee =
create_march =
create_marriage =
create_protectorate =
create_union =
create_vassal =
declare_war =
form_coalition_against =
free_vassal = #never found in code
grant_independence = yes
inherit =
join_league =
leave_league =
release =
release_all_subjects = yes
remove_fow = 3 #Remove Fog of War, not sure what the number is, maybe number of months
remove_historical_friend =
remove_historical_rival =
reverse_add_opinion = { who = _ modifier = _ } #Adds an opinion modifier of the scope country to the who =
vassalize =
white_peace =

#Gives the scope country a CB against the target
add_casus_belli = {
    target =
    type =
    months = 1825
}

#Gives the target a CB against the scope country
reverse_add_casus_belli = {
    target =
    type =
    months = 12
}

remove_casus_belli = {
    type =
    target =
}
#can also use reverse
reverse_remove_casus_belli

#Can also add a time frame on the opinion modifier
add_opinion = {
    who =
    modifier =
    years = 50
}

remove_opinion = {
    who =
    modifier =
}

reverse_remove_opinion = {
    who =
    modifier =
}

create_subject = {
    subject_type =
    subject =
}

#Use a CB to declare war, who = the target (use tag, ROOT, etc) and casus_belli = the CB used
#Found in FlavorBUR, Netherlands Independence
declare_war_with_cb = {
    who =
    casus_belli =
}

#Reverse effects are good for random country diplomacy
#Example
random_country = {
    limit = { is_neighbor_of = ROOT }
    reverse_add_casus_belli = {
        target = ROOT
        type = cb_insult
        months = 12
    }
}

#############################
# Economy, Power Currency, and Technology
#############################
add_adm_power = -50
add_adm_tech = 1
add_dip_power = -50
add_dip_tech = 1
add_inflation = 5
change_innovativeness = 1 #innovativeness ranges from 0 to 100
change_technology_group =
add_mercantilism = 5
add_mil_power = -50
add_mil_tech = 1
add_tariff_value = 0.05
add_treasury = 100
add_years_of_income = 0.25
loan_size = 24  #Increases the amount of money loaned, loan size = 1 means each loan will be 1 months income, so loan size = 12 would be 12 months of income per loan.

add_loan = {
    interest_modifier = -0.5
    fixed_interest = yes
    duration = 60
}
#interest_modifier = -1 #would mean no interest on the loan
#fixed_interest = yes #means interest will never change

#############################
# Estates, Factions, Rebels, and Disasters
#############################
add_disaster_modifier = { name = key disaster = disaster_key duration = x }
add_disaster_progress = { disaster = _ value = _ }
add_estate_loyalty = { estate = name loyalty = -15 }
add_faction = #name of faction
add_faction_influence = { faction = _ influence = 5 }
add_incident_variable_value = { incident = _ value = 2 }
create_independent_estate_from_religion = #name of estate
end_disaster = #disaster name
end_incident = #incident name
remove_faction = #name of faction
set_incident_variable_value = { incident = _ value = 2 }

add_estate_influence_modifier = {
    estate =
    desc =
    influence = -10
    duration = 3650
}

add_estate_loyalty_modifier = {
    estate =
    desc =
    loyalty = 10
    duration = 7300
}

#Only estate = estate_name is needed, other lines are optional
create_independent_estate = {
    estate = estate_name
    government = government_name
    government_reform = reform_name
    play_as = yes
}

#############################
# Government
#############################
add_absolutism = 10
add_corruption = 1
add_government_reform = #reform name
add_horde_unity = 5
add_imperial_influence = 10
add_legitimacy = 10
add_meritocracy = 5
add_militarised_society = 20
add_prestige = -5
add_republican_tradition = -10
add_scaled_imperial_influence = 10 #Not sure of the difference between this and the regular adding of imperial influence
add_scaled_republican_tradition = -0.10 #Scaled to the country's election cycle
add_splendor = -50
add_stability = -1
add_tribal_allegiance = 10
adopt_reform_progress = ROOT #Grants the country the current reform progress of the right side scope
change_government =
change_government_reform_progress = 100
change_government_via_reform = #type of government, e.g. monarchy, republic, etc., refunds reform power
change_statists_vs_monarchists = 0.25
change_statists_vs_orangists = 0.25
dissolve_parliament = yes #Removes the Parliament mechanic from the country
lose_reforms = 2 #remove government reforms
reinstate_parliament = yes #Re-adds the Parliament mechanic to a country that had it dissolved
remove_government_reform = #reform name
set_government_rank = 2 #1-3
set_legacy_government =

add_government_power = {
    government_mechanic =
    which =
    amount = 10
}
#government_mechanic = #russian_mechanic, feudal_theocracy_mechanic, tribal_federation_mechanic, mamluk_mechanic, iqta_mechanic
#which = #ADM, DIP, MIL

#Parliament Effects- benefits are based on how many seats there are
add_militarization_scaled_to_seats = 20
add_prestige_scaled_to_seats = 10
add_years_of_manpower_scaled_to_seats = 1
add_years_of_sailors_scaled_to_seats = 1
add_years_of_tax_scaled_to_seats = 1

#############################
# HRE
#############################
add_hre_emperor_modifier =
add_hre_member_modifier =
dismantle_hre = yes
elector = #grants elector status
enable_hre_leagues = yes
hre_inheritable = yes
imperial_ban_allowed = yes
internal_hre_cb = no
remove_hre_emperor_modifier =
remove_hre_member_modifier =
revoke_reform = #never found in code
set_allow_female_emperor = yes
set_hre_heretic_religion =  #name of religion
set_hre_religion = #name of religion
set_hre_religion_locked = yes
set_hre_religion_treaty = yes
set_in_empire = no #No will remove all scope's provinces from the empire, yes will add all scope's provinces

#############################
# Ideas, Policies, and Missions
#############################
add_active_policy =
add_idea =
add_idea_group =
complete_mission = #mission name
remove_idea =
remove_idea_group =
swap_free_idea_group = yes
swap_non_generic_missions = yes

#############################
# Military
#############################
add_army_professionalism = 0.05
add_army_tradition = 10
add_manpower = -8   #can also be a decimal, i.e. 0.1 but not sure if this is 100 manpower or 10% manpower
add_navy_tradition = 10
add_sailors = 1000
add_war_exhaustion = -10
add_yearly_manpower = -0.25 #Not sure what this does yet
add_yearly_sailors = 1.5
change_unit_type =
create_admiral = 10
create_conquistador = 5
create_explorer = 5
create_general = { tradition = 40 }
kill_leader = { type =  } #general, admiral, conquistador, explorer, random, or specific name
raise_war_taxes = yes #Raises war taxes without spending MIL power

#Only thing required is tradition, all other parameters are optional
create_general = {
    tradition = 40
    add_fire = 1
    add_shock = 1
    add_manuever = 1
    add_siege = 1
    culture = _
}
#    culture = #Gives general a random name from this culture

#As of 1.12, leaders no longer have to have a name
define_admiral = {
    name = "_"
    shock = 4
    fire = 4
    manuever = 5
}

define_conquistador = {
    name = "_"
    fire = 3
    shock = 3
    manuever = 3
    siege = 1
}

define_explorer = {
    name = "_"
    fire = 2
    shock = 2
    manuever = 6
    siege = 0
}

define_general = {
    name = "_"
    fire = 3
    shock = 3
    manuever = 3
    siege = 1
}

#Can add this to make a leader female
female = yes

#Add Units- can use province id, i.e. cavalry = 236
#Although vanilla uses unit_type = capital (i.e. infantry = capital) this effect is bugged and doesn't work properly.
artillery =
cavalry =
galley =
heavy_ship =
infantry =
light_ship =
transport =

#Can also add specific units with specific_unit_name = province_id
british_redcoat = 236
twodecker = 236

#The following allows you to build mercenary units- can use province id
mercenary_cavalry = 236
mercenary_infantry =  236

#############################
# Province Effects (Country Scope)
#############################
#Can probably also use tag, ROOT, PREV, etc. with these
add_claim = #province id
add_core = #province id
add_territorial_core = #province id
discover_province = #province id
remove_core = #province id
remove_territorial_core =  #province id
set_capital = #province id
undiscover_province = #province id

#############################
# Random
#############################
#one use for random effects is to put in the immediate = { } for randomness, and then have options play off it
random = {
    chance = 50
    #Effect Here
}

random_list = {
    25 = {
 
    }
    25 = {
 
    }
    25 = {
 
    }
    25 = {
 
    }
}

#############################
# Religion
#############################
add_authority = 5
add_church_aspect = #Aspect's name
add_church_power = 20
add_devotion = 10
add_doom = -5
add_fervor = 10
add_harmonized_religion = #religion name
add_harmony = 10
add_isolationism = 1
add_karma = 10
add_papal_influence = 1
add_patriarch_authority = 0.25  #this is a percentage
add_piety = 0.1
add_reform_desire = 0.01 #this is a percentage
change_personal_deity = #deity's name
change_religion =
enable_religion =  #religion name
excommunicate = #ROOT, TAG, FROM, PREV, etc, if target is already excommunicated then it will be ended
force_converted = yes
remove_church_aspect = #Aspect's name or random
remove_religious_reforms = 2
set_isolationism = 5
set_karma = 10
set_papacy_active = no
set_school_opinion = { who = _ opinion = -1 }

#############################
# Ruler, Heir, and Consort
#############################
add_heir_claim = -20
add_heir_personality = #personality name
add_heir_support = 10
add_queen_personality = #personality name, does not have a tooltip
add_ruler_personality = #personality name
change_adm = 1
change_dip = 1
change_mil = 1
change_consort_regent_to_ruler = yes
change_heir_adm = 1
change_heir_dip = 1
change_heir_mil = 1
clear_scripted_personalities = yes #Removes all ruler personalities. Does not remove heir or consort personalities
clr_consort_flag =
clr_heir_flag =
clr_ruler_flag =
convert_female_heir_to_general = yes
convert_female_ruler_to_general = yes
convert_heir_to_general = yes
convert_ruler_to_general = yes
exile_heir_as = #unique text string, similar to flags.  Also like flags, we can use dynamic strings with @ROOT, TAG, FROM, PREV, etc.
exile_ruler_as = #unique text string, similar to flags.  Also like flags, we can use dynamic strings with @ROOT, TAG, FROM, PREV, etc.
kill_heir = yes
kill_ruler = yes
remove_consort = yes
remove_heir = yes
remove_heir_personality = #personality name
remove_queen_personality = #personality name, does not have a tooltip
remove_ruler_personality = #personality name
set_dynasty = #set dynasty without killing the ruler. Can use tags and a specific dynasty, probably ROOT, FROM, PREV, etc as well
set_consort_culture =  #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
set_consort_flag =
set_consort_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
set_heir = #unique text string previously set with the exile_heir_as effect.
set_heir_culture = #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
set_heir_flag =
set_heir_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
set_ruler = #unique text string previously set with the exile_ruler_as or define_exiled_ruler effects. Setting a ruler will remove any existing heir
set_ruler_culture = #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
set_ruler_flag =
set_ruler_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name

add_ruler_modifier = {
    name = _
    duration = -1
}
#Don't have to have duration
add_ruler_modifier = { name = _ }

#Options for dynasty = , dynasty name, ROOT, FROM, PREV, original_dynasty, historic_dynasty
define_heir = {
    claim = 100
    dynasty = ROOT
    name = "Alexander"
    adm = 3
    dip = 3
    mil = 3
}
#Can also just define one or two ruler stats, leaving rest up for chance
#Can use fixed = yes to make those numbers the heir's exact stats

#As of 1.4, should be able to set age of heir
define_heir = {
    claim = 100
    dynasty = ROOT
    name = "Louis"
    adm = 3
    dip = 3
    mil = 3
    age = 12
}

#Setting heir birth date
define_heir = {
    adm = 1
    dip = 2
    mil = 1
    birth_date = 1440.2.22
}

#Undefined Heir
define_heir = {
    dynasty = ROOT
    claim = 50
}

#Add this to ensure that the heir is male
define_heir = {
    male = yes
}

#Add this for a female heir
define_heir = {
    female = yes
}

#Can hide the stats of the new heir
define_heir = {
    hidden = yes
}
#Or
define_heir = {
    hide_skills = yes
}

#These were added in 1.18
define_heir = {
    dynasty = original_dynasty
    max_random_adm = 5
    max_random_dip = 5
    max_random_mil = 5
}

#Adding this means that the heir is not an offspring of the consort (for example, can be used for bastards)
define_heir = {
    no_consort_with_heir = yes
}

#Can use define_heir to create a consort instead of using define_consort
define_heir = {
    consort = yes
}

define_heir_to_general = {
    fire = 4
    shock = 4
    manuever = 3
    siege = 1
}

#Random but numbers must be at least this high
define_ruler = {
    adm = 1
    dip = 1
    mil = 1
}

#fixed = yes means that these are the exact numbers of the ruler
define_ruler = {
    mil = 1
    adm = 4
    dip = 1
    fixed = yes
}

#As of 1.4, can set age of rulers
define_ruler = {
    adm = 2
    dip = 1
    mil = 2
    age = 28
}
#As of 1.27, can set minimum and maximum age
define_ruler = {
    adm = 2
    dip = 1
    mil = 2
    min_age = 30
    max_age = 50
}

#As of 1.10 can now set starting legitimacy of the ruler
define_ruler = {
    adm = 2
    dip = 1
    mil = 2
    claim = 75
}

#can hide ruler skills from player
define_ruler = {
    hide_skills = yes
}

#Can also set a regency council
define_ruler = {
    regency = yes
}

#Can also just define dynasty
define_ruler = {
    dynasty = Lancaster
}

#Example of turning a current military leader into a ruler
define_ruler = {
    name = "Andrea Doria"
    dynasty = "Doria"
    ADM = 5
    DIP = 5
    MIL = 5
    attach_leader = "Andrea Doria"
}

#Example of making a leader the regent
define_ruler = {
    name = "(Regent) János"
    dynasty = "Hunyadi"
    ADM = 4
    DIP = 5
    MIL = 5
    regency = yes
    attach_leader = "János Hunyadi"
}

#These were added in 1.18
define_ruler = {
    dynasty = original_dynasty
    max_random_adm = 5
    max_random_dip = 5
    max_random_mil = 5
}

#Set ruler's religion and culture
define_ruler = {
    culture =
    religion =
}

#Can have the gender of the ruler be random
define_ruler = {
    random_gender = yes
}

#Set ruler's claim when they came to throne (affects legitimacy)
define_ruler = {
    claim =
}

define_ruler_to_general = {
    fire = 4
    shock = 4
    manuever = 3
    siege = 1
}

#Make a leader into the ruler
define_leader_to_ruler = {
    type =
    claim =
}
#Type- can use general, conquistador, admiral, and explorer
#Can also use the properties fixed/ADM/DIP/MIL, just as in define_ruler, or name instead of type to use a specific leader

define_consort = {
    name = ""
    country_of_origin =
    dynasty = ""
    adm = 3
    dip = 3
    mil = 3
    female = yes
    age = 25
}
#country_of_origin can be a tag, scope, or event target.  Not including this represents domestic spouse
#Can use fixed = yes like with rulers and heirs
#can hide consort skills from player
define_consort = {
    hide_skills = yes
}

#Create an exiled ruler without placing him/her on the throne
#I believe most perimaters used in define_ruler should work here
define_exiled_ruler = {
    exiled_as =
 
}

#############################
# Variables (used in both country and province scope)
#############################
#As of 1.27, can now just write = { variable_name = variable_value } #ex. change_variable  = { grand_embassy = 1 }
change_variable = { which = _ value = 1 }
divide_variable = { which = _ value = 2 }
multiply_variable = { which = _ value = 2 }
set_variable = { which = _ value = 1 }

#Variable effects and triggers can now take a second variable as an argument, can also use OWNER
#Example from Captain Gars
set_variable = { which = var1 value = 5 } # var1 = 5
set_variable = { which = var2 which = var1 } # var2 = 5
change_variable = { which = var2 value = 2 } # var2 = 7
multiply_variable = { which = var1 which = var2 } # var1 = 35
divide_variable = { which = var1 value = 2 } # var1 = 17.5
subtract_variable = { which = var1 which = var2 }

#Variable effects and triggers can now take a scope as an argument
#Example from Captain Gars
multiply_variable = { which = var1 which = FROM }

#Export to Variable- number variables
export_to_variable = {
    which =
    value =
}

#Examples
export_to_variable = {
    which = prestigeVar
    value = prestige
}
export_to_variable = {
    which = stabilityVar
    value = stability
    who = FROM
}
export_to_variable = {
    which = productionEfficiencyVar
    value = modifier:production_efficiency
}
export_to_variable = {
    which = borderDistanceVar
    value = borderDistance
    who = FRA
}

#Export to Variable- non-number variables
export_to_variable = {
    variable_name =
    value =
}

#Examples
export_to_variable = {
    variable_name = given_teacher_culture
    value = adm_advisor_culture
}
export_to_variable = {
    variable_name = my_age
    value = trigger_value:ruler_age
}
export_to_variable = {
    variable_name = their_age
    value = trigger_value:heir_age
    who = FROM
}

#For non-number variables can use the below as a left side argument
new_variable:variable_name
new_variable:ROOT:variable_name
new_variable:FROM:variable_name
new_variable:PREV:variable_name
variable:variable_name
variable:ROOT:variable_name
variable:FROM:variable_name
variable:PREV:variable_name

##
# Allowed arguments for "which" in number variables
##

#Country
ADM
adm_tech
army_size
army_tradition
average_autonomy
average_autonomy_above_min
average_effective_unrest
average_home_autonomy
average_unrest
border_distance #now use "who=" and "with=" to determine targets
capital_distance #now use "who=" and "with=" to determine targets
consort_adm
consort_dip
consort_mil
corruption
DIP
dip_tech
heir_adm
heir_dip
heir_mil
inflation
land_forcelimit
manpower
manpower_percentage
max_manpower
mercantilism
MIL
mil_tech
monthly_income
naval_forcelimit
navy_size
navy_tradition
num_of_cities
num_of_ports
num_of_rebel_armies
num_of_rebel_controlled_provinces
opinion
overextension_percentage
patriarch_authority
piety
prestige
religious_unity
stability
states_development
tolerance_to_this
total_development
trade_income_percentage
trust
treasury
war_exhaustion
years_of_income
+ all global modifiers

#Province
province_trade_power
local_autonomy
base_manpower
base_production
base_tax
development
unrest
nationalism
tolerance_to_this
+ all local modifiers

##
# Allowed arguments for "value" in non-number variables
##
adm_advisor_culture
adm_advisor_religion
consort_adm
consort_culture
consort_dip
consort_mil
consort_religion
culture #province scope
dip_advisor_culture
dip_advisor_religion
dominant_culture
dominant_religion
heir_culture
heir_religion
mil_advisor_culture
mil_advisor_religion
primary_culture
religion
ruler_culture
ruler_religion
secondary_religion

#I believe you can also use any trigger if you first put trigger_value
trigger_value:is_defender_of_faith
trigger_value:heir_age
trigger_value:ruler_age

#############################
# Province Effects (Province Scope)
#############################

##
# Buildings, institutions, and economy
##
add_base_manpower = 1
add_base_production = 1
add_base_tax = 1
add_building = #Building name
add_construction_progress = -0.05 #have only seen this used for great projects
add_core_construction #Unsure of format, probably use "yes" as a right side argument
add_culture_construction = #probably uses "yes"
add_devastation = 80
add_great_project = #specific name
add_next_institution_embracement = 10
add_next_institution_embracement_scaled = 10
add_prosperity = 25
cancel_construction = yes #have only seen this used for great projects
remove_building = #building name
set_base_manpower = 10
set_base_production = 10
set_base_tax = 10

add_building_construction = {
    building = name_of_building
    speed = 1 # 100% of original speed
    cost = 1 # 100% of original cost
}

add_institution_embracement = {
    which = ""
    value = 5
}

remove_loot = {
    who =
    amount = 5
}
#For the who you can use TAG, ROOT, FROM, PREV, enemy, ect.  Using enemy will divide the loot between all enemies present

##
# Colonial and Discovering
##
add_colonysize = 200
add_siberian_construction = 800 #Siberian colony, only valid if country has siberian_frontier idea
change_native_ferocity = -1
change_native_hostileness = -1
change_native_size = -3
create_colony = 200 #As of 1.4 this now takes the actual number of settlers
discover_country =  #discovers the provinces of the scope for the said country (i.e. ROOT, tag, etc)
multiply_colonysize = 0.5
undiscover_country = #undiscovers the provinces of the scope for the said country (i.e. ROOT, tag, etc)

##
# Control, Claims, and Cores
##
add_claim =
add_core =
add_permanent_claim =
add_territorial_core =
cede_province = #TAG, FROM, ROOT, THIS, PREV, previous_owner
change_controller =
change_siege = 20
remove_claim =
remove_core =
remove_territorial_core =

##
# Estates and Parliament
##
back_current_issue = #yes or no
remove_estate = #tooltip doesn't work, states that the province will get the estate
set_estate = #tooltip doesn't show correct influence gain
set_seat_in_parliament = yes #yes or no

##
# Flags, Modifiers, and Events
##
add_province_triggered_modifier =
clr_province_flag =
province_event = { id = _ }
remove_province_modifier =
remove_province_modifier =
set_province_flag =

add_province_modifier = {
    name = _
    duration = 365
}

#Can add a description of the duration, such as "the 18th century"
#Then (with a modifier titled "Prestige Loss") the tooltip will read "England will have Prestige Loss until the 18th century"
add_province_modifier = {
    name = _
    duration = -1
    desc = "_"
}

add_permanent_province_modifier = {
    name =
    duration = -1
}

#Extend a time modifier before it expires
extend_province_modifier = {
    name =
    duration =
}

##
# Military
##
kill_leader = #general, admiral, conquistador, explorer, random, or specific name

kill_units = {
    who =
    type =
    amount =
}
#who = enemy, TAG, ROOT, PREV, FROM, controller, or owner
#type = infantry, cavalry, artillery, ship type, or specific unit
#type is not needed, if not included will default to all

#Add Units, can use specific unit, tag, ROOT, etc.
artillery =
cavalry =
cossack_cavalry =
galley =
heavy_ship =
infantry =
light_ship =
rajput_infantry =
streltsy_infantry =
transport =

#Can also add specific units
british_redcoat = #ROOT, THIS, PREV, FROM, etc
twodecker = #ROOT, THIS, PREV, FROM, etc

#The following allows you to build mercenary units.
mercenary_cavalry = #ROOT, PREV, FROM, TAG, THIS. Specific unit names don't work
mercenary_infantry = #ROOT, PREV, FROM, TAG, THIS. Specific unit names don't work

#type = specific unit name, infantry, cavalry, light ships, etc.
#amount = how many, speed = how fast they will recruit (percentage of normal rate), cost = how much they will cost
add_unit_construction = {
    type =
    amount = 20
    speed = 0.25
    cost = 0
}
#Can also construct mercenary units by adding the following to add_unit_construction
mercenary = yes

#builds this percentage of forcelimit in the province scope
build_to_forcelimit = {
    infantry = 0.6
    cavalry = 0.3
    artillery = 0.1
}
#Same thing with ships
random_owned_province = {
    limit = {
        has_port = yes
    }
    build_to_forcelimit = {
        heavy_ship = 0.3
        light_ship = 0.3
        transport = 0.2
        galley = 0.2
    }
}

#Removes loot from the province
remove_loot = {
    who =
    amount = 5
}
#who = can use enemy to divide the loot up between all enemy countries present in the province (as vanilla does)
#Or you can use a specific tag to give the loot just to that tag.  I'm assuming that we can also use scopes, but this will need to be tested

##
# Other province effects
##
add_scaled_local_adm_power = 0.5 #Gives adm power based on base tax, so 0.5 would give 4 with 8 tax and 1.0 would give 8
add_scaled_local_dip_power = 0.5 #Gives dip power based on base production, so 0.5 would give 4 with 8 production and 1.0 would give 8
add_scaled_local_mil_power = 0.5 #Gives mil power based on base manpower, so 0.5 would give 4 with 8 manpower and 1.0 would give 8
change_culture =  #Can use owner, culture name, ROOT, FROM, PREV, capital, variable:variable_name, variable:SCOPE:variable_name
change_province_name = #new name
create_advisor =  #adivisor type
rename_capital = #new name
set_in_empire = no

##
# Religion
##
add_cardinal = yes
add_reform_center = #name of religion
change_religion =  #Can use owner, religion name, ROOT, FROM, PREV, an event target, heretic (will change it to a random heretic religion), variable:variable_name, variable:SCOPE:variable_name
change_to_secondary_religion = yes
remove_cardinal = yes
remove_reform_center = #Name of religion
send_missionary = yes

##
# Revolts, Rebels, and Autonomy
##
add_local_autonomy = 10
add_nationalism = 10 # Add ten extra years of nationalism
add_unrest = 10
create_native = 1
create_pirate = 1
create_revolt = 2
set_local_autonomy = 25
#Can also use a specific rebel name = 1 (size of rebellion) to create rebels
#Example
noble_rebels = 1

#Another way to spawn rebels, this was used as a random list effect
spawn_rebels = {
    type = _
    size = 2
}

#Can name rebel leader, good for pretender rebel (not sure if can do dynasty, maybe second name is dynasty, i.e. Jane Grey)
spawn_rebels = {
    type =
    size = 1
    leader = "_"
}
culture = ROOT #culture name, rebel, ROOT, PREV, FROM, variable:variable_name, variable:SCOPE:variable_name
female = yes #Make rebel leader female
religion = ROOT #Can set rebel's religion- religion name, ROOT, PREV, FROM
unrest = 15 #adds progress to the rebel faction
use_consort_as_leader = yes #Consort becomes the rebel leader
use_heir_as_leader = yes #Heir becomes the rebel leader
win = yes #to give the rebels control of the province
#For type can use religious_rebels in order to spawn the rebels supporting the religion of the province they spawn in

#Can set rebel friend (tag, ROOT, FROM, etc)
spawn_rebels = {
    type =
    size = 2
    friend =
}

##
# Trade
##
add_center_of_trade_level = 1 #Change level of center of trade
add_to_trade_company = #ROOT, FROM, PREV, THIS
add_trade_company_investment = { investment = investment_name investor = ROOT }
add_trade_node_income = 10 #Inside trade node scope
center_of_trade = 1    #Spawns new center of trade of this level
change_trade_goods =  #Trade good type
recall_merchant = #ROOT, FROM, tag, PREV, etc

#Example
add_trade_modifier = {
    who = ROOT
    duration = 7300
    power = 1
    key = control_of_famagusta
}

remove_trade_modifier = {
    who =
    name =
}

#Inside a region scope, you can apply effects to all the provinces of that region

#############################
# Helpful Scripted Effects
#############################

##
# Country scope
##
remove_non_electors_emperors_from_empire_effect = yes #Removes all the country's provinces from the HRE if they're not the emperor or an elector

##
# Province scope
##
move_capital_effect = yes #Removes country from HRE if new capital is not in HRE, effects for emperor, removes estate from scope, makes scope the new capital

#############################
# Code that doesn't work or has been removed
#############################
add_province_manpower = 1 #removed as of 1.12
add_revolt_risk
add_westernisation = 1
culture_group_union = #Removed as of 1.14
release_vassal =  #Removed as of 1.22
```

Modifiers​

```
#############################
# List of EU IV Modifiers
#############################
picture = "_" (ex. "estuary_icon") #uses graphics from ideas_EU4 folder, this replaces the icon = of EU III

#############################
# Army
#############################
amount_of_banners = 0.25
army_tradition = 1
army_tradition_decay = -0.01
army_tradition_from_battle = 0.5
artillery_bonus_vs_fort = 1
artillery_cost = -0.1
artillery_power = 0.1
backrow_artillery_damage = 0.20
cavalry_cost = -0.2
cavalry_flanking = 0.5
cavalry_power = 0.1
cav_to_inf_ratio = 0.1
defensiveness = 0.25
discipline = 0.05
drill_decay_modifier = -0.25
drill_gain_modifier = 0.5
fire_damage = 0.1
fire_damage_received = -0.5
fort_maintenance_modifier = -0.1
garrison_size = 0.25
general_cost = -0.25
global_garrison_growth = 0.1
global_manpower = 1.0
global_manpower_modifier = 0.1
global_regiment_cost = -0.1
global_regiment_recruit_speed = -0.1
has_banners = 1 #This enables Manchu banners
hostile_attrition = 1
infantry_cost = -0.1
infantry_power = 0.1
is_janissary_modifier = yes #Add this to make modifiers only apply to jannissary units. Without CoC this part is ignored and it becomes a normal modifier
is_rajput_modifier = yes #Add this to make modifiers only apply to Rajput units. Without Dharma this part is ignored and it becomes a normal modifier
land_attrition = -0.25
land_forcelimit = 1
land_forcelimit_modifier = 0.1
land_maintenance_modifier = -0.1
land_morale = 0.25 #as of 1.2 this is now a percentage multiplier
leader_land_fire = 1
leader_land_manuever = 1
leader_land_shock = 1
leader_siege = 1
loot_amount = 0.1
manpower_recovery_speed = 0.25
mercenary_discipline = 0.05
movement_speed = 0.15
possible_condottieri = 0.25
prestige_from_land = 0.5
raze_power_gain = 0.2
recover_army_morale_speed = 0.05
reinforce_cost_modifier = -0.50
reinforce_speed = 0.25
reserves_organisation = 0.25 #Reduced morale damage taken by reserves
rival_border_fort_maintenance = -0.5
siege_blockade_progress = 1
shock_damage = 0.5
shock_damage_received = -0.1
siege_ability = 0.1
yearly_army_professionalism = 0.01

#############################
#Factions
#############################
bureaucrats_influence = 0.1
enuchs_influence = 0.1
temples_influence = 0.1

mr_aristocrats_influence = 0.1
mr_guilds_influence = 0.1
mr_traders_influence = 0.1

#############################
# Colonization
#############################
colonists = 1
colonist_placement_chance = 0.05
global_colonial_growth = 25
global_tariffs = 0.25
native_uprising_chance = -0.25
native_assimilation = 0.25
range = 0.2

#############################
# Diplomatic
#############################
ae_impact = -0.05
diplomats = 1
diplomatic_annexation_cost = -0.25
diplomatic_reputation = 1
diplomatic_upkeep = 1
enemy_core_creation = 0.1
enforce_religion_cost = 0.25
fabricate_claims_time = -0.25
improve_relation_modifier = 0.25
justify_trade_conflict_cost = -0.1
justify_trade_conflict_time = -0.1
power_projection_from_insults = 1
province_warscore_cost = -0.2
rival_change_cost = -0.5
unjustified_demands = -0.5
vassal_forcelimit_bonus = 0.33
vassal_income = 0.1

#############################
# Economy, Technology, Splender
#############################
adm_tech_cost_modifier = -0.1
build_cost = -0.1
build_time = -0.25
development_cost = -0.1
dip_tech_cost_modifier = -0.1
embracement_cost = -0.2
global_institution_spread = 0.05
global_tax_income = 5 #Unaffected by global tax income modifiers
global_tax_modifier = 0.05
inflation_action_cost = -0.1
inflation_reduction = 0.1
institution_spread_from_true_faith = 0.5
interest = -1
mil_tech_cost_modifier = -0.1
monthly_splendor = 1
native_advancement_cost = -0.50
production_efficiency = 0.1
technology_cost = -0.05

#############################
# Government, Advisors, and Rulers
#############################
adm_advisor_cost = -0.1
administrative_efficiency = 0.05
advisor_cost = -0.5
advisor_pool = 1
all_power_cost = -0.05
candidate_random_bonus = 1
core_creation = -0.5
dip_advisor_cost
election_cycle = 1 #Add or reduce years between elections
envoy_travel_time = -0.2
female_advisor_chance = 0.1 #needs to be localized
free_adm_policy = 1
free_dip_policy = 1
free_mil_policy = 1
free_policy = 1
heir_chance = 0.5
horde_unity = 0.5
idea_cost = -0.1
imperial_authority = 0.05
imperial_authority_value = 0.1 #Holy Roman Emperor Authority
imperial_mandate = 0.1
legitimacy = 1
max_absolutism = 5
max_states = 5
meritocracy = 0.5
migration_cooldown = -0.1
mil_advisor_cost = -0.1
monarch_admin_power = 1
monarch_diplomatic_power = 1
monarch_military_power = 1
monthly_militarized_society = -0.05
monthly_support_heir_gain = 0.25
possible_adm_policy = 1
possible_dip_policy = 1
possible_mil_policy
prestige = 1
prestige_decay = -0.01
reelection_cost = -0.1
reform_progress_growth = 0.15
republican_tradition = 0.01
same_culture_advisor_cost = -0.25
state_maintenance_modifier = -0.25
yearly_absolutism = 0.1
yearly_corruption = -0.1

#############################
# Idea Modifiers (can only be used with ideas) and other rules
#############################
important = yes #Can be placed in an idea group (between category and bonus). Makes AI prioritize group when spending power.

auto_explore_adjacent_to_colony = yes #Russia's Idea
cb_on_government_enemies = yes #Diplomatic Idea
cb_on_overseas = yes #Expansion Idea, CB on all Indian, Chinese, Sub-Saharan, and Nomad tech group nations (must be in Asia and not primitives) if a higher tech group
cb_on_primitives = yes #Exploration and US Idea, CB on all pagans
cb_on_religious_enemies = yes #Religious Idea, CB on all other religious groups
extra_manpower_at_religious_war = yes #Ottoman Idea, 3X manpower in religious wars
idea_claim_colonies = yes #Spain's Idea, Allows Spain to claim any province owned by a colonial country or that is overseas
may_explore = yes #Exploration and Norway Idea
may_perform_slave_raid = yes
may_recruit_female_generals = yes
no_religion_penalty = yes #Hungary's and US Ideas, negative religious tolerance no longer gives any penalties
reduced_stab_impacts = yes #Diplomatic Ideas, lower impact on stability from diplomatic actions
sea_repair = yes #Naval Idea

##
# Other Rules (found in Ages)
##
rule = {  } #these are inside the rule scope
attack_bonus_in_capital_terrain = yes
can_bypass_forts = yes
can_chain_claim = yes
can_colony_boost_development = yes
can_transfer_vassal_wargoal = yes
ignore_coring_distance = yes
force_march_free = yes
free_maintenance_on_expl_conq = yes

#############################
# Military and Mercenaries
#############################
free_leader_pool = 1
leader_cost = -0.1
mercenary_cost = -0.25
merc_maintenance_modifier = -0.25
possible_condottieri = 0.5   #no icon as of 1.19
possible_mercenaries = 1.0
war_exhaustion = -0.1
war_exhaustion_cost = -0.2
war_taxes_cost_modifier = -0.5

#############################
# Navy
#############################
blockade_efficiency = 0.5
capture_ship_chance = 0.2
galley_cost = -0.25
galley_power = 0.1
global_naval_engagement_modifier = 0.5
global_sailors = 1000
global_sailors_modifier = 0.25
global_ship_cost = -0.1
global_ship_recruit_speed = -0.1
global_ship_repair = 0.2
global_ship_trade_power = 0.2
heavy_ship_cost = -0.25
heavy_ship_power = 0.1
leader_naval_fire = 1
leader_naval_manuever = 1
leader_naval_shock = 1
light_ship_cost = -0.25
light_ship_power = 0.1
naval_attrition = -0.25
naval_forcelimit = 1
naval_forcelimit_modifier = 0.25
naval_maintenance_modifier = -0.25
naval_morale = 0.25 #as of 1.2 this is now a percentage multiplier
naval_tradition_from_battle = 0.5
navy_tradition = 1
navy_tradition_decay = -0.01
prestige_from_naval = 0.5
privateer_efficiency = 0.25
recover_navy_morale_speed = 0.05
sailor_maintenance_modifer = -0.1
sailors_recovery_speed = 0.25
ship_durability = 0.1 #According to Johan this is the same as Military Tactics for Ships
sunk_ship_morale_hit_recieved = -0.2
ship_power_propagation = 0.2
transport_cost = -0.25
transport_power = 0.1

#############################
# Religion
#############################
church_power_modifier = 0.1
devotion = 0.5
global_heretic_missionary_strength = 0.03
global_missionary_strength = 0.02
harmonization_speed = 0.1
missionaries = 1
monthly_fervor_increase = 1
monthly_karma =
monthly_piety = 0.002
papal_influence = 1
prestige_per_development_from_conversion = 0.3
religion = yes #If an event modifier has this it'll be removed if the country changes religion
religious_unity = 0.5
secondary_religion = yes #If an event modifier has this it'll be removed if the country changes its syncretic faith
tolerance_heathen = 1
tolerance_heretic = 1
tolerance_own = 1
warscore_cost_vs_other_religion = -0.1
yearly_harmony = 0.25

#############################
# Revolts, Stability, Culture, and Spies
#############################
autonomy_change_time = -0.5
core_decay_on_your_own = -0.5
culture_conversion_cost = -0.25
discovered_relations_impact = -0.25
global_autonomy = 0.05 #Per month
global_unrest = -3
global_spy_defence = 0.2
harsh_treatment_cost = -0.15
liberty_desire = 10 #Used in the subject's scope
liberty_desire_from_subject_development = -0.33
min_autonomy = 50
min_autonomy_in_territories = -0.1
num_accepted_cultures = 2
promote_culture_cost = -0.25
rebel_support_efficiency = 0.5
reduced_liberty_desire = 10 #Used in the overlord's scope
reduced_liberty_desire_on_same_continent = 25
spy_offence = 0.1
stability_cost_modifier = -0.1
years_of_nationalism = -10

#############################
# Trade
#############################
caravan_power = 0.2
embargo_efficiency = 0.25
global_foreign_trade_power = 0.1
global_own_trade_power = 0.1
global_prov_trade_power_modifier = 0.1
global_trade_goods_size_modifier = 0.1
global_trade_power = 0.1
merchants = 1
placed_merchant_power = 5
trade_efficiency = 0.05
trade_range_modifier = 0.25
trade_steering = 0.25

#############################
# Province
#############################
#Army
attrition = 5
garrison_growth = 0.05
fort_level = 1
local_amount_of_banners = 0.1
local_defensiveness = 0.1
local_friendly_movement_speed = 0.1
local_hostile_attrition = 1
has_banners = 1 #Enables province to provide Manchu banners
local_hostile_movement_speed = -0.2
local_manpower = 0.05
local_manpower_modifier = 0.2
local_regiment_cost = -0.05
regiment_recruit_speed = -0.1
max_attrition = 5
supply_limit = 0.5
supply_limit_modifier = -0.1

#Colony
local_colonial_growth = 10
local_colonist_placement_chance = 0.1

#Economy, Buildings, Institutions
allowed_num_of_buildings = 1
cs_only_local_development_cost = -0.1 #Unlike local_development_cost this won't be converted if the player doesn't own Common Sense
inflation_reduction_local = 0.1
institution_growth = 5
local_build_cost = 0.15
local_build_time = -0.5
local_development_cost = -0.1
local_institution_spread = 0.1
local_monthly_devastation = 0.05
local_production_efficiency = 0.25
local_state_maintenance_modifier = -0.25
local_tax_modifier = 0.1
tax_income = 1

#Navy
local_naval_engagement_modifier = 0.10 #Only used in sea provinces
local_sailors_modifier = 0.5
local_ship_cost = -0.1
local_ship_repair = 0.25
ship_recruit_speed = -0.1

#Religion and Culture
local_culture_conversion_cost = -0.25
local_missionary_strength = 0.001
local_religious_unity_contribution = -1
religious_conversion_resistance = 0.90

#Rebels and Autonomy
local_autonomy = 0.05 #Per month
local_unrest = -1
local_years_of_nationalism = -5
min_local_autonomy = 50

#Trade
province_trade_power_modifier = 0.25
province_trade_power_value = 1
trade_goods_size = 0.2
trade_goods_size_modifier = 0.25
trade_value = 1
trade_value_modifier = 0.25

#Other
local_core_creation = 0.5

#############################
# Removed
#############################
accepted_culture_threshold = -0.5 #Removed as of 1.18
build_power_cost = -0.2 #Removed as of 1.12
colonial_liberty_desire = 0.02 #Removed as of 1.10
colonist_time #Removed as of 1.4
global_revolt_risk #Removed as of 1.8
global_trade_goods_size = 0.05 #Removed as of 1.20
global_trade_income_modifier #Removed as of 1.13
leader_fire #Removed as of 1.6
leader_shock #Removed as of 1.6
local_movement_speed = 0.1 #Removed as of 1.20
local_revolt_risk #Removed as of 1.8
local_spy_defence = 0.25 #Removed as of 1.16
local_tariffs #Removed as of 1.4
may_force_march = yes #Removed as of 1.10
may_agitate_for_liberty = yes #Removed as of 1.16
may_infiltrate_administration = yes #Removed as of 1.16
may_sabotage_reputation = yes #Removed as of 1.16
may_sow_discontent = yes #Removed as of 1.16
may_study_technology = yes #Removed as of 1.16
merchant_present_inland = 5 #Removed as of 1.10
merchant_steering_to_inland = 10 #Removed as of 1.10
minimum_revolt_risk = 1 #Removed as of 1.8
no_cost_for_reinforcing = yes #Removed as of 1.19
overseas_income #Removed as of 1.4
reduced_native_attacks = yes #Idea modifier, Removed as of 1.14
relations_decay_of_me = 0.3 #Removed as of 1.19
```

Scopes​

Here is a link to a post by Captain Gars that explains how scopes are used in EU IV (good for all of us EU III modders :). http://forum.paradoxplaza.com/forum...ons-thread&p=15974489&viewfull=1#post15974489 A note on ROOT- Several vanilla province events use ROOT where it refers to the owner rather than the province. I have tested and confirmed that ROOT within a province event can refer to either the province or the owner. I believe it is dependent on the particular trigger/effect.

```
#############################
# List of EU IV Scopes
#############################
regions, continents, and province ids can be used as scopes as well
Also can use PREV, ROOT, FROM, tags, THIS

#Can use your event targets as a scope
event_target:name_of_custom_event_target

#############################
# Unit Scopes
#############################

#Triggers
any_army = {  }

#Used inside unit scope
unit_owner = {  }

#############################
# Country Trigger Scopes
#############################
all_ally = {  }
all_coalition_member = {  } #never found in code
all_countries_including_self = {  }
all_country = {  }
all_elector = {  }
all_enemy_country = {  }
all_known_country = {  }
all_local_enemy = {  }
all_neighbor_country = {  }
all_rival_country = {  }
all_subject_country = {  }
any_ally = {  }
any_coalition_member = {  } #never found in code
any_country = {  }
any_elector = {  } #never found in code
any_enemy_country = {  }
any_known_country = {  }
any_local_enemy = {  } #never found in code
any_neighbor_country = {  }
any_rival_country = {  }
any_subject_country = {  }
colonial_parent = {  }
crusade_target = {  }
emperor = {  }
overlord = {  }
revolution_target = {  }

#############################
# Country Effect Scopes
#############################
colonial_parent = {  }
emperor = {  }  #I don't think that it uses limit because I always see it in an IF scope

every_ally = {
    limit = {
    }
 
}

every_coalition_member = {
    limit = {
    }
 
}

every_country = {
    limit = {
    }
 
}

every_elector = {
    limit = {
    }
 
}

every_enemy_country = {
    limit = {
    }
 
}

every_known_country = {
    limit = {
    }
 
}

every_local_enemy = {
    limit = {
    }
 
}

every_neighbor_country = {
    limit = {
    }
 
}

every_rival_country = {
    limit = {
    }
 
}

#In 1.4 patch notes, but not found in code
every_subject_country = {
    limit = {
    }
 
}

#can use if inside of an if = scope as well
if = {
    limit = {
    }
 
}

overlord = {  }

random_ally = {
    limit = {
    }
 
}

random_coalition_member = {
    limit = {
    }
 
}

random_country = {
    limit = {
    }
 
}

random_elector = {
    limit = {
    }
 
}

random_enemy_country = {
    limit = {
    }
 
}

random_known_country = {
    limit = {
    }
 
}

random_local_enemy = {
    limit = {
    }
 
}

random_neighbor_country = {
    limit = {
    }
 
}

random_rival_country = {
    limit = {
    }
 
}

random_subject_country = {
    limit = {
    }
 
}

#place whatever within the hidden effect and player can't see it
#Can place country scopes or province scopes in hidden effect
hidden_effect = {
}

#hidden_effect could also be inside or outside if = scope
hidden_effect = {
    if = {
        limit = {
        }
 
    }
}

#############################
# Province Trigger Scopes
#############################
##
#In a Country Scope
##
all_active_trade_node = {  }
all_core_province = {  }
all_heretic_province = {  }
all_owned_province = {  }
all_province = {  }
all_state_province = {  }
all_states = {  }
all_trade_node = {  }
any_active_trade_node = {  }  #Empty trigger means its true if we got any placed trader.  Many uses, can specify region/continent, who ownes provinces in it
any_core_province = {  }
any_heretic_province = {  }
any_owned_province = {  }
any_province = {  }
any_trade_node = {  }
area_name = {  }
capital_scope = {  }
home_trade_node = {  }
province_group_name = {  }
region_name = { } #Can also include type = all to check that all provinces in the region return true for the trigger
superregion_name = {  }
trade_company_region_name = { } #can use a specific trade company region name as a scope

##
#In a Province Scope
##
all_empty_neighbor_province = {  }
all_neighbor_province = {  } #does not target empty provinces
all_province_in_state = {  }
all_trade_node_member_province = {  }
any_empty_neighbor_province = {  }
any_friendly_coast_border_province = {  }
any_neighbor_province = {  } #does not target empty provinces
any_province_in_state = {  }
any_trade_node_member_province = {  } #Inside of the any_active_trade_node = {  }
area_name = {  }
region_name = {  }
sea_zone = { } #The sea province where the province's port accesses, check if two countries share a sea zone allowing island nations to have "neighbors" in a trigger.

#############################
# Province Effect Scopes
#############################
##
#In a Country Scope
##
capital_scope = {  }

every_core_province = {
    limit = {
    }
 
}

every_heretic_province = {
    limit = {
    }
 
}

every_owned_province = {
    limit = {
    }
 
}

every_province = {
    limit = {
    }
 
}

every_province_in_state = {
    limit = {
    }
 
}

random_core_province = {
    limit = {
    }
 
}

random_heretic_province = {
    limit = {
    }
 
}

random_owned_area = {
    limit = {
    }
}

random_owned_province = {
    limit = {
    }
 
}

random_province_in_state = {
    limit = {
    }
 
}

##
#In a Province Scope
##
area_name = {  }
region_name = {  }

every_empty_neighbor_province = {
    limit = {
    }
 
}

every_neighbor_province = {
    limit = {
    }
 
}

random_empty_neighbor_province = {
    limit = {
    }
 
}

random_neighbor_province = {
    limit = {
    }
 
}

random_province = {
    limit = {
    }
 
}

sea_zone = { } #The sea province where the province's port accesses, check if two countries share a sea zone allowing island nations to have "neighbors" in a trigger.

####################################################
# Country Scopes That Must Be In a Province Scope
####################################################
##
#Triggers
##
all_core_country = {  }
any_core_country = {  }

##
#Effects
##
every_core_country = {
    limit = {
    }
 
}

random_core_country = {
    limit = {
    }
 
}
##
#Both
##
controller = {  }
owner = {  }

####################################################
# Trade Scopes (Inside a country Scope)
# All of these are province scopes
####################################################
##
#Triggers
##
all_active_trade_node = {  }
all_trade_node = {  }
any_active_trade_node = {  }  #Empty trigger means its true if we got any placed trader.  Many uses, can specify region/continent, who ownes provinces in it
any_trade_node = {  }
home_trade_node = {  }

##
#Effects
##
every_active_trade_node = {
    limit = {
    }
 
}

#not sure if this one works
every_trade_node = {
    limit = {
    }
 
}

random_active_trade_node = {
    limit = {
    }
 
}

random_trade_node = {
    limit = {
    }
 
}

####################################################
# Inside Trade Scopes (must be inside a trade node scope)
# Must be inside trade node scope (province scope)
####################################################
##
#Country
##

#Triggers
all_privateering_country = {  }
all_trade_node_member_country = {  }
any_privateering_country = {  }
any_trade_node_member_country = {  }
most_province_trade_power = {  } #probably refers to the country with the most trade power from provinces in a node
strongest_trade_power = {  }

#Effects
every_trade_node_member_country = {  }
most_province_trade_power = {  } #probably refers to the country with the most trade power from provinces in a node
random_trade_node_member_country = {  }

every_privateering_country = {
    limit = {
    }
 
}

random_privateering_country = {
    limit = {
    }
 
}

##
#Province
##

#Triggers
all_trade_node_member_province = {  }
any_trade_node_member_province = {  }

#Effects
every_trade_node_member_province = {
    limit = {
    }
 
}

random_trade_node_member_province = {
    limit = {
    }
 
}

########################################################
# Mission Scopes (province and country not separated, noted to side)
########################################################
##
#Triggers
##
all_target_province = {  } #province scope
any_target_province = {  } #province scope

##
#Effects
##
every_target_province = {  } #province scope
random_target_province = {  } #province scope
```

Triggers​

```
#############################
# List of EU IV Triggers
#############################
(ROOT, FROM, tag, REB, owner, PREV, THIS, emperor)

hidden_trigger = {
 
}
custom_trigger_tooltip = {
    tooltip =
 
}
has_dlc =
has_custom_ideas = yes
has_global_flag =
had_global_flag = { flag = _ days = 365 }
ironman = yes
is_playing_custom_nation = no
log =
map_setup = #map_setup_random
nation_designer_points = 200 #checks how many points were used to create nation in the nation designer
normal_or_historical_nations = yes
normal_province_values = yes
num_of_custom_nations = 1
real_day_of_year =
real_month_of_year =
start_date = 1444.11.11 #or whichever date you want to check for, will only return true if the game was started on this specific date
started_in = 1444.11.11 #or whichever date you want to check for, returns true if the game was started on or after this date. Localization is currently messed for this trigger
always = no #Will make it so that an event will never fire, if put in the potential of a decision then it will never be available, if in the allow of the decision then it can't be enacted.

if = {
    limit = {
        #who this trigger applies to
    }
    #triggers for those that satisfy the limit
}
#Place after an "if" trigger. This trigger set applies when the previous "if" limits return false, but only if the else_if limit returns true
else_if = {
    limit = {
 
    }
 
}
#Place after an "if" trigger. This trigger happens when any previous "if" and "else_if" limits return false
else = {
 
}

#Scripted Triggers (defined in common\scripted_triggers)
scripted_triggers_name = yes #no doesn't work, must use NOT = { scripted_triggers_name = yes }

#######################################
# Both Triggers (province and country)
#######################################
is_month =
is_year =

#Used for counting provinces, put any trigger(s) after value = and it returns true if at least that number of provinces (the value) return true for the trigger.
num_of_owned_provinces_with = {
    value = 2
 
}

#############################
# Other Country Triggers
#############################
ai = yes
exists = yes #Can also use tag
great_power_rank = 1
had_country_flag = { flag = _ days = 365 }
has_country_flag =
has_country_modifier =
has_first_revolution_started = yes
has_game_started = yes
has_mission = #mission name, checks if scope has the mission available
has_saved_event_target =
has_switched_nation = no
in_golden_age = yes
is_great_power = yes
is_revolution_target = yes
luck = no
mission_completed = #mission name
num_of_cities = 3 #can also use ROOT, FROM, PREV, tag, etc to compare country size
revolution_target_exists = yes
tag =
was_player = no
was_tag =

#Following Trigger has two separate uses
calc_true_if = {
    #triggers
    amount = 3
}

#It can be used with multiple triggers, and it returns true if at least X amount of the triggers return true
calc_true_if = {
    ADM = 4
    religion = catholic
    full_idea_group = religious_ideas
    religious_unity = 1.0
    is_papal_controller = yes
    amount = 3
}
#So this will return true if at least 3 of these 5 triggers are true

#This trigger funtions differently if using one of the all_ triggers
#Country Scope Example
calc_true_if = {
    all_country = {
        religion = protestant
    }
    amount = 5
}
#This will return true if there are at least 5 Protestant countries in the world

#Province Scope Example
calc_true_if = {
    all_owned_province = {
        has_terrain = marsh
    }
    amount = 2
}
#This will return true if the scope has at least two provinces that have the marsh terrain

has_global_modifier_value = {
    which =
    value =
}

#Example
has_global_modifier_value = {
    which = cavalry_power
    value = 0.5
}

#Can use building names as a trigger to check that country has a certain number of a building
name_of_building = 3  #ex. university = 1

#############################
# AI Only Triggers
#############################
ai = yes
ai_attitude = { who = _ attitude = _ }
ai_wants_to_raise_cossack = yes #checks if the AI is interested in more cossack units
is_in_important_war = yes #checks if the AI thinks it is in a war for its own survival
personality = #use one of the ai personalities

#############################
# Army
#############################
army_professionalism = 0.2 #Can also use scopes as a left side argument
army_size = #Can use a number here to check army size. Can use tag, ROOT, FROM, PREV,etc to compare num of regiments
army_size_percentage = 0.7 #percentage of forcelimit used
army_tradition = 10
artillery_fraction = #should be a decimal
cavalry_fraction = #should be a decimal
has_commanding_three_star = yes
infantry_fraction = #should be a decimal
janissary_percentage = 0.1
land_forcelimit = 20
land_maintenance = 1.0
manpower = 12 #available manpower, can also compare countries with tag, ROOT, FROM, PREV, etc.
manpower_percentage = 0.5
max_manpower = 20
max_manpower_greater_than = #never found in code
num_of_artillery = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of regiments
num_of_banners = 10
num_of_cavalry = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of regiments
num_of_cossacks = 5
num_of_conquistadors = 1
num_of_generals = 1
num_of_generals_with_traits = 1
num_of_infantry = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of regiments
num_of_janissaries = 10
num_of_mercenaries = 1
num_of_rajput = 20
num_of_regiments_at_full_drill = 100
num_of_streltsy = 25
unit_type = #unit group, e.g. western or eastern

#############################
# CB enabled
#############################
cb_on_government_enemies = yes
cb_on_overseas = yes
cb_on_primitives = yes
cb_on_religious_enemies = yes

#############################
# Colonization
#############################
has_colonial_parent = yes
is_colonial = yes #This may have been removed with 1.4
is_colonial_nation = yes
is_former_colonial_nation = yes
is_random_new_world = no
num_of_colonies = 3
num_of_colonists = 1
num_of_conquistadors = 1
num_of_explorers = 1
tariff_value = 0.25 #Percentage
overseas_provinces_percentage = 0.25

#############################
# Culture, Revolts, and Stability
#############################
accepted_culture = #culture name, ROOT, FROM, PREV, variable:variable_name, variable:SCOPE:variable_name
average_autonomy = 10
average_autonomy_above_min = 2
average_effective_unrest = 2
average_home_autonomy = 10
average_unrest = 1
culture_group =   #culture group name, ROOT, FROM, PREV, variable:variable_name, variable:SCOPE:variable_name
dominant_culture = #capital, culture name
has_spawned_rebels = #rebel type here to check for that type of rebel, works for country scope not sure for province scope
has_unified_culture_group = yes
num_accepted_cultures = 2
num_of_rebel_armies = 1
num_of_rebel_controlled_provinces = 1
num_of_revolts = 1
overextension_percentage = 0.05
primary_culture =  #culture name, ROOT, FROM, PREV, variable:variable_name, variable:SCOPE:variable_name
revolt_percentage = 0.1
stability = 1
unrest = 5 #Can now also be used in the country scope

#############################
# Diplomatic
#############################
alliance_with =
border_distance = { who =  distance = 100 } #check distance using debug_mode
can_justify_trade_conflict =
can_release = #never found in code, not sure that this is working properly, don't use
capital_distance = { who =  distance = 100 } #Calculates the distance between two capital provinces' primary cities and not the provinces' borders. Check distance using debug_mode
claim = #ROOT, tag, etc., returns true if the country has any province claims in the scope country
core_claim = #ROOT, tag, etc., returns true if the country has any core provinces in the scope country.  Tooltip states claim instead of core
defensive_war_with =
diplomatic_reputation = 5
dynasty = #ROOT, FROM, tag, PREV, etc
federation_size = 5
guaranteed_by =
has_casus_belli = { type = _ target = _ }
has_casus_belli_against =
has_discovered = #tag, etc.
has_given_consort_to =
has_guaranteed =
has_spawned_supported_rebels = #FROM, ROOT, PREV, tag, etc
has_spy_network_from = { who = _ value = 25 }
has_spy_network_in = { who = _ value = 25 }
heir_nationality = #ROOT, FROM, PREV, probably tag as well
historical_friend_with =
historical_rival_with =
in_league = #name of religion
institution_difference = { who = ROOT value = 2 } #Compares number institution with target country
is_client_nation_of =
is_colonial_nation_of =
is_enemy =
is_federation_leader = yes
is_in_coalition = no
is_in_trade_league_with =
is_league_enemy = #ROOT, FROM, PREV, etc.
is_league_friend =
is_neighbor_of =
is_origin_of_consort =
is_possible_march =
is_possible_vassal = #never found in code, tested and works
is_rival =
is_subject_of =
is_threat =
junior_union_with =
knows_country =
march_of =
marriage_with =
neighbors_tech_discount =
num_of_allies = 3
num_of_coalition_members = 6
num_of_diplomatic_relations = 4
num_of_diplomats = 1
num_of_free_diplomatic_relations = 1
num_of_royal_marriages = 3
num_of_trusted_allies = 5
num_of_war_reparations = 5
offensive_war_with =
overlord_of =
provinces_on_capital_continent_of =
subsidised_percent_amount = 0.5
senior_union_with =
succession_claim =
tech_difference =
trade_embargoing =
trade_embargo_by =
trade_league_embargoed_by =
truce_with =
vassal_of =
war_with =
war_score_against = {
    who =
    value =
}

has_opinion = {
    who =
    value =
}
has_opinion = { who = _ value = _ }                   #On one line, how the scope feels about the who
reverse_has_opinion = { who = _ value = 80 }          #On one line, how the who feels about the scope
#my interpretation
PAP = { has_opinion = { who = ROOT value = 100 } }              #This requires that the Pope has an opinion of the ROOT of at least 100
PAP = { reverse_has_opinion = { who = ROOT value = 100 } }        #This requires that the ROOT has an opinion of the Pope of at least 100

has_opinion_modifier = {
    modifier =
    who =
}

#on one line
has_opinion_modifier = { who = _ modifier = _ }

has_opinion_modifier = {
    modifier = aggressive_expansion
    who = FROM
    value = -49
}
#can also use reverse
reverse_has_opinion_modifier = { who = _ modifier = _ }

#Do not need to use all of these perameters in the trigger, these are just all the possible options
is_in_war = {
    attacker_leader =
    defender_leader =
    casus_belli =
    war_score =
    duration =
    war_goal_province =
    start_date =

    # You can add multiple to check for multiple defenders/participants
    attackers =
    defenders =
    participants =
}
#As of 1.23, can use scopes (e.g. ROOT, FROM, PREV, THIS, etc.) for defenders, attackers, participants, and war_goal_province

years_in_union_under = {
    who =
    years = 50
}

years_in_vassalage_under = {
    who =
    years = 10
}

#These three triggers check the scopes relative strength to the who
#Therefore 0.5 would return true if their strength is at least half of the who's strength, while 2.0 would return true if their strength is at least double the who's strength
#for who you can use tag, FROM, ROOT, PREV, etc.
army_strength = {
    who =
    value = 0.5
}
military_strength = {
    who =
    value = 2.0
}
naval_strength = {
    who =
    value = 1.0
}

#############################
# Discovery, States, Territories, Areas, and Provinces (Country Scope)
#############################
capital = #can use province id
controls = #can use province id
core_percentage = 0.5 #only considers number of provinces and not development
has_discovered = #Province id, region, continent, ROOT (if in province scope)
is_claim = #province id, ROOT, FROM, PREV, etc.
is_core = #can use province id
is_state_core = #can use province id
is_territorial_core = #can use province id
num_of_continents = 2 #How many continents does the scope have provinces on
num_of_provinces_in_states = 10
num_of_provinces_in_territories = 10
num_of_states = 5
num_of_territories = 5
owns =
owns_all_islands = yes
owns_core_province =
owns_or_non_sovereign_subject_of =  #can use province id, same as owns_or_subject_of but excludes tributaries
owns_or_subject_of #can use province id
owns_or_vassal_of = #this maps to owns_or_subject_of, so just use that instead
same_continent = #ROOT, FROM, PREV, tag, checks if two countries capital is on the same continent

has_discovered_region = {
    region =
    years =
}
#region = can use specific region name or a scope (FROM, ROOT, PREV)

#This trigger is not localized
has_discovered_capital_region_of = {
    who =
    years =
}

#This trigger is not localized
has_any_country_in_region_discovered_capital_region_of = {
    region =
    who =
    years =
}

#another way to check discovery
north_america = { has_discovered = ROOT }

#Do you own any province in this region
name_of_region_or_continent = { owned_by = tag }

#Checks if all provinces of the region return true for the trigger
#So this triggers true if you own all the provinces of this region
name_of_region_or_continent = { type = all owned_by = tag }

#This triggers true if Ottomans don't own any provinces in Western Balkans
western_balkans = { type = all NOT = { owned_by = TUR }}

#############################
# Economy, Power Currency, Ages, and Tech
#############################
adm_power = 50
adm_tech = 10 #Should also work with scopes as a left side argument
current_age =
dip_power = 50
dip_tech = 10 #Should also work with scopes as a left side argument
gold_income = 10
gold_income_percentage = 0.35
has_age_ability =
has_institution = #Institution name
inflation = 5
innovativeness = 20 #ranges from 0 to 100
is_bankrupt = yes
is_in_deficit = yes
is_institution_enabled = #Institution name
mil_power = 50
mil_tech = 10 #Should also work with scopes as a left side argument
monthly_income = 60
national_focus = #mil/dip/adm
num_of_loans = 5
num_of_owned_and_controlled_institutions = 2
production_efficiency = 0.5
production_income_percentage = 0.33
production_leader = { trade_goods = name_of_trade_good }
splendor = 50
tax_income_percentage = 0.33
technology_group =
total_base_tax = 25
total_development = 200
treasury = 200
years_of_income = 0.25

#Not sure what the value part does, but it isn't needed
production_leader = {
    trade_goods =
    value = yes #yes or no
}

#############################
# Estates, Factions, and Disasters
#############################
has_dlc = "The Cossacks"

estate_influence = { estate = name influence = 80 }
estate_loyalty = { estate = name loyalty = 50 }
estate_territory = { estate = name territory = 15 }
faction_in_power =
has_any_disaster = no
has_disaster = #disaster name
has_disaster_progress = { disaster = _ value = _ }
has_estate = #estate name
has_estate_influence_modifier = { estate = name modifier = modifier_name }
has_estate_loyalty_modifier = { estate = name modifier = modifier_name }
has_factions = yes
incident_variable_value = { incident = _ value = 3 }
is_incident_active = #incident name, any, yes, no, none
is_incident_happened =
is_incident_possible =
is_incident_potential =
num_of_powerful_estates = 3

compare_regiments_to_province_of_estate = {
    regiment = regiment_name
    estate = estate_name
    compare = less
}

faction_influence = {
    faction =
    influence =
}

#############################
# Governments and Advisors
#############################
absolutism = 50
advisor = #type of advisor - Can also use advisor type as a trigger to check skill level, i.e. statesman = 3
advisor_exists = 236  #This number is the advisor_id, found in advisor history
corruption = 50
current_debate = #Debate name
current_size_of_parliament = 3
government = dictatorship
government = monarchy
government = republic
government = theocracy
government = tribal
government_rank = 2
government_reform_progress = 10
has_active_debate = yes
has_active_policy =
has_advisor = yes
has_government_attribute = #heir, queen, states_general_mechanic, militarised_society, enables_nepotism, enables_aristocratic_idea_group, enables_plutocratic_idea_group
has_government_attribute_short_desc = #always has locked_government_type as right side argument in vanilla, not sure if can use others. This is same as has_government_attribute but generates a different tooltip
has_government_mechanic = #mechanic
has_government_power = { type = _ value = _ } #type = #russian_mechanic, feudal_theocracy_mechanic, tribal_federation_mechanic, mamluk_mechanic, iqta_mechanic
has_parliament = yes
has_reform = #reform name
has_reform_level = 5 #Checks if country has reached this level of reforms
has_states_general_mechanic = yes
have_had_reform = #reform name
horde_unity = 70
imperial_mandate = 75
is_advisor_employed = 562  #number is the advisor_id
is_emperor_of_china = yes
is_league_leader = yes
is_monarchists_in_power = yes #states general mechanic
is_nomad = no
is_orangists_in_power = yes #states general mechanic
is_reform_available = #reform name
is_statists_in_power = yes #states general mechanic
is_tribal = yes
legitimacy = 95  #Highest is 100
legitimacy_equivalent = 80 #checking the relevant value of Legitimacy, Republican Tradition, Devotion etc.
legitimacy_or_horde_unity = 95
militarised_society = 50
months_of_ruling = 12
num_of_different_cultures_in_court = 4
num_of_different_religions_in_court = 4
percentage_backing_issue = 0.5
prestige = 25 #Can also compare two countries with tag, ROOT, FROM, PREV, etc.
primitives = yes
republican_tradition = 80
statists_vs_orangists = 0.9
tribal_allegiance = 10
yearly_corruption_increase = 0.001

#Can use any combination of the following parameters
employed_advisor = {
    religion =
    culture =
    type =
    category =
}
#religion = #religion name, true_faith, heretic, heathen, ROOT, FROM, PREV, TAG, province id, variable:variable_name, variable:SCOPE:variable_name
#culture = #culture name, ROOT, FROM, PREV, TAG, province id, variable:variable_name, variable:SCOPE:variable_name
#type = #type of adviser
#category = #ADM, DIP, MIL

#Can also check gender
employed_advisor = {
    type =
    is_male = yes
}
employed_advisor = {
    type =
    is_female = yes
}

#############################
# HRE
#############################
allows_female_emperor = no
has_hre_emperor_modifier =
has_hre_member_modifier =
hre_heretic_religion = #ROOT, FROM, tag, PREV, etc
hre_leagues_enabled = yes
hre_reform_level = 6
hre_religion = #name of religion
hre_religion_locked = no
hre_religion_treaty = no
hre_size = 25
imperial_influence = 10
is_elector = yes
is_emperor = yes
is_imperial_ban_allowed = yes
is_part_of_hre = yes
num_of_electors = #never found in code, should probably be a number
num_of_foreign_hre_provinces = 5
preferred_emperor = #ROOT, FROM, tag, PREV, etc
will_back_next_reform = yes

#############################
# Ideas
#############################
full_idea_group =
has_idea =
has_idea_group =
#Can check for number of ideas in each catagory, i.e. administrative_ideas = 1 (check list.txt for all idea groups)

#############################
# Military (both navy and army)
#############################
had_recent_war = 10 #number of years since last war
has_leader = "_"  #name of leader
has_truce = no
has_unit_type = #specific unit name
has_wartaxes = yes
is_at_war = yes
is_in_league_war = no
revanchism =
war_exhaustion = 5
war_score = 25 #war_score = 50 (or any number) is true if at least one war is going well. NOT = { war_score = -50 } (any number) means that all wars are going terrible.
war_with_nomads = #I believe this yes or no but not sure


has_leaders = {
    value = 1
    type =
    include_monarch = no
    include_heir = no
}
#type = general, admiral
 
#found in list of triggers but not in code, unsure how it should be formated
has_leader_with

#Killzerslaul has tested the trigger using the following format and says that it works. Thanks for testing.
#Checks that the country has a leader with at least these stats
has_leader_with = {
    fire = 6
    shock = 6
    manuever = 6
    siege = 1
}
#Golladan also discoverd that we can specify the type of leader using the following
has_leader_with = {
   admiral = yes
   manuever = 1
}
has_leader_with = {
   general = yes
   manuever = 1
}
#Can use general or admiral, but not explorer or conquistador.  Explorers are considered admirals, and conquistadors are considered generals

total_losses_in_won_wars = {
    winner =
    looser =
    casualties = 100000
}
#Tags work for winner and looser, not sure if scopes do though

#############################
# Navy
#############################
blockade = 75 #maybe checking percentage of country blockaded
galley_fraction = #should be a decimal
has_privateers = yes
heavy_ship_fraction = #should be a decimal
light_ship_fraction = #should be a decimal
transport_fraction = #should be a decimal
naval_forcelimit = 40
naval_maintenance = 1.0
navy_size = #Can use a number here to check navy size. Can use tag, ROOT, FROM, PREV,etc to compare num of ships
navy_size_percentage = 0.5
navy_tradition = 40
num_of_admirals = 1
num_of_admirals_with_traits = 1
num_of_captured_ships_with_boarding_doctrine = 20
num_of_explorers = 1
num_of_galley = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of ships
num_of_heavy_ship = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of ships
num_of_light_ship = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of ships
num_of_transport = 10 #Can also use tag, ROOT, FROM, PREV,etc to compare num of ships
num_of_ports = 1
num_of_ports_blockading = 10
num_of_total_ports = 10
num_ships_privateering = 50
sailors = 4000
sailors_percentage = 0.9

#############################
# Religion
#############################
at_war_with_religious_enemy = yes
authority = 50
church_power = 50
current_icon = #Icon name
devotion = 75
dominant_religion = #capital, specific religion, secondary
doom = 5
fervor = 75
has_active_fervor = no
has_adopted_cult = #cult name
has_border_with_religious_enemy = yes
has_church_aspect = #Aspect's name
has_friendly_reformation_center = yes
has_hostile_reformation_center = yes
has_matching_religion = #ROOT, FROM, TAG, PREV, etc.
has_personal_deity = #Deity's name
has_unlocked_cult = #cult name
invested_papal_influence = 10
is_any_heresy_enabled = yes #never found in code
is_crusade_target = yes
is_defender_of_faith = yes
is_excommunicated = no
is_force_converted = no
is_papal_controller = yes
is_previous_papal_controller = yes
is_religion_enabled = protestant
is_religion_enabled = reformed
is_religion_reformed = yes
isolationism = 2
karma = 50 #Goes from -100 to 100
num_of_active_blessings = 2
num_of_aspects = 2
num_of_cardinals = 1 #guessing this is number of cardinals under your influence
num_of_harmonized = 7
num_of_missionaries = 2
num_of_religion = { religion = _ value = 3 }  #with _ being name of religion, also seen value be a decimal and in this case it is probably a percentage of total provinces
num_of_religion = { heretic = yes value = 3 } #Checks for scope's religion and heretic religions, so basically counts all provinces of the scope's religous group
num_of_unlocked_cults = 2
papacy_active = yes  #Country and Province Scope
papal_influence = 20
patriarch_authority = 0.5
piety = -0.1
reform_desire = 0.1
religion = #name of religion, ROOT, FROM, PREV, secondary, variable:variable_name, variable:SCOPE:variable_name
religion_group =  #name of religion group, ROOT, FROM, PREV, secondary, variable:variable_name, variable:SCOPE:variable_name
religion_years = { protestant = 5 }
religion_years = { reformed = 5 }
religious_school = { group = _ school = _ } #checks if country has this school
religious_unity = 1.0 #Percentage of people in your country following the state religion, based on province taxes
secondary_religion = #name of religion
school_opinion = { who =  opinion =  }
total_number_of_cardinals = 1
uses_authority = yes
uses_blessings = yes
uses_church_aspects = yes
uses_cults = yes
uses_devotion = yes
uses_doom = yes
uses_fervor = yes
uses_isolationism = yes
uses_karma = yes
uses_papacy = yes
uses_patriarch_authority = yes
uses_personal_deities = yes
uses_piety = yes
uses_religious_icons = yes
uses_syncretic_faiths = yes

#this may need to be confirmed
#Can also use religion = a_number to check the tolerance of a particular religion
#example
NOT = { protestant = -2 }

#############################
# Rulers, Heirs, and Consorts
#############################
ADM = 3
DIP = 3
MIL = 3
can_heir_be_child_of_consort = yes #Checks if heir is a child of your consort
consort_age = 30
consort_adm = 3
consort_dip = 3
consort_mil = 3
consort_culture = #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
consort_has_personality = #personality name
consort_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
dynasty = "dynasty name"
exiled_same_dynasty_as_current = #unique text string set with either exile_ruler_as or define_exiled_ruler effects, checks if exiled ruler has same dynasty as current ruler
had_consort_flag = { flag = _ days = 365 }
had_heir_flag = { flag = _ days = 365 }
had_ruler_flag = { flag = _ days = 365 }
has_consort = yes
has_consort_flag = yes
has_consort_regency = yes
has_female_consort = yes
has_female_heir = no
has_foreign_consort = yes
has_foreign_heir = yes
has_heir = yes #can also use a specific name
has_heir_flag =
has_new_dynasty = yes
has_regency = no #Includes consort regencies
has_ruler = "specific ruler name"
has_ruler_flag =
has_ruler_modifier =
heir_adm = 3
heir_dip = 3
heir_mil = 3
heir_age = 15
heir_claim = 90
heir_culture = #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
heir_has_consort_dynasty = yes
heir_has_personality = #personality name
heir_has_ruler_dynasty = yes
heir_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
is_heir_leader = yes
is_female = no
is_monarch_leader = yes
num_of_consorts = 6 #Checks how many consorts the current ruler has had
ruler_age = 40
ruler_consort_marriage_length = 3 #in years
ruler_culture = #culture name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name
ruler_has_personality = #personality name
ruler_is_foreigner = yes
ruler_religion = #religion name, ROOT, FROM, PREV, TAG, province id, rebel, variable:variable_name, variable:SCOPE:variable_name

#############################
# Subjects
#############################
can_be_overlord = #type of subject e.g. tributary_state, checks if scope fulfills the requirements to have those types of subjects
can_create_vassals = #never found in code
colony = 3
development_of_overlord_fraction = 0.25
has_divert_trade = yes #Subject interaction, used in subject's scope
has_embargo_rivals = yes #Subject interaction, used in subject's scope
has_promote_investments = #Trade Company Tag, Subject interaction but since only for trade companies it won't be in subject's scope
has_scutage = yes #Subject interaction, used in subject's scope
has_send_officers = yes #Subject interaction, used in subject's scope
has_subsidize_armies = yes #Subject interaction, used in subject's scope
has_support_loyalists = yes #Subject interaction, used in subject's scope
is_client_nation = yes
is_lesser_in_union = no
is_march = yes
is_overseas_subject = yes
is_protectorate = yes
is_subject = no
is_subject_of_type = #see subject_types file for arguments
is_vassal = no
liberty_desire = 80
march = 2 #how many march subjects scope has
personal_union = 2 #how many pu juniors scope has
protectorate = 2 #how many protectorate subjects scope has
tributary = 2 #how many tributary subjects scope has
vassal = 2 #how many vassal subjects scope has

#############################
# Trade
#############################
cotton = 1 OR grain = 1 (etc)
country_has_center_of_trade_of_level = 2
is_in_trade_league = yes
is_trade_league_leader = yes
mercantilism = 25
num_of_centers_of_trade = 3
num_of_merchants = 4
num_of_strong_trade_companies = 4
num_of_trading_bonuses = 7
num_of_trade_embargos = 1
trade_efficiency = 0.5
trade_income_percentage = 0.35

trading_bonus = {
    trade_goods =
    value = yes #yes or no
}


trading_part = {
    trade_goods =
    value = 0.2
}

trading_policy_in_node = {
    node =
    policy =
}
#node = ROOT, PREV, FROM
#policy = trade policy name, any

#############################
# Variables (used in both country and province scope)
#############################
As of 1.27, can now just write = { variable_name = variable_value } #ex. check_variable = { voting_streak = 11 }
check_variable = { which = _ value = 5 }
is_variable_equal = { which = _ value = 5 }
#Variable effects and triggers can now take a second variable as an argument
#Variable effects and triggers can now take a scope as an argument
#Examples from Captain Gars
check_variable = { which = var1 which = var2 }
check_variable = { which = var1 which = FROM }

#Use to create a new variable for a trigger inside the trigger section
#Sets all export_to_variable to their original value before generating the tooltip.
variable_arithmetic_trigger = {
    export_to_variable = {
        variable_name =
        value =
    }
    export_to_variable = {
        variable_name =
        value =
        who =
    }
    #variable triggers
}
#See export_to_variable in the effects section for the possible left side argument for value =

#Example
variable_arithmetic_trigger = {
    export_to_variable = {
        variable_name = cultural_heir_culture
        value = heir_culture
    }
    export_to_variable = {
        variable_name = teacher_culture
        value = adm_advisor_culture
    }
    export_to_variable = {
        variable_name = parent_culture
        value = ruler_culture
    }
    NOT = {
        variable_arithmetic_trigger = {
            is_variable_equal = {
                which = cultural_heir_culture
                which = teacher_culture
            }
        }
    }
    is_variable_equal = {
        which = cultural_heir_culture
        which = parent_culture
    }
}

#############################
# Province
#############################
##
# Other Triggers
##
had_province_flag = { flag = _ days = 365 }
has_active_triggered_province_modifier =
has_climate = #Climate name
has_monsoon = #mild_monsoon, normal_monsoon, severe_monsoon
has_port = yes
has_province_flag =
has_province_modifier = #Can check for triggered province modifiers too
has_terrain =
has_winter =
island = yes
is_capital = yes
is_capital_of = #Scope
is_city = yes
is_in_capital_area = yes #Need to test this to see what it checks
is_part_of_hre = yes
is_sea = yes #checks if is a sea province (ocean, sea, lake)
is_wasteland = no
province_distance = { who =  distance = 100 } #who = province id, ROOT, FROM, PREV
province_is_on_an_island = yes

has_local_modifier_value = {
    which =
    value =
}

##
# Buildings, institutions, and economy
##
base_manpower = 8
base_production = 8
base_tax = 8
can_build =
construction_progress = 0.5
current_institution = 50 #checks how much the currently growing institution in the province has progressed (0-100)
current_institution_growth = 0.5
development = 10
devastation = 5
has_building =
has_construction = #core, culture, building, merchant, diplomat, missionary, army, navy, canal, great_project, colonist, siberian, or any
has_great_project = #specific name
has_unembraced_institution = #Need to test this, not sure if it's a province or country trigger
institution_name = 50 #0-100, use the specific name of an institution to check how close the province is to gaining it
is_institution_origin = #institution name
is_prosperous = yes
num_free_building_slots = 1
num_of_times_improved = 5
prosperity = 75

##
# Colonies
##
colonial_claim_by_anyone_of_religion = #country or specific religion, checks if anyone from that religion (or the country's religion) has gotten a colonial grant for the scope's colonial region from any potential pope-like entities
colonial_region = #name_of_colonial_region
colonysize = 500
has_colonist = yes
has_empty_adjacent_province = yes #can only use yes, using no doesn't work.  Instead use NOT = { has_empty_adjacent_province = yes }
is_colony = yes
is_empty = yes
is_overseas = no
is_religion_grant_colonial_claim = yes #yes, no, or country, checks if a province has been granted by any/all religious leader(s) to any country, to no country, or by their own religious leader to a specific country
native_ferocity = 3
native_hostileness = 5
native_size = 1
owner_is_colonial_nation = yes
range = #ROOT, FROM, PREV, tag, etc.  This checks if the province or region is in colonization range.

##
# Controls, Cores, and Claims
##
controlled_by = #owner, REB, tag, ROOT, PREV, FROM, rebel_type
is_claim = #tag, ROOT, FROM, PREV, controller, owner
is_core = #tag, ROOT, FROM, PREV, controller, owner
is_permanent_claim = #tag, ROOT, FROM, PREV, controller, owner
is_state_core = #tag, ROOT, FROM, PREV, controller, owner
is_territorial_core =  #tag, ROOT, FROM, PREV, controller, owner
months_since_defection = 60  #not entirely sure what this checks, found in flavorGEN,flavorMAM
months_since_last_owner_change = 60 #Doesn't work
owned_by =
previous_owner = #tag, ROOT, FROM, PREV, etc.

##
# Estates, Parliament, Edicts
##
current_bribe = #bribe name
has_estate = #yes or estate name, not sure if has_estate = no works since Paradox always uses NOT = { uses has_estate = yes }
has_seat_in_parliament = yes
has_state_edict = #name of edict
is_backing_current_issue = no

##
# Military
##
fort_level = 1
garrison = 100 #This is a percentage
has_heir_leader_from = #ROOT, PREV, FROM, TAG, owner, controller
has_influencing_fort = yes
has_ruler_leader_from = #ROOT, PREV, FROM, TAG, owner, controller
has_siege = yes
has_supply_depot = #ROOT, FROM, PREV
is_blockaded = no
is_looted = yes
sieged_by = #owner, REB, tag, ROOT, PREV, FROM, rebel_type
units_in_province = 1 #1.13 added the ability to use scopes here, not sure if they fixed the previous issue where only the number 1 worked
unit_in_battle = yes #unit_in_battle = no doesn't work, must use NOT = { unit_in_battle = yes }
unit_has_leader = yes #unit_has_leader = no doesn't work, must use NOT = { unit_has_leader = yes }
unit_in_siege = yes #unit_in_siege = no doesn't work, must use NOT = { unit_in_siege = yes }

num_of_units_in_province = {
    who =
    type =
    amount =
}
#who = enemy, TAG, ROOT, PREV, or FROM, controller and owner may work but need to be tested
#type = infantry, cavalry, artillery, ship type, or specific unit
#type and who is not needed, if not included will default to any/all

#Check for unit typs in province
artillery_in_province = 1 #can also use tags and scopes
cavalry_in_province = 1 #can also use tag and scopes
galleys_in_province = 1 #can also use tags and scopes
heavy_ships_in_province = 1 #can also use tags and scopes
infantry_in_province = 1 #can also use tags and scopes
light_ships_in_province = 1 #can also use tags and scopes
transports_in_province = 1 #can also use tags and scopes

##
# Religion and Culture
##
culture = #culture name, ROOT, FROM, PREV, controller, owner, variable:variable_name, variable:SCOPE:variable_name
culture_group = #culture group name, ROOT, FROM, PREV, controller, owner, variable:variable_name, variable:SCOPE:variable_name
has_cardinal = yes
has_missionary = yes
has_owner_culture = yes
has_owner_accepted_culture = yes
has_owner_religion = yes
has_pasha = yes
has_state_patriach = yes
is_reformation_center = yes
is_religion_enabled = protestant
is_religion_enabled = reformed
religion = #ROOT, FROM, PREV, controller, owner, secondary
religion_group = #ROOT, FROM, PREV, controller, owner
tolerance_to_this = 2

##
# Revolts, Rebels, and Autonomy
##
can_spawn_rebels = #rebel type here
has_harsh_treatment = yes
has_rebel_faction = #REB, not sure if you can put rebel type here
likely_rebels = #rebel type here
local_autonomy = 50
nationalism = 10
pure_unrest = 2
unrest = 5

##
# States, Territories, Areas, and Regions
##
area = #area name
continent =
is_state = yes
is_territory = yes
province_group = #province group name
province_id = #id number, but can also use ROOT and such
province_size = #Unsure what this checks
region = #region name, capital, ROOT, PREV, FROM, if using a scope (such as ROOT) the tooltip is messed up and should be fixed
same_continent = #ROOT, FROM, PREV, checks if two provinces are on the same continent. A country in left argument defaults to its capital
superregion = #super region name

#In a Region scopes
country_or_non_sovereign_subject_holds #ROOT, FROM, TAG, PREV, etc., same as country_or_subject_holds but excludes tributaries
country_or_subject_holds = #ROOT, FROM, TAG, PREV, etc.  Returns true if the country or its subjects holds at least one province in the region
country_or_vassal_holds = #maps to country_or_subject_holds so use that instead

#Example
the_carribean = { country_or_vassal_holds = ROOT }

#Can also include a type = all clause, which changes the requirement from 'at least one province in the region' to 'all provinces in the region'
the_carribean = {
    type = all
    country_or_vassal_holds = ROOT
}

##
# Trade
##
is_owned_by_trade_company = yes
province_has_center_of_trade_of_level = 2
province_trade_power = 10
trade_company_size = 10
trade_goods = #e.g. grain
trade_range = #ROOT, tag, PREV, FROM, etc.

has_trade_company_investment_in_area  = {
    investment = investment_name
    investor = ROOT
}

#Checks the number of investments of a certain type that are done by all Trade Companies in a trade node
num_investments_in_trade_company_region = {
    investment = investment_name
    value = 3
}

#Must be within a trade scope
has_merchant = #ROOT, TAG, PREV, FROM, etc.
has_most_province_trade_power = #In an active trade node or the province id of trade node.  tag, ROOT, FROM, etc
has_trader =  #Use in an active trade node or use province id of a trade node. Use ROOT, FROM, tag, PREV, etc.
highest_value_trade_node = yes
is_sea = yes #used in the active trade node scope and checks if the trade node is in a water province (can actually be used outside of a trade scope)
is_strongest_trade_power = #In an active trade node or the province id of trade node. Use tag, ROOT, FROM, etc
is_node_in_trade_company_region = yes

has_privateer_share_in_trade_node = {
    who =
    share = 10
}

has_trade_modifier = {
    who =
    name =
}

#for country = can use FROM, ROOT, etc.
#Country isn't needed could just have privateer_power = { share = 10 }
privateer_power = {
    country = FROM
    share = 1
}

trade_share = {
    country = ROOT
    share = 10
}

#############################
# Helpful Scripted Triggers
#############################
was_never_end_game_tag_trigger = yes

#############################
# Code that doesn't work (been removed)
#############################
is_westernising = no
num_of_colonial_subjects = 3 #Removed as of patch 1.20
num_of_free_ideas = #never found in code, testing shows that this doesn't work
num_of_marches = 1 #Removed as of patch 1.20
num_of_protectorates = 2 #Removed as of patch 1.20
num_of_total_ideas = #never found in code, testing shows that this doesn't work
num_of_unions = 2 #Removed as of patch 1.20
num_of_vassals = 1 #Removed as of patch 1.20
pure_revolt_risk = 3 #Removed as of patch 1.8
revolt_risk = 1 #Removed as of patch 1.8
```

Localization Strings​

```
############################
# Localization Strings
############################
Can make custom localization strings, see the customizable_localization folder

#Can use Root, tag, From, Prev, This
[province_id.GetName] #Use province id for the province's name
[Root.Capital.GetName]
[Root.Capital.GetCapitalName]
[Root.Capital.Religion.GetName]
[Root.Culture.GetName] #Not found in code but confirmed to work by a fellow modder
[Root.Culture.GetGroupName]
[Root.GetAdjectiveCap]
[Root.GetAreaName]
[Root.GetCult]
[GetDate]
[GetDateText]
[Root.exiled_ruler_unique_string.GetName] #Calls up the exiled ruler's name
[Root.GetName]
[Root.GovernmentName]
[Root.Heir.GetName]
[Root.Heir.Dynasty.GetName]
[Root.Heir.GetHerHim]
[Root.Heir.GetHerHis]
[Root.Heir.GetHerselfHimself]
[Root.Heir.GetSheHe]
#[Root.Heir.GetWomanMan] Doesn't work
[Root.Monarch.GetName] #full name
[Root.Monarch.Dynasty.GetName]
[Root.Monarch.GetTitle] #Capitalized
[Root.Monarch.GetHerHim]
[Root.Monarch.GetHerHis]
[Root.Monarch.GetHerHisCap]
[Root.Monarch.GetHerselfHimself]
[Root.Monarch.GetSheHe]
[Root.Monarch.GetWomanMan]
[Root.Monarch.GetAdm]
[Root.Monarch.GetDip]
[Root.Monarch.GetMil]
[Root.Owner.Capital.GetCapitalName]
[Root.Owner.Monarch.GetName]
[Root.Owner.Religion.GetName]
[Root.Religion.GetName]
[Root.saved_name.GetName]
[Root.variable_name.GetCultureName]
[Root.variable_name.GetCultureGroupName]
[Root.variable_name.GetName] #can use scopes, tags, and event targets
[Root.variable_name.GetReligionName]
[Root.variable_name.GetReligionGroupName]
[Root.variable_name.GetValue] #can use scopes, tags, and event targets

#Examples of other uses
[From.Monarch.GetName]

#Can call farther back
[From.From.Capital.GetCapitalName]
[From.From.From.Capital.GetCapitalName]

#Added in 1.4
[GetMonth]
[GetWomanMan]
[GetYear]

\n #new line

###
# Icons
###
£adm£ #ADM power symbol
£dip£ #DIP power symbol
£mil£ #MIL power symbol
¤ #ducats icon
¤1 #development icon
¤2 #province icon
£artillery_icon_small£ # artillery icon
£cavalry_icon_small£ # cavalry icon
£infantry_icon_small£ # infantry icon
£icon_manpower£ #Manpower symbol
£icon_missionary£ # missionary icon
£icon_sailors£ # sailors icon
£yes£ # icon for conditions that are met (green ✓)
£no£ # icon for conditions that are not met (red X)
@TAG #Will show the flag of the country.  Can only use tags, not other scopes (e.g. ROOT)

£DLC_ #show DLC icons
£DLC_aow #Art of War
£DLC_coc #Cradle of Civilization
£DLC_cop #Conquest of Paradise
£DLC_cos #The Cossacks
£DLC_cs #Common Sense
£DLC_ed #El Dorado
£DLC_mn #Mare Nostrum
£DLC_moh #Mandate of Heaven
£DLC_rom #Rights of Man
£DLC_rp #Res Publica
£DLC_tr #Third Rome
£DLC_won #Wealth of Nations
Not sure Rule Britannia's or Dharma's

###
# Older Method
###
$CAPITAL$ #name of the capital region
$CAPITAL_CITY$ #name of the capital city
$CONTROLLERNAME$ #name of the country controlling the province
$COUNTRY$
$COUNTRY_ADJ$
$COUNTRYNAME$
$COUNTRY_RELIGION$
$CULTURE$
$DYNASTY$
$EMPERORNAME$
$ESTATE_NAMEOFESTATE$ #Example- $ESTATE_NOBLES$
$FROM$
$FROMCOUNTRY$
$GOOD$ #Trade good
$GOV$
$GOVT$
$HEIR$
$HEIR_DYNASTY$
$HEIR_ADJ$ #his/her
$HEIR_CAP_ADJ$ #His/Her
$HEIR_O_PRONOUN$ #him/her
$HEIR_S_PRONOUN$ #he/she
$HEIR_CAP_S_PRONOUN$ #He/She
$HEIRNAME$ #not sure of difference between this and regular $HEIR$
$LIKELYREBELS$
$LORD$ #Overlord
$MONARCH$
$MONARCHTITLE$
$OWNERNAME$
$PROVINCECAPITAL$
$PROVINCECULTURE$
$PROVINCENAME$
$RANDOM_OLD_MONARCH$
$RANDOM_OLD_WAR$
$RANK$ #government rank
$RANK1$ #name of government rank 1
$RANK2$ #name of government rank 2
$RANK3$ #name of government rank 3
$RELIGION_GROUP$
$RULER_ADJ$ #his/her
$RULER_S_PRONOUN$ #he/she
$TAG$
$YEAR$

###
# Colors
###
§b #Black
§B #Blue
§G #Green
§R #Red
§W #White
§Y #Yellow
§M #Light Blue
§g #Grey
§T #Turquoise
§l #Lime Green
§O #Orange
§! #Return to the default color text

#Events use black text, decisions use white text

#Estates
$ESTATE_BURGHERS$
$ESTATE_CHURCH$
$ESTATE_COSSACKS$
$ESTATE_DHIMMI$
$ESTATE_NOBLES$
$ESTATE_NOMADIC_TRIBES$

###
# Advisors
###
#Advisors are just capitalized
#Examples
$ARTIST$
$THEOLOGIAN$
$TREASURER$
$STATESMAN$

#Pronouns
$INQUISITOR_ADJ$ #his/her
$INQUISITOR_CAP_ADJ$ #His/Her
$INQUISITORO_PRONOUN$ #him/her
$INQUISITOR_S_PRONOUN$ #he/she
$INQUISITOR_CAP_S_PRONOUN$ #He/She
```

Updated Paradox Script Syntax​

Rather than have to continue to update the script syntax myself, I'll just link you guys to lordmichael95's thread.
