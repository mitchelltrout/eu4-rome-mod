---
title: Government mechanic modding
source: https://eu4.paradoxwikis.com/Government_mechanic_modding
category: mechanics
description: "Documents scriptable government mechanics in common/government_mechanics, fully enabled as of version 1.35."
---

# Government mechanic modding

Government mechanics, as of game version 1.35, are fully scriptable in `common/government_mechanics`. Some features, such as range modifiers and defining ranges for scaled modifiers was only added in **1.35.4**. A government mechanic must have a unique name and can include as many powers and interactions as wanted. Additionally a gov mechanic can include the following:

- a sprite type and frame within that sprite type used for the alert for being able to use an interaction
- a trigger for the mechanic to be available

**Mechanics must be enabled in a** `government_abilities = { }` **section in a [government reform](government-modding.md).**

## General Format

### Definition

The general formatting looks like this:

```
<government_mechanic_name> = {
	alert_icon_gfx = <sprite_type_name>
	alert_icon_index = <integer>
	available = {
		# Triggers
	}

	powers = {
		# Powers
	}
	
	interactions = {
		# Interactions
	}
}
```

### Base Game Example Code

```
prussian_militarization_mechanic_1 = {
	alert_icon_gfx = GFX_alerticons_government_mechanics
	alert_icon_index = 10
	available = {
		has_dlc = "Domination"
		tag = PRU
		NOT = { has_country_flag = enable_second_mil_level_flag }
		NOT = { has_country_flag = enable_third_mil_level_flag }
	}

	powers = {
		prussian_militarized_society_1 = {
			max = 100
			scaled_modifier = {
				modifier = {
					discipline = 0.05
					manpower_recovery_speed = 0.1
					land_maintenance_modifier = -0.2
					monthly_prussian_militarized_society_1 = -0.1
				}
			}
		}
	}
	
	interactions = {
		boost_militarization = {
			gui = prussian_militarization_gov_mech_1_2
			cost_type = prussian_militarized_society_1
			center = no
			trigger = {
				mil_power = 50
				not = {
					has_government_power = {
						mechanic_type = prussian_militarization_mechanic_1
						power_type = prussian_militarized_society_1
						value = 100
					}
				}
			}
			effect = { 
				add_government_power = {
					mechanic_type = prussian_militarization_mechanic_1
					power_type = prussian_militarized_society_1
					value = 10
				}
				add_mil_power = -50
			}
			cooldown_years = 0
			ai_chance = {
				factor = 0
				modifier = {
					factor = 10
					not = {
						has_government_power = {
							mechanic_type = prussian_militarization_mechanic_1
							power_type = prussian_militarized_society_1
							value = 90
						}
					}
					mil_power = 500
				}
			}
		}
	}
}
```

### Localisation

Every government mechanic's name has to be localized. The string is as follows:

```
ability_<government_mechanic_name>: "Name"
```

.

This [localisation](../scripting/localisation.md) will be shown in the tooltip of the government reform that enables the mechanic, showing the text `Enables <name> Ability`.

## Alert icon

### Definition

The alert icon sprite and frame are specified like this in the mechanic:

```
alert_icon_gfx = <sprite_type_name>
alert_icon_index = <number>
```

### Interface Definition

The [sprite type](../assets/graphical-asset-modding.md) can be defined in a `.gfx` file in the `interface` folder in the following way:

```
spriteTypes = {
	spriteType = {
			name = "GFX_alerticons_government_mechanics"
			texturefile = "gfx//interface//alerticons_government_mechanics.dds"
			noOfFrames = 17
			loadType = "INGAME"
			alwaystransparent = yes
	}
}
```

## Available trigger

The trigger must be met for the mechanic to be available. **Note that the mechanic still has to be enabled by a government reform! The triggers will only be checked when picking a government reform.** Also note that even if the trigger of the mechanic is not met, the tooltip of the reform will still say that it enables the mechanic.

```
available = {
        # Triggers Here
}
```

## Powers

### Definition

The powers section can have as many powers as you want. Powers follow this formatting:

```
powers = {
        <government_power_name> = {
                gui = <string> # refers to a windowType in a .gui file in the interface folder [optional]
                min = <integer> # defines the minimum value of the power (left side of the progressbar) [optional, 0 by default]
                max = <integer> # defines the maximum value of the power (right side of the progressbar)
                default = <integer> # defines the start value as well as the reset value for the rule to reset on new ruler [optional, 0 by default]
                reset_on_new_ruler = <yes/no> # sets whether the power value gets reset whenever a new ruler is chosen [optional, no is default]
                base_monthly_growth = <float> # defines the base monthly change of the power [optional, 0 by default]
                development_scaled_monthly_growth = <float> # defines a monthly change of the power based on the total development of the country [optional, 0 by default]
                monarch_power = <adm/mil/dip> # defines whether there is a power gain from one of the three ruler stats [optional]
                show_before_interactions = <yes/no> # defines whether the power bar will show above or below the interactions in the interface [optional, no is default]
                # scaled modifier works the following way:
                #       modifiers * (distance between current value and end_value)/100 [e.g. if current value is -50 and end_value is -100, this value here is 50]
                #       you can have as many scaled modifier sections as you want
                # [optional]
                scaled_modifier = {
			start_value = <float> # sets the start value for the scaling [optional, min is default]
			end_value = <float> # sets the end value for the scaling [optional, max is default]
			extend_beyond_value = <yes/no> # defines whether the scaled modifier also applies outside of the range (but then with its max/min value for the range defined) [optional, yes is default]
                        trigger = {
                                # Triggers Here
                        }
                        modifier = {
                                # Modifiers Here
                        }
                }
                # reverse scaled modifier works the following way:
                #       modifiers * (distance between current value and end_value)/100 [e.g. if current value is -50 and end_value is 0, this value here is 50]
                #       you can have as many reverse scaled modifier sections as you want
                # [optional]
                reverse_scaled_modifier = {
			start_value = <float> # sets the start value for the scaling [optional, min is default]
			end_value = <float> # sets the end value for the scaling [optional, max is default]
			extend_beyond_value = <yes/no> # defines whether the scaled modifier also applies outside of the range (but then with its max/min value for the range defined) [optional, yes is default]
                        trigger = {
                                # Triggers Here
                        }
                        modifier = {
                                # Modifiers Here
                        }
                }
		# range modifier is applied in the specified range and when the triggers are met, in constrast to scaled and reverse scaled modifier range modifier is applied as defined, there is no scaling applied
                #       you can have as many range modifier sections as you want
                # [optional]
		range_modifier = {
			start_value = <float> # sets the value where the modifier starts to apply [optional, min is default]
			end_value = <float> # sets the value where the modifier stops to apply [optional, max is default]
			trigger = {
					# Triggers Here
			}
			modifier = {
					# Modifiers Here
			}
		}
                # on max reach is an effect section that is executed when the power reaches the max value [optional]
                on_max_reached = {
                        # Effects Here
                }
                # on min reach is an effect section that is executed when the power reaches the min value [optional]
                on_min_reached = {
                        # Effects Here
                }
                is_good = <yes/no> # defines whether power gain modifiers are displayed in green or red [optional, yes is default]
        }
}
```

The value you use for `development_scaled_monthly_growth` is multiplied by the country's Development divided by `600`.

### Modifiers

For each power the game creates two [modifiers](../scripting/modifier-list.md) that can be used in any country and province (applying to the owner) modifier section:

```
monthly_<government_power_name> # additive, adds to the monthly change of the power
<government_power_name>_gain_modifier # multiplicative, affects effects that add power
```

You have to add localisation as well as an icon for each. The localisation strings and icon names are the same as the modifier names. The icons must be put into the `gfx/interface/ideas_EU4` folder.

### Localisation

Each power has two localisation strings, the name and the description:

```
<government_power_name>: "Name"
<government_power_name>_desc: "Description"
```

The description can use [customizable localization](../scripting/customizable-localization.md) and [localisation bracket commands](../scripting/localisation.md) to be more dynamic.

### Usage in Triggers

There are two [triggers](../scripting/triggers.md) associated with government powers. To check if a country has a specified amount of power, the following trigger is used:

```
has_government_power = {
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
        value = <float>
}
```

To check if a country has a specified power frozen, the following trigger is used:

```
government_power_frozen = {
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
}
```

### Usage in Effects

There are five [effects](../scripting/effects.md) associated with government powers. To affect the power value, the following effects can be used:

```
add_government_power = { # adds the specified amount of power
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
        value = <float>
}
add_government_power_scaled_to_seats = { # adds the specified amount of power scaled to the amount of parliament seats the country has
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
        value = <float>
}
set_government_power = { # sets the power to the specified amount
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
        value = <float>
}
```

To freeze - meaning the power cannot be changed anymore, neither by effects nor monthly modifiers nor reset on ruler - or unfreeze a power, the following effects can be used:

```
freeze_government_power = {
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
}
unfreeze_government_power = {
        mechanic_type = <government_mechanic_name>
        power_type = <government_power_name>
}
```

## Interactions

### Definition

There can be as many interactions as you want inside the interactions section. Interactions follow this format:

```
interactions = {
        <government_mechanic_interaction_name> = {
                gui = <string> # refers to a windowType in a .gui file in the interface folder [optional]
                center = <yes/no> # defines where the button's gui's starting position is (which then is further changed by the position of the element inside the gui) [optional, yes is default]
                icon = <sprite_type_name> # defines the sprite type to use for the button icon [optional, the sprite defined in the gui is used by default]
                cost_type = <government_power_name> # defines which power should be used as cost [optional]
                cost = <integer> # how much of the specified power is needed to use the interaction, when the interaction is used this much of the specified power is removed [optional]
                # the triggers that must be met to be able to see the button [optional]
                # even if not visible it will still occupy its space in the ui, meaning the ui will behave the same way whether the button is visible or not
                potential = {
                        # Triggers Here
                }
                # the triggers that must be met to be able to click the button [optional]
                trigger = {
                        # Triggers Here
                }
                # the effects that are executed when clicking the button
                effect = {
                        # Effects Here
                }
                cooldown_years = <integer> # defines the cooldown of the interaction in years [optional]
                cooldown_token = <string> # defines a token to use for the cooldown, used if you want multiple actions to share a cooldown [optional, by default each action will have its own cooldown]
                cooldown_desc = <string> # defines a loc string that will be inserted at the start of the tooltip for the cooldown [optional]
                ai_chance = { # the ai will check daily if it can use any of these interactions. If multiple are possible, the one with the highest ai_chance will be chosen.
                        factor = <float>
                        modifier = {
                                factor = <float>
                                # Triggers Here
                        }
                        # ...
                }
        }
}
```

### Localisation

Each interaction has two localisation strings, the name and the description:

```
<government_mechanic_interaction>: "Name"
<government_mechanic_interaction>_desc: "Description"
```

## GUI Set Up

### General Information

While specifying a [gui container](../assets/interface-modding.md) for the powers and interactions is optional, doing so will allow for much more customization. The gui code would be done within a `.gui` file in the `interface` folder (and possibly within a subfolder inside it, e.g. `government_mechanics`). Whether you can assign a gui to a power depends on how your interactions are set up. Under the following circumstances you can assign a gui to a power:

- no interactions exist
- no interaction uses the power as `cost_type`
- at least two interactions use the power as `cost_type`

Should those not be the case, the power itself will not be able to get a gui assigned. Instead the gui assigned to the interaction will also include the gui elements for the power. While those three gui elements must be present in their respective `windowType`, you can add additional ones freely, such as additional icons or texts. *Note however that these cannot be dynamic*, but can be used to display fixed text etc. Since you can assign a different gui per interaction, this allows you to have different button texts, for example. The `size` attribute of the `windowTypes` defines two things:

1. how much space you have until elements inside are cut off
2. positioning of later elements

For 2. this means that the starting position of the second interaction is defined by the `size` of the `windowType` used by the first. So e.g. if the `size` uses an `x` value of 100, then the second interaction button will be 100px to the right of the first. The `y` value defines the vertical offset. This also applies to the starting positions of the powers. **Note that there will always be three buttons in a row. You cannot have a new row start after fewer or more!**

### Combined GUI for Power and Interaction

For a case where the power and interaction use a combined gui, the `windowType` would have to include all three required gui elements:

```
guiTypes = {
        windowType = {
                name = "prussian_militarization_gov_mech_1_2"
                size = { x = 300 y = 82 }
                moveable = 0
                
                # bar and frame for the power type associated with this interaction (if it's unique to the interaction - if not, these will be hidden)
                iconType = { 
                        name = "government_power_bar"
                        spriteType = "GFX_prussian_militarization_power_bar"
                        position = { x = 16 y = 49 }
                }       

                # Frame
                iconType = {
                        name = "government_power_bar_frame"
                        spriteType = "GFX_prussian_militarization_frame"
                        position = { x = 0 y = 0 }
                        alwaystransparent = yes
                }       

                ### interaction button
                guiButtonType = {
                        name = "government_interaction_button"
                        quadTextureSprite = "GFX_prussian_militarization_upgrade"
                        position = { x = 10 y = 5 }
                        buttonFont = "vic_18"
                        clicksound = back_click
                }
        }
}
```

The name of the `windowType` can be chosen freely and is used for the gui attribute in the government mechanic file. The names of the two iconTypes as well as the `guiButtonType` must be as shown above. They are linked to hardcoded functions that apply the right interaction and power to them.

### Individual GUI for Power

In the case of having an individual gui for a power, this would only include the two `iconTypes` and not the `guiButtonType`.

```
guiTypes = {
        windowType = {
                name = "prussian_militarization_gov_mech_3_power"
                size = { x = 300 y = 72 }
                moveable = 0

                # background / the eagle
                iconType = { 
                        name = "government_power_bar"
                        spriteType = "GFX_prussian_militarization_power_bar"
                        position = { x = 16 y = 49 }
                }       

                # Frame
                iconType = {
                        name = "government_power_bar_frame"
                        spriteType = "GFX_prussian_militarization_frame"
                        position = { x = 0 y = 0 }
                        alwaystransparent = yes
                }
        }
}
```

### Individual GUI for Interaction

In the case of having an individual gui for an interaction, this would only include the `guiButtonType`.

```
guiTypes = {
        windowType = {
                name = "prussian_militarization_gov_mech_3_interaction"
                size = { x = 100 y = 50 }
                moveable = 0

                # Interaction button, graphics replaced from the interaction icon specification
                guiButtonType = {
                        name = "government_interaction_button"
                        quadTextureSprite = "GFX_russian_ability_ADM"
                        buttonFont = "vic_18"
                        clicksound = back_click
                }
        }
}
```

### Sprite Types for Progressbars

Should you consider making a gui for a power, you may want to have a unique looking progress bar. The sprite type for a progressbar is defined like this:

```
spriteTypes = {
	progressbartype = {
		name = "GFX_prussian_militarization_power_bar"
		color = { 1.0 0.0 0.0 }
		colortwo = { 1.0 1.0 1.0 }
		textureFile1 = "gfx/interface/government_mechanics/prussian_militarization/prussian_progress_bar.dds"
		textureFile2 = "gfx/interface/government_mechanics/prussian_militarization/prussian_progress_bar_empty.dds"
		size = { x = 260 y = 20 }
		effectFile = "gfx/FX/progress.lua"
	}
}
```

The `name` is used for the sprite type in the gui icon, the two `textureFiles` define the bar and its background texture. The `size` defines the size in the ui and thus also how many pixel of the bar each percent of progress is. This `size` should generally be kept the same as the actual image size.

## References

1. This value is defined in the [Defines](../scripting/defines.md) line `COUNTRY_DEVELOPMENT_SCALE`

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • Government Mechanics • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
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
