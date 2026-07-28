---
title: Graphical asset modding
source: https://eu4.paradoxwikis.com/Graphical_asset_modding
category: assets
description: "Explains how graphical assets are defined in .gfx files and bound to interface .gui elements."
---

# Graphical asset modding

Graphical assets are image files that have been defined in a `.gfx` file. This binds the image to a script name that is then referred to in the `.gui` interface files.

Graphical asset files can be found in /Europa Universalis IV/interface/*.gfx.

Note that for many assets, such as technology and equipment asset definitions, the image can be specified for a specific tag, i.e. `GFX_ENG_<name>`, which only displays the asset for the specified tag. This will override the base asset of the same name. This also applies to graphical culture, i.e. `GFX_african_<name>`.

## Sprite Types

### spriteType

A **spriteType** and **textSpriteType** asset entry follows this format:

```
spriteTypes = {
    spriteType = {
        name = "GFX_<name>"
        texturefile = <path>
        noOfFrames = <int>
        effectFile = <path>
        
        alwaystransparent = <bool>
        legacy_lazy_load = <bool>
        
        animation = {
            animationmaskfile = <path>
            animationtexturefile = <path>
            animationrotation = <float>
            animationlooping = <bool>
            animationtime = <float>
            animationdelay = <float>
            animationblendmode = <mode>
            animationtype = <type>
            animationrotationoffset = { 
                x = <float>
                y = <float>
            }
            animationtexturescale = {
                x = <float>
                y = <float>
            }
            animationframes = {
                <int> <int> # etc
            }
        }
    }
}
```

**name** is the name you have given to the asset. This may be prefixed with various other segments, such as *idea* for idea images, etc.

**texturefile** is the path to the image, based on the /Europa Universalis IV/, meaning you only include the folders within this folder, not the full filepath.

**noOfFrames** is used for images with multiple *frames* within, for example `GFX_unit_level` has five images within for each of the unit level images, and so would have `noOfFrames = 5` set within its asset definition.

**effectFile** is used to define an effect state to apply to the image, i.e. the button press effect on a button image. Effects are found in /Europa Universalis IV/gfx/FX/*.lua. Multiple can be defined to add multiple effects.

**alwaystransparent** defines whether the image is bound by its alpha channel with regards to player clicks. Otherwise the bounding box is the image dimensions.

**legacy_lazy_load** defines whether the image is lazy loaded.

**animation** scope is used to add animation to an image. It uses the following attributes:

- **animationmaskfile** controls the mask image for the animation.
- **animationtexturefile** controls the color image used for the animation.
- **animationrotation** controls the rotation of the animation image. By default it is -90 clockwise.
- **animationlooping** controls whether the animation loops.
- **animationtime** controls the duration of the animation. It is measured in seconds.
- **animationdelay** controls the delay between animation loops. It is measured in seconds.
- **animationblendmode** controls the blend mode for the animation image. Can be *add*, *multiply* or *overlay*.
- **animationtype** controls the type of animation. Can be *scrolling*, *rotating* or *pulsing*.
- **animationrotationoffset** controls the *x* and *y* offsets for the rotation.
- **animationtexturescale** controls the scale of the animation image.
- **animationframes** sets the number of frames within the animation image.

## frameAnimatedSpriteType

A **frameAnimatedSpriteType** asset entry follows this format:

```
spriteTypes = {
    frameAnimatedSpriteType = {
        name = "GFX_<name>"
        texturefile = "<path>"
        noOfFrames = <int>
        effectFile = "<path>"
        
        animation_rate_fps = <int>
        looping = <bool>
        play_on_show = <bool>
        pause_on_loop = <float>
        
        alwaystransparent = <bool>
    }
}
```

**name** is the name you have given to the asset. This may be prefixed with various other segments, such as *idea* for idea images, etc.

**texturefile** is the path to the image, based on the /Europa Universalis IV/, meaning you only include the folders within this folder, not the full filepath.

**noOfFrames** is used for images with multiple *frames* within, for example `GFX_unit_level` has five images within for each of the unit level images, and so would have `noOfFrames = 5` set within its asset definition.

**effectFile** is used to define an effect state to apply to the image, i.e. the button press effect on a button image. Effects are found in /Europa Universalis IV/gfx/FX/*.lua. Multiple can be defined to add multiple effects.

**animation_rate_fps** is the rate at which the animation plays.

**looping** defines whether the animation loops.

**play_on_show** defines whether the animations starts playing when visible.

**pause_on_loop** defines the length of time to pause for after an animation loop.

**alwaystransparent** defines whether the image is bound by its alpha channel with regards to player clicks. Otherwise the bounding box is the image dimensions.

## progressbartype

A **progressbartype** asset entry is used for progress bars. It follows this format:

```
spriteTypes = {
    progressbartype = {
        name = "GFX_<name>"
        textureFile1 = "<path>"
        textureFile2 = "<path>"
        color = { <r> <g> <b> }
        color2 = { <r> <g> <b> }
        size = { 
            x = <int>
            y = <int>
        }
        effectFile = <path>
        
        horizontal = <bool>
    }
}
```

**name** is the name you have given to the asset. This may be prefixed with various other segments, such as *idea* for idea images, etc.

**textureFile1** is the image to use for the progress bar.

**textureFile2** is the image to use for the background of the progress bar.

**color** defines the unprogressed color of the bar. It is decimal RGB.

**colortwo** defines the progressed color of the bar. It is decimal RGB.

**size** defines the size of the progress bar section in height and width.

**effectFile** is used to define an effect state to apply to the image, i.e. the button press effect on a button image. Effects are found in /Europa Universalis IV/gfx/FX/*.lua. Multiple can be defined to add multiple effects.

**horizontal** defines whether the progress bar is horizontal or not. By default a bar is horizontal.

## corneredTileSpriteType

A **corneredTileSpriteType** asset entry is used for tiling textures that tile to fill the size of the interface element they are used in. It follows this format:

```
spriteTypes = {
    corneredTileSpriteType = {
        name = "GFX_<name>"
        texturefile = "<path>"
        noOfFrames = <int>
        size = {
            x = <int>
            y = <int>
        }
        borderSize = {
            x = <int>
            y = <int>
        }
        effectFile = <path>
        
        alwaystransparent = <bool>
        tilingCenter = <bool>
        
        looping = <bool>
        animation_rate_spf = <int>
    }
}
```

**name** is the name you have given to the asset. This may be prefixed with various other segments, such as *idea* for idea images, etc.

**texturefile** is the path to the image, based on the /Europa Universalis IV/, meaning you only include the folders within this folder, not the full filepath.

**noOfFrames** is used for images with multiple *frames* within, for example `GFX_unit_level` has five images within for each of the unit level images, and so would have `noOfFrames = 5` set within its asset definition.

**size** determines the size of the tile.

**borderSize** determines the size of the border.

**effectFile** is used to define an effect state to apply to the image, i.e. the button press effect on a button image. Effects are found in /Europa Universalis IV/gfx/FX/*.lua. Multiple can be defined to add multiple effects.

**alwaystransparent** defines whether the image is bound by its alpha channel with regards to player clicks. Otherwise the bounding box is the image dimensions.

**tilingCenter** defines whether the center of the image is used for tiling, rather than the top left corner.

**looping** defines whether the animation loops.

**animation_rate_spf** defines the framerate at which the animation plays.

## maskedShieldType

A **maskedShieldType** asset entry is used for country shields. It follows this format:

```
spriteTypes = {
    corneredTileSpriteType = {
        name = "GFX_<name>"
        textureFile1 = <path>
        textureFile2 = <path>
        effectFile = <path
    }
}
```

**name** is the name you have given to the asset. This may be prefixed with various other segments, such as *idea* for idea images, etc.

**textureFile1** is the image to use for the shield background

**textureFile2** is the image to use for the shield mask.

**effectFile** is used to define an effect state to apply to the image, i.e. the button press effect on a button image. Effects are found in /Europa Universalis IV/gfx/FX/*.lua. Multiple can be defined to add multiple effects.

## Object Types

## animatedmaptext

A **animatedmaptext** asset entry is used for text that appears from the map. It follows this format:

```
objectTypes = {
    animatedmaptext = {
        name = <name>
        speed = <float>
        textblock = {
            text = <string>
            color = { <r> <g> <b> }
            font = <path>
            position = { 
                x = <int>
                y = <int>
            }
            size = {
                x = <int>
                y = <int>
            }
            format = <type>
            cull_distance = <float>f
        }
    }
}
```

**name** is the name of the map text. It is not possible to add custom ones.

**speed** is the fade time of the text.

**textblock** controls the attributes of the text that appears.

## Font Types

## textcolors

A **textcolors** entry defines the text colors used in localization with the § symbol. It follows this format:

```
bitmapfonts = {
    textcolors = {
        <symbol> = { <r> <g> <b> }
    }
}
```

**symbol** is the character used in the localization, i.e. **H**.

**RGB** is the color that the symbol applies. It is integer RGB.

## bitmapfont

A **bitmapfont** entry defines a font used in the game. It follows this format:

```
bitmapfonts = {
    bitmapfont = {
        name = <name>
        path = <path>
        color = <hex>
        border_color = <hex>
        textcolors = {
            <symbol> = { <r> <g> <b> }
        }
        cursor_offset = {
            <int>
            <int>
        }
    }
}
```

**name** is the name of the font.

**path** is the path to the font. Fonts are found in /Europa Universalis IV/gfx/fonts/.

**color** is the default color of the font. It is a hexidecimal RGB code.

**border_color** is the border color of the font. It is a hexidecimal RGB code.

**textcolors** alters the global textcolors for the font it is nested within.

**cursor_offset** offsets the text cursor for the font. Defines the *x* position and then the *y* position.

## Tools

## Compression settings for .dds in paint.net

Using the correct settings to get the best quality out of your work, can give one a headache. Different types of compression work with different icon types. BC3 and below is discouraged, they result in noticeable lower quality, and if possible an uncompressed format is recommended. BC3(Liniear, DXT5) and B8G8R8A8(Liniear, A8R8G8B8) usualy work.

BC1 to BC7 are lossy compression formats, with BC1 having the highest compression. A8R8G8B8 etc. are uncompressed formats. Experiencing shifts in color is probably due to the wrong uncompressed format beeing used (e.g. RGB reversed to BGR). Some formats do not support correctly transparency.

- **Government Reform:** Uncompressed format recommended¹. Using a compressed format will result in an extra border in-game.
- **Mission Icons:** Uncompressed format recommended¹.
- **Anglican Aspect Icons:** Uncompressed format recommended¹.

¹Best to use B8G8R8A8(Linear, A8R8G8B8).

Side note: Differences between enabling/disabling Mip Maps are unknown. If you find settings that work better, please edit the article.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](../mechanics/advisor-modding.md) • [Ages](../mechanics/age-modding.md) • [Bookmarks](../mechanics/scenario-modding.md) • [Buildings](../mechanics/building-modding.md) • [Casus belli](../mechanics/casus-belli-modding.md) • [Colonial regions](../mechanics/colonial-regions-modding.md) • [Countries](../mechanics/country-creation.md) • [Culture](../mechanics/culture-modding.md) • [Decisions](../mechanics/decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](../mechanics/diplomatic-action-modding.md) • [Disasters](../mechanics/disaster-modding.md) • [Empire of China](../mechanics/empire-of-china-modding.md) • [Estates](../mechanics/estate-modding.md) • [Events](../mechanics/event-modding.md) • [Factions](../mechanics/faction-modding.md) • [Government](../mechanics/government-modding.md) • [Government Mechanics](../mechanics/government-mechanic-modding.md) • [Great projects](../mechanics/great-project-modding.md) • [History](../mechanics/history-modding.md) • [Holy Roman Empire](../mechanics/holy-roman-empire-modding.md) • [Idea groups](../mechanics/idea-group-modding.md) • [Institutions](../mechanics/institutions-modding.md) • [Mercenaries](../mechanics/mercenaries-modding.md) • [Missions](../mechanics/mission-modding.md) • [Modifiers](../mechanics/modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](../mechanics/parliament-modding.md) • [Peace treaties](../mechanics/peace-treaty-modding.md) • [Personalities](../mechanics/ruler-personality-modding.md) • [Policies](../mechanics/policy-modding.md) • [Rebel types](../mechanics/rebel-modding.md) • [Religion](../mechanics/religion-modding.md) • [Subject types](../mechanics/subject-type-modding.md) • [Technology](../mechanics/technology-modding.md) • [Trade companies](../mechanics/trade-company-modding.md) • [Trade goods](../mechanics/trade-goods-modding.md) • [Units](../mechanics/unit-modding.md) |
| --- | --- |

| Map | [Map](../mechanics/map-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Random New World](../mechanics/random-new-world-modding.md) • [Trade nodes](../mechanics/trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](model-modding.md) • [Interface](interface-modding.md) • Graphical Assets • [Fonts](font-modding.md) • [Unit models](unit-models.md) |
| --- | --- |

| Audio | [Music](music-modding.md) • [Sound](sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • [Run files](../scripting/run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](../mechanics/province-modding.md) • [Map Modding Quick Reference](../mechanics/map-modding-quick-reference.md) • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](../scripting/scripting-tutorial.md) |
| --- | --- |
