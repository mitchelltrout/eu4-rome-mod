---
title: Map Modding Quick Reference
source: https://eu4.paradoxwikis.com/Map_Modding_Quick_Reference
category: mechanics
description: "This page will serve as a map modding quick reference guide to help modders quickly find the proper image export settings for their image editor of choice."
---

# Map Modding Quick Reference

This page will serve as a **map modding quick reference** guide to help modders quickly find the proper image export settings for their image editor of choice. It will also contain some handy guides and notes for common map editing tasks. For a complete reference of the different map files (images and text), visit [Map modding](map-modding.md).

## Map Export Settings

This is a reference guide for the required map export settings when working with map image files in Europa Universalis IV.

### Gimp Export Settings

**Gimp Export Settings**

| Map Image | Dimensions | Image Mode | Image Precision | Export Settings | Notes |
| --- | --- | --- | --- | --- | --- |
| `heightmap.bmp` | Same dimensions as defined in `default.map` | Grayscale | 8 bit integer | Default BMP Export |  |
| `world_normal.bmp` | Half the dimensions defined in `default.map` | RGB | 8 bit integer | Ensure that "Advanced Options" -&gt; "24 bits R8 G8 B8" is selected | Guide on how to generate `world_normal.bmp` |
| `provinces.bmp` | Same dimensions as defined in `default.map` | RGB | 8 bit integer | Ensure that "Advanced Options" -&gt; "24 bits R8 G8 B8" is selected |  |
| `terrain.bmp`<br>`rivers.bmp` | Same dimensions as defined in `default.map` | Indexed | 8 bit integer | Default BMP Export |  |
| `trees.bmp` | ⅛ the dimensions defined in `default.map` dimensions (see notes) | Indexed | 8 bit integer | Default BMP Export | The scaling can be whatever you like, but a smaller image creates larger clumps of trees,<br>and a larger image will create smaller clumps of trees. Vanilla uses a factor of ⅛. |
| `colormap_autumn.dds`<br>`colormap_spring.dds`<br>`colormap_summer.dds`<br>`colormap_water.dds`<br>`colormap_winter.dds`<br> | Half the dimensions defined in `default.map` | RGB | 8 bit integer | Compression: None<br>Format: RGB8 | Older versions of GIMP did not support DDS images. If you cannot open or export the DDS file format, first try updating GIMP to the latest version. |

### Photoshop Export Settings

**Photoshop Export Settings**

| Map Image | Dimensions | Image Mode | Image Precision | Export Settings | Notes |
| --- | --- | --- | --- | --- | --- |
| `heightmap.bmp` | Same dimensions as defined in `default.map` | Grayscale | 8 bit integer |  |  |
| `world_normal.bmp` | Half the dimensions defined in `default.map` | RGB | 8 bit integer |  |  |
| `provinces.bmp` | Same dimensions as defined in `default.map` | RGB | 8 bit integer |  |  |
| `terrain.bmp`<br>`rivers.bmp` | Same dimensions as defined in `default.map` | Indexed | 8 bit integer |  |  |
| `trees.bmp` | ⅛ the dimensions defined in `default.map` dimensions (see notes) | Indexed | 8 bit integer |  | The scaling can be whatever you like, but a smaller image creates larger clumps of trees,<br>and a larger image will create smaller clumps of trees. Vanilla uses a factor of ⅛. |
| `colormap_autumn.dds`<br>`colormap_spring.dds`<br>`colormap_summer.dds`<br>`colormap_water.dds`<br>`colormap_winter.dds`<br> | Half the dimensions defined in `default.map` | RGB | 8 bit integer |  |  |

### Paint.NET Export Settings

**Paint.NET Export Settings**

| Map Image | Dimensions | Export Settings | Notes |
| --- | --- | --- | --- |
| `heightmap.bmp` | This file cannot be exported by Paint.NET due to its lack of grayscale BMP support. |  | You may edit this file in Paint.NET and copy it to a program such as Gimp for exporting and saving. |
| `world_normal.bmp` | Half the dimensions defined in `default.map` | Dithering: 0 |  |
| `provinces.bmp` | Same dimensions as defined in `default.map` | Ensure that Bit Depth is set to "24-bit" when exporting. |  |
| `terrain.bmp`<br>`rivers.bmp`<br>`trees.bmp` | These files cannot be exported by Paint.NET due to its lack of indexed BMP support. |  | You may edit these files in Paint.NET and copy it to a program such as Gimp for exporting and saving. |
| `colormap_autumn.dds`<br>`colormap_spring.dds`<br>`colormap_summer.dds`<br>`colormap_water.dds`<br>`colormap_winter.dds`<br> | Half the dimensions defined in `default.map` | B8G8R8 (Linear, R8G8B8) |  |

## Normal Map Generation Guide

This section will explain how to generate your `world_normal.bmp` file from your `heightmap.bmp` file.

### Gimp Normal Map Generation

This requires GIMP 2.10 or later.

1. Start by opening your `heightmap.bmp` file in Gimp
2. Change the image mode from "Grayscale" to "RGB"
  1. In the top bar, click "Image" -&gt; "Mode" -&gt; "RGB"
3. Apply the "Normal Map" filter
  1. In the top bar, click "Filter" -&gt; "Generic" -&gt; "Normal Map"
  2. Check the "Flip Y" checkbox
  3. Adjust "Scale" as desired
  4. Click "OK" to apply the filter
4. Scale the image by half
  1. In the top bar, click "Image" -&gt; "Scale Image..."
  2. Set both the "Width" and "Height" values to half of the defined width and height values for your map
    - Having the proportions linked (connected chain symbol) means you only need to alter one of the values, not both
    - To quickly scale your dimensions in half, simply add `/2` to the end of one of your dimension values and press ENTER
  3. Set "Interpolation" to "Cubic"
  4. Press "Scale" to perform the scaling operation
5. Export the image as `world_normal.bmp`
  1. In the top bar, click "Image" -&gt; "Export As..."
  2. Change the name from `heightmap.bmp` to `world_normal.bmp`. **This step is important!** If you forget, you may end up overwriting your `heightmap.bmp` file!
  3. Press "Export" to begin the export
  4. Check the "Advanced Options" -&gt; "24 bits R8 G8 B8" option
  5. Press "Export" to export the image

And you're done!

## Miscellaneous

### Notes on working with indexed images

Some notes on working with Indexed BMP images. These images are `rivers.bmp`, `terrain.bmp`, and `trees.bmp`. `provinces.bmp` is technically not an indexed image, but these same principles can be applied to it as well.

- It's rarely a good idea to create your own indexed images from scratch. Even if you are creating map files for a brand new map, you should create these files by copying from vanilla, then resizing and drawing your map as desired. The reason is that by copying, your image will contain a ready-made colour map built in and ready to go. If you don't do this, you would have to go through the tedious process of manually setting up the colour map of the image.
- Avoid tools and features that introduce "softness" into the image, since these can introduce extra, undesired colours when each pixels colour has a specific meaning.
  - When scaling any portion of an indexed BMP image (or the whole image), you must not use any interpolation in order to avoid introducing interpolated colours.
  - It's important to only use hard-edged tools while editing indexed BMP images (e.g., pencil, bucket fill, line tool). Soft tools like the Paintbrush or the Airbrush can also introduce interpolated colours.
  - You must also only use hard selection, rather than "feathered" or "softened" selections as these too can introduce interpolated colours into the image.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
| --- | --- |

| Map | [Map](map-modding.md) • Map Modding Quick Reference • [Random New World](random-new-world-modding.md) • [Trade nodes](trade-node-modding.md) |
| --- | --- |

| Graphics | [3D Models](../assets/model-modding.md) • [Interface](../assets/interface-modding.md) • [Graphical Assets](../assets/graphical-asset-modding.md) • [Fonts](../assets/font-modding.md) • [Unit models](../assets/unit-models.md) |
| --- | --- |

| Audio | [Music](../assets/music-modding.md) • [Sound](../assets/sound-modding.md) |
| --- | --- |

| Other | [Console commands](../meta/console-commands.md) • [Checksum](../meta/checksum.md) • [Mod structure](../meta/mod-structure.md) • [Troubleshooting](../meta/mod-troubleshooting.md) • [Run files](../scripting/run-files.md) |
| --- | --- |

| Tools | Clausewitz Scenario Editor • EU4 Mod Editing Tool • JoroDox mod making tool • The Validator |
| --- | --- |

| Guides | [Adding a province](province-modding.md) • Map Modding Quick Reference • [Save-game editing](../meta/save-game-editing.md) • [Scripting Tutorial](../scripting/scripting-tutorial.md) |
| --- | --- |
