---
title: Interface modding
source: https://eu4.paradoxwikis.com/Interface_modding
category: assets
description: "Explains the .gui interface file format, covering containers, elements, and custom GUI files."
---

# Interface modding

In Europa Universalis IV, the interface refers to the user interface the player uses to interact with the game.

## Overview

The components of an interface file can be broken into two groups: containers and elements. For example, *windowType* is a container, whereas *iconType* is an element.

An interface file uses the **.gui** filetype. All interface files are found in /Europa Universalis IV/interface/.

A custom gui file uses **.txt** with normal paradox scripting. All custom gui files are found in `/Europa Universalis IV/common/custom_gui`.

When *internal* is used here, it is referring to the source code that only Paradox can edit. In short, it means the subject it refers to is not modifiable. While many elements are internal, they can also have a scripted custom_gui backend.

## Containers

Containers are used to group together elements and associate them with an internal function.

As of version 1.37, it is now possible to add custom containers, in the form of windowType custom gui. Pre-1.37, there was no way to do this.

For example, *countryreligionview* in *countryreligionview.gui* contains all the specific containers for each religion mechanic. Nested within, *orthodox_specific_window* is a container for the Orthodox interface. Below this is the *muslim_specific_window*, which is a container for the Piety interface.

Therefore, if you added both mechanics to a religion, you as a player would only see the Orthodox interface.

## windowType

The most common container type, used to hold any group of elements.

The following attributes are commonly used:

- **name** - The container name.
- **background** - The name of an iconType or guiButtonType element to use as the container background.
- **position** - The screen position of the container relative to the parent window.
- **orientation** - Sets the orientation origin for the *position* attribute relative to the parent window.
- **size** - The bounding box for the container.
- **moveable** - Sets whether the container can be dragged around. Requires a guiButtonType element set as the background.
- **fullscreen** - Sets whether the container is considered to obscure the whole screen.

The following attributes are used for animated containers:

- **show_position** - The screen position the container moves to in *show* mode.
- **hide_position** - The screen position the container moves to in *hide* mode.
- **animation_type** - The animation type used to move the container (always *decelerated*).
- **animation_time** - The animation time (always *300*).
- **upsound** - The sound to play when container moves to *show* position.
- **downsound** - The sound to play when container moves to *hide* position.

The following attributes are rarely or never used:

- **dontRender**
- **horizontalBorder**
- **verticalBorder**

*windowType* custom gui elements use `custom_window` and have the following properties:

- **name** - Must match the name of the windowType.
- **potential** - Trigger that determines if the window is visible.

## scrollbarType

The **scrollbarType** is used to define which elements a scrollbar is composed of.

The following attributes are used:

- **name** - The scrollbar name.
- **slider** - The button element to use as the scrollbar slider.
- **track** - The button element to use as the scrollbar tracker.
- **leftbutton** - The button element to use as the scrollbar left increment button.
- **rightbutton** - The button element to use as the scrollbar right increment button.
- **position** - The screen position of the scrollbar.
- **size** - The bounding box for the scrollbar.
- **priority** - The priority the scrollbar has over other elements.
- **borderSize** - The bounding box for border of the scrollbar.
- **maxValue** - The maximum value the scrollbar moves to (used to control the increments).
- **minValue** - The minimum value the scrollbar moves to (used to control the increments).
- **stepSize** - The size of increments using the increment button.
- **startValue** - The initial size the slider for the scrollbar starts at.
- **horizontal** - Sets whether the scrollbar is horizontal (1) or vertical (0).

## Elements

There are multiple element types used within containers. All elements must be used within containers, they will not work outside of one.

Elements will inherit the orientation of the containers they are located in unless the orientation is specified for the element itself.

The following elements do not rely on internal code, and can be freely added:

- **iconType** - Used for static images.
- **instantTextBoxType** - Used for text.
- **guiButtonType** - Used for buttons.

The following elements do rely on internal code. You can add new elements, but they will not be populated with data, making such usage very limited.

- **smoothListboxType** - Used for smooth scrollable lists.
- **listboxType** - Used for scrollable lists.
- **checkboxType** - Used for checkboxes.
- **OverlappingElementsBoxType** - Used for overlapping many elements.
- **editBoxType** - Used for editable textboxes.
- **shieldtype** - Used to display country flags.

The following elements are legacy:

- **textBoxType** - Same as *instantTextBoxType*.
- **eu3dialogtype** - Same as *windowType*.
- **shieldtype** - Only used within *eu3dialogtype*. Different elements are used for flags in more recent files.

## iconType

The *iconType* element is used to add images to the interface. It's usage overlaps with *guiButtonType*, which is similar but operates as a button.

The following attributes are used:

- **name** - The icon name.
- **position** - The screen position of the container relative to the parent window.
- **orientation** - Sets the orientation origin for the *position* attribute relative to the parent window.
- **spriteType** - The image to use for the icon. Refers to a *spriteType* definition.
- **quadTextureSprite** - The image to use for the icon. Refers to a dynamic *spriteType* definitions (i.e. flags) or multi-frame *spriteType* definitions.
- **frame** - Which frame to use for the icon when using a multi-frame image.
- **alwaystransparent** - Forces the icon to allow click through, i.e. clicking on an element behind another element.
- **hint_tag** - Set the hint key the icon uses to display a hint tooltip with when hovered over.
- **scale** - Multiplies the size of the image by this decimal value.
- **rotation** - Rotates the image by this decimal value, in radians. 90° is 1.5708 radians.
- **scripted** - Set to "yes" for it to recognize the custom gui file.

*iconType* custom gui elements use `custom_icon` and have the following properties:

- **name** - Must match the name of the iconType.
- **potential** - If the trigger evaluates true, then the icon is displayed.
- **tooltip** - Localization key for the tooltip on hover. Can be customizable localization.
- **frame** - Determines the image frame used; this evaluates from first to last. The first frame that evaluates true is used. Use as many as needed. Has two clauses:
  - **number** - Which frame is used in multi-frame .dds files like *icon_religions.dds*
  - **trigger** - Frame will be used if evaluates to true.
- **frame_variable** - A variable can be used instead of a trigger clause. Use string of variable name. This always checks the `ROOT` scope.

## instantTextBoxType

The *instantTextBoxType* element is used to add text to the interface. In some instances, the text for the element is generated internally (i.e. *regiment_count*). In these instances you cannot edit the text unless it is exposed in an localized string.

The following attributes are used:

- **name** - The textbox name.
- **position** - The screen position of the container relative to the parent window.
- **orientation** - Sets the orientation origin for the *position* attribute relative to the parent window.
- **text** - The text displayed by the textbox.
- **font** - The font to use for the text. This is required or you will get an error.
- **maxWidth** - The maximum allowable width of the textbox.
- **maxHeight** - The maximum allowable height of the textbox.
- **fixedsize** - Whether the textbox should truncate text that exceeds its limits.
- **truncate** - Unknown effect. Set to *yes* or *no*.
- **format** - How the text is aligned.
- **vertical_alignment** - The vertical alignment of the text. Can be *top*, *centre*, *bottom*.
- **borderSize** - The bounding box for the border of the textbox.
- **alwaystransparent** - Forces the text box to ignore the cursor, i.e. clicking on an element behind another element. It will also ignore the scrollwheel if the textbox has a scrollbar.
- **text_color_code** - Overrides the color code to the specified color. Colors are defined in *core.gfx*.
- **scripted** - Set to "yes" for it to recognize the custom gui file.

The following attributes are rarely or never used:

- **textureFile** - legacy, only works with *TextBoxType* elements that cannot be scripted.

Valid *format* values:

- left
- centre
- right

*instantTextBoxType* custom gui elements use `custom_text_box` and have the following properties:

- **name** - Must match the name of the *instantTextBoxType*.
- **potential** - If the trigger evaluates true, then the textbox is displayed.
- **tooltip** - Localization key for the tooltip on hover. Can be customizable localization.

The text that the button displays is the localization key that corresponds with the name attribute of the custom gui element. For example, this text box,

```
custom_text_box = {
    name = my_amazing_text
    potential = { always = true }
    tooltip = my_amazing_text_tooltip
}
```

and this localization,

```
l_english:
 my_amazing_text:0 "[ROOT.GetName]"
 my_amazing_text_tooltip:0 "[Root.GetName] is amazing!"
```

would result in the text of the box being the name of the country, and the tooltip being the name of the country and then "is amazing!"

## guiButtonType

The *guiButtonType* element is used to add buttons to the interface. Buttons are composed of an image and text, so they operate in a similar manner to *iconType* and *instantTextBoxType*.

The following attributes are used:

- **name** - The button name.
- **position** - The screen position of the container relative to the parent window.
- **orientation** - Sets the orientation origin for the *position* attribute relative to the parent window.
- **spriteType** - The image to use for the button. Refers to a *spriteType* definition.
- **quadTextureSprite** - The image to use for the button. Refers to a dynamic *spriteType* definitions (i.e. flags) or multi-frame *spriteType* definitions.
- **frame** - Which frame to use for the button when using a multi-frame image.
- **alwaystransparent** - Forces the button to allow click through, i.e. clicking on an element behind another element.
- **buttonText** / **text** - The text displayed by the button.
- **buttonFont** / **font** - The font to display the button text in.
- **format** - How the text is aligned.
- **vertical_alignment** - The vertical alignment of the text. Can be *top*, *centre*, *bottom*.
- **shortcut** - The shortcut to add for this button. *Warning: a user may need to reset their shortcuts if you later change the shortcut for a button.*
- **extra_shortcut** - A second shortcut to use for this button. *Warning: a user may need to reset their shortcuts if you later change the shortcut for a button.*
- **clicksound** - The sound to use when a mouse click is released.
- **upsound** - The sound to use when the mouse stops hovering the button.
- **downsound** - The sound to use when first clicked, but not released.
- **oversound** - The sound to use when hovered. Also plays when a click is released.
- **no_clicksound** - `no_clicksound = yes` disables the default click sound
- **hint_tag** - Set the hint key the icon uses to display a hint tooltip with when hovered over.
- **pdx_tooltip** - Set the short tooltip this button uses.
- **pdx_tooltip_delayed** - Set the full tooltip this button uses.
- **scale** - Multiplies the size of the image by this decimal value.
- **rotation** - Rotates the image by this decimal value, in radians. 90° is 1.5708 radians.
- **scripted** - Set to "yes" for it to recognize the custom gui file.

The following attributes are rarely or never used:

- **tooltip** - Never used.
- **tooltipText** - Never used.
- **delayedTooltipText** - Never used.

*guiButtonType* custom gui elements use `custom_button` and have the following properties:

- **name** - Must match the name of the *guiButtonType*.
- **potential** - If the trigger evaluates true, then the button is displayed.
- **trigger** - Button will be clickable when true. *Warning:* *if false, the button can be clicked through, and buttons beneath can be clicked even if covered.*
- **effect** - The effect that will run upon clicking. (It is recommended to make a customizable effect, but it is optional). Can be used with `custom_tooltip` to show additional localization.
- **tooltip** - Localization key for the tooltip on hover. Can be customizable localization.
- **frame** - Determines the image used; the first frame that evaluates true is used. Has two clauses:
  - **number** - Which frame is used in multi-frame .dds files like *icon_religions.dds*
  - **trigger** - Frame will be used if evaluates to true

In addition to serving as buttons, *guiButtonType* also serve as the gui element for *shields* (or flags.) They use `custom_shield` and have the following properties:

- **name** - Must match the name of the *guiButtonType*.
- **potential** - If the trigger evaluates true, then the icon is displayed.
- **trigger** - Button will be clickable when true.
- **effect** - The effect that will run upon clicking. (It is recommended to make a customizable effect, but it is optional.)
- **tooltip** - Localization key for the tooltip on hover. Can be customizable localization.
- **global_event_target** - What to country to take the flag from. Must be a global event target.
- **open_country** - Set to "yes" to make clicking open the targets diplomacy menu to the player.

## smoothListboxType

The *smoothListboxType* element is used to define a listbox, which is a scrollable list that is populated with entries. Typically these elements are internally linked with another container, which composes the actual entry used in the list box.

The following attributes are used:

- **name** - The listbox name.
- **position** - The screen position of the listbox.
- **orientation** - Sets the orientation origin for the *position* attribute.
- **size** - The bounding box for the listbox.
- **spacing** - The spacing to use between listbox entries.
- **horizontal** - Whether the listbox is horizontal (1) or vertical (0).
- **scrollbartype** - The scrollbar to use for the listbox.
- **bordersize** - The bounding box for the border for the listbox.
- **alwaystransparent** - Forces the listbox to allow click through, i.e. clicking on an element behind another element.

The following attributes are rarely or never used:

- **background** - Never used.

## listboxType

The *listboxType* element is used to define a listbox, which is a scrollable list that is populated with entries. Typically these elements are internally linked with another container, which composes the actual entry used in the list box.

The following attributes are used:

- **name** - The listbox name.
- **position** - The screen position of the listbox.
- **orientation** - Sets the orientation origin for the *position* attribute.
- **size** - The bounding box for the listbox.
- **spacing** - The spacing to use between listbox entries.
- **horizontal** - Whether the listbox is horizontal (1) or vertical (0).
- **scrollbartype** - The scrollbar to use for the listbox.
- **bordersize** - The bounding box for the border for the listbox.
- **alwaystransparent** - Forces the listbox to allow click through, i.e. clicking on an element behind another element.

The following attributes are rarely or never used:

- **background** - Never used.

## checkboxType

The *checkboxType* element is used to add checkboxes to the interface. The actual effect of the checkbox is defined internally.

The following attributes are used:

- **name** - The checkbox name.
- **position** - The screen position of the checkbox.
- **orientation** - Sets the orientation origin for the *position* attribute.
- **spriteType** - The image to use for the checkbox. Refers to a *spriteType* definition.
- **quadTextureSprite** - The image to use for the checkbox. Refers to a dynamic *spriteType* definitions (i.e. flags) or multi-frame *spriteType* definitions.
- **frame** - Which frame to use for the checkbox when using a multi-frame image.
- **alwaystransparent** - Forces the checkbox to allow click through, i.e. clicking on an element behind another element.
- **buttonText** - The text displayed by the checkbox.
- **buttonFont** - The font to display the checkbox text in.
- **shortcut** - The shortcut to add for this checkbox.
- **clicksound** - The sound to use when clicked.
- **hint_tag** - Set the hint key the checkbox uses to display a hint tooltip with when hovered over.
- **pdx_tooltip** - Set the short tooltip this checkbox uses.
- **pdx_tooltip_delayed** - Set the full tooltip this checkbox uses.
- **scale** - Scales the checkbox size.

The following attributes are rarely or never used:

- **tooltip** - Never used.
- **tooltipText** - Never used.
- **delayedTooltipText** - Never used.

## editBoxType

The *editBoxType* element is used to add editable textboxes to the interface.

The following attributes are used:

- **name** - The textbox name.
- **position** - The screen position of the textbox.
- **orientation** - Sets the orientation origin for the *position* attribute.
- **text** - The text displayed by the textbox.
- **font** - The font to use for the text.
- **maxWidth** - The total width in pixels at which text is displayed.
- **maxHeight** - The total height in pixels at which text is displayed.
- **format** - How the text is aligned.
- **fixedsize** - Whether the textbox should truncate text that exceeds its limits.
- **borderSize** - The bounding box for the border of the textbox.
- **alwaystransparent** - Forces the text to allow click through, i.e. clicking on an element behind another element.
- **ignore_tab_navigation** - Makes the element ignore tab navigation.

## OverlappingElementsBoxType

The *OverlappingElementsBoxType* element is used to define a special kind of listbox that dynamically overlaps sub-elements within itself.

The following attributes are used:

- **name** - The listbox name.
- **position** - The screen position of the listbox.
- **orientation** - Sets the orientation origin for the *position* attribute.
- **size** - The bounding box for the listbox.
- **spacing** - The spacing to use between listbox entries.
- **horizontal** - Whether the listbox is horizontal (1) or vertical (0).
- **bordersize** - The bounding box for the border for the listbox.
- **alwaystransparent** - Forces the listbox to allow click through, i.e. clicking on an element behind another element.

The following attributes are rarely or never used:

- **textureFile** - Never used for anything.

Valid *format* values:

- left
- centre
- right

## Position and Orientation

Understanding how the position coordinates work is important to understanding how to edit interfaces correctly.

The *orientation* attribute used by an element (or container) informs you where the anchor point for the element is, relative to the parent element. For example, *UPPER_LEFT* means the *( 0, 0 )* position is in the top left corner of the parent window, whereas *LOWER_RIGHT* is the bottom right.

The *position* attribute then works from this origin position. Therefore, if you want an element to be on the opposite side of the screen, you'd want to change the *orientation* first.

This system is used because it allows the interface to adapt to different resolutions. Because all positions are tied to a specific origin that is dynamically calculated from the player's screen resolution, the placement of containers and elements are kept consistent.

So, if you want to ensure your interface edits are consistent, you must use the *orientation* attribute properly.

A mistake would be to edit the *position* solely, for example `position = { x = 1800 y = 200 }`. This would look fine for anybody with a screen width greater than 1800px (i.e. 1900 x 1200 upwards), but the element would be off screen for those with smaller screens.

Valid *orientation* values:

- CENTER
- UPPER_LEFT
- LOWER_LEFT
- UPPER_RIGHT
- LOWER_RIGHT

## Resolution Checks

By using the *if_resolution* scope within containers and elements, you can change how they are displayed depending on the screen width and height.

You can also use *if_resolution* to enclose entire containers and elements.

This is useful when *orientation* cannot achieve, i.e. moving a button because the background used is changed depending on resolution.

Here is an example of moving a button:

```
guiButtonType = {
    name ="close_button"
    if_resolution = {
        max_height = 867
        position = { x = 560 y = -48 }
        quadTextureSprite = "GFX_button_close"
        buttonText = ""
    }	
    if_resolution = {
        min_height = 868
        quadTextureSprite ="button_type_1"
        position = { x= 214 y = 664 }
        buttonText = "CLOSE"				
    }			
    buttonFont = "vic_18"
    shortcut = "ESCAPE"
}
```

Here is an example of changing the background image:

```
iconType =
{
    name ="religionpanel_bg_bottom"
    if_resolution = {
        max_height = 899
        spriteType = "GFX_country_religion_view_bg_bottom_standard"
    }
    if_resolution = {
        max_height = 1079
        min_height = 900
        spriteType = "GFX_country_religion_view_bg_bottom_large"
    }
    if_resolution = {
        min_height = 1080
        spriteType = "GFX_country_religion_view_bg_bottom_huge"
    }
    position = { x= -7 y = -10 }
    Orientation = "UPPER_LEFT"
}
```

## Custom GUI scopes

Custom gui objects have scopes depending on what windows they were placed in. As of 1.37, windows not in this table will inherit ROOT from the parent window.

FROM is always the country that has the gui window open.

| Window | ROOT | Notes |
| --- | --- | --- |
| province_window | Clicked Province |  |
| buildings_window | Clicked Province |  |
| state_window | Clicked Province |  |
| countrycourtview | FROM |  |
| countrygovernmentview | FROM |  |
| countrydiplomacyview | Selected country |  |
| countryeconomyview | FROM |  |
| countrytradeview | FROM |  |
| countrytechnologyview | FROM |  |
| countryideasview | FROM |  |
| countrymissionsview | Selected country | The country whose missions are being viewed |
| countrydecisionsview | FROM |  |
| countrystabilityview | FROM |  |
| countryreligionview | FROM |  |
| countrymilitaryview | FROM |  |
| countrysubjectview | FROM |  |
| countryestatesview | FROM |  |
| ages_view | FROM |  |
| TradeNodeInterface | Trade capital of a trade node |  |
| hre_window | FROM |  |
| papacy_window | FROM |  |
| All faction windows | FROM |  |
| celestial_window | FROM |  |
| natives_window | FROM |  |
| reforms_window | FROM |  |
| parliament_window | FROM | Currently bugged, GUI appears but does not properly check triggers or potential (as of 1.36, unknown if still true.) |
| topbar | FROM | Currently bugged, may spam error log. |
| siege | Province |  |
| colonisationpanel | Province |  |

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
| --- | --- |

| Map | [Map](../mechanics/map-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Random New World](../mechanics/random-new-world-modding.md) • [Trade nodes](../mechanics/trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](model-modding.md) • Interface • [Graphical Assets](graphical-asset-modding.md) • [Fonts](font-modding.md) • [Unit models](unit-models.md) |
| --- | --- |

| Audio | [Music](music-modding.md) • [Sound](sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • [Run files](../scripting/run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](../scripting/scripting-tutorial.md) |
| --- | --- |
