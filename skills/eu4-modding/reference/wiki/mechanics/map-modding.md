---
title: Map modding
source: https://eu4.paradoxwikis.com/Map_modding
category: mechanics
description: "Explains the image and text files, such as provinces.bmp, used to define the game map."
---

# Map modding

The **map** relies on different image and text files to generate different effects and properties of the map.

For a guide on working with the images that make up the map, visit the [Map Modding Quick Reference](map-modding-quick-reference.md).

## Province map

**provinces.bmp** controls the shape of the provinces. Works in conjunction with the **definition.csv**. All provinces must have a unique red-green-blue (RGB) color combination. Note that setting any pixel in this file as completely black (0,0,0) or completely white (255,255,255) will crash the game.

The **provinces.bmp** file should be in RGB mode and saved as a 24-bit bitmap image file (.BMP)

## Terrain map

**terrain.bmp** controls the terrain assignment and textures. Works in conjunction with the **terrain.txt**.

The **terrain.bmp** file should be in Indexed mode and saved as a 8-bit bitmap image file (.BMP). Ensure the color table remains, and is ordered the same as the base version.

## Tree map

**IMPORTANT**: You must have at least a small amount of one tree type painted on the tree map for the game to load.

**trees.bmp** controls the tree placement on the map. Works in conjunction with the **terrain.txt**. The resolution of the **trees.bmp** file affects the density of trees placed.

The **trees.bmp** file should be in Indexed mode and saved as a 8-bit bitmap image file (.BMP). Ensure the color table remains, and is ordered the same as the base version.

## River map

**IMPORTANT**: Please place at least one river on the rivers map for the game to load.

**rivers.bmp** controls the river placement on the map. Rivers must always be 1 pixel thick.

The **rivers.bmp** file should be in Indexed mode and saved as a 8-bit bitmap image file (.BMP). Ensure the color table remains, and is ordered the same as the base version.

The following colors are used in the **rivers.bmp**:

- Green: (0, 255, 0) - The source of a river.
- Red: (255, 0, 0) - Flow-in source. Used to join multiple 'source' paths into one river. Note that a flow-in source does not need a green source pixel.
- Yellow: (255, 252, 0 ) - Flow-out source. Used to branch outwards from one river.
- Blue: (0, 225, 255) - River with narrowest texture.
- Blue: (0, 200, 255) - River with narrow texture.
- Blue: (0, 100, 255) - River with wide texture.
- Blue: (0, 0, 200) - River with widest texture.

It is possible to use more colors than in the base game's **rivers.bmp**, the further into the color table they are the thicker they will be.

## Height map

**heightmap.bmp** determines the 3D mesh of the map. *( 0, 0, 0 )* is the lowest point, with *(255, 255, 255)* being the highest. The sea level is set at *(94, 94, 94)*, so any values below that will be submerged.

Make the transitions between heights smooth, otherwise you will create noticeable jagged edges.

The **heightmap.bmp** file should be in Greyscale mode and saved as a 8-bit bitmap image file (.BMP).

## Normal map

**world_normal.bmp** determines the 3D bump map. This is required to correctly add shadow to the height map.

They are half the dimensions of the **heightmap.bmp**.

Normal maps can be created with Nvidia's texture tools from the **heightmap.bmp**, or by using Filter &gt; 3D &gt; Generate Normal Map in Photoshop CC. Here is a detailed guide to [generating normal maps with Gimp](map-modding-quick-reference.md).

## Color maps

The color maps: **colormap_autumn.dds**, **colormap_spring.dds**, **colormap_summer.dds** and **colormap_winter.dds** are applied on top of the terrain textures during their respective seasons.

The **colormap_x.dds** files should be in RGB mode and saved in the .DDS format, using the 8.8.8.8 ARGB 32 bpp profile (RGBA8 in Gimp 2.8) with no mipmaps.

As of 1.35, saving the DDS files as 8.8.8.8 doesn't work, and the colormaps aren't loaded. Saving the files as DXT1 (BC1 RGB 4bpp in Photoshop) works, and this is the file format that the vanilla EU colormap files are currently in.

## Water map

**colormap_water.dds** controls the color tint applied to water.

The **colormap_water.dds** files should be in RGB mode and saved in the .DDS format, using the 8.8.8.8 ARGB 32 bpp profile (RGBA8 in Gimp 2.8) with no mipmaps.

## Reflection map

**reflection.dds** controls the reflection in the water.

The **reflection.dds** file should saved in the .DDS format, using DXT5 with mipmaps (similar to the terrain atlas). It is rendered upside down with the most impactful section being the top square.

## default.map

The *default.map* is an important text file that defines several aspects of the map's gameplay function.

A basic version looks like this:

```
width = 5632
height = 2048
max_provinces = 4348

sea_starts = { }
only_used_for_random = { }
lakes = { }
force_coastal = { }

definitions = "definition.csv"
provinces = "provinces.bmp"
positions = "positions.txt"
terrain = "terrain.bmp"
rivers = "rivers.bmp"
terrain_definition = "terrain.txt"
heightmap = "heightmap.bmp"
tree_definition = "trees.bmp"
continent = "continent.txt"
adjacencies = "adjacencies.csv"
climate = "climate.txt"
region = "region.txt"
superregion = "superregion.txt"
area = "area.txt"
provincegroup = "provincegroup.txt"
ambient_object = "ambient_object.txt"
seasons = "seasons.txt"
trade_winds = "trade_winds.txt"

tree = { 3 4 7 10 }
```

**width** and **height** are what control the map resolution. The game reads these values and then expects the image files to match.

The following files should match the defined resolution:

- heightmap.bmp
- provinces.bmp
- rivers.bmp
- terrain.bmp

The following files should be half the defined resolution:

- world_normal.bmp
- colormap_autumn.dds
- colormap_spring.dds
- colormap_summer.dds
- colormap_winter.dds
- colormap_water.dds

It is possible to change the map resolution, although the height and width must be a multiple of 256.

**max_provinces** is the number of provinces on the map ( should match the number of colors painted on the map) plus 1. Exceeding this value is fine (you just get a lot of error.log spam), but having the max below your actual max will cause a crash to desktop during loading. There can not be more than 32.768 provinces, otherwise EU4 will crash. **IMPORTANT**: if using a custom map size the max_provinces number may need to be set much higher than normal. If your custom map keeps crashing you may want to try using the max_provinces number from the main game.

**sea_starts = { }** controls which provinces are sea zones. You must add a province's ID here for the province to be treated as a sea zone.

**only_used_for_random = { }**controls which provinces are used in the Random New World. For the Random New World feature to work, you need include approximately 1000 unused province IDs here. However, you can ignore this if you want, as there is no effect on the normal game if you are not using Random New World.

**lakes = { }** controls which provinces are lakes. These are essentially unusable sea zones that block distance calculations (i.e. coring distance). You must add a province's ID here for the province to be treated as a lake.

**force_coastal = { }** is unused. Presumably it forces provinces to count as coastal provinces, although this is speculation.

**tree = { }** is used to associate certain indexed colors in the `trees.bmp` as trees when used in the automatic terrain assignment.

The other definitions simply point to the relevant files for each map 'feature', i.e. *definitions = "definition.csv"*.

This definition controls the location of a canal river tile on the game map. The coordinates are for the top-left pixel of the canal river tile, and the name is used to search for the canal river tile.

```
canal_definition = {
	name = "panama_canal"
	x = 1490
	y = 948
}
```

For example: *name = "panama_canal"* is linked to *panama_canal_river.bmp*, as the name is appended with *_river.bmp*. This also links the tile to the ambient object in *ambient_object.txt*.

## Adjacencies

**IMPORTANT:** You must have at least one adjacency entry to avoid a game crash.

The adjacencies file is found at /Europa Universalis IV/map/adjacencies.csv. As a comma-separated file, you may open it with Excel or other similar programs, or a text editor. The default encoding is ANSI.

The file controls which provinces non-contiguously connect to other provinces. For example, an island is normally not connected to any other land provinces, as there are sea provinces in the way. The adjacencies file tells the game to connect such provinces, allowing land units to walk between them.

The format is as follows:

```
From;To;Type;Through;start_x;start_y;stop_x;stop_y;Comment
<province id>;<province id>;<type>;<province id>;<map coordinate>;<map coordinate>;<map coordinate>;<map coordinate>;<comment>
```

There are five types of adjacency:

- `sea`
- `land`
- `lake`
- `canal`
- `river`

Each changes the graphical image used to display the adjacency. You can leave the type blank to display no graphic.

The map coordinates are used to adjust the starting and ending point of the graphic displaying the adjacency. For reference, coordinates X0 Y0 are on the bottom-left corner of the map. If no adjustment is needed, use `-1` in place of an actual coordinate.

Let's say you want to connect Skåne (province id: 6) and Sjaelland (province id: 12) together. However, the sea Öresund (province id: 1258) is between them both. You would define an adjacency as follows to do this:

```
6;12;sea;1258;3008;1633;3000;1630;Skåne-Sjaelland
```

There must always be one adjacency besides the standard `-1;-1;;-1;-1;-1;-1;-1;` for the game to work.

## Areas

Every province must belong to an area. If you interact with a province in game and it does not belong to an area, you will experience a crash to desktop.

Areas can contain any number of provinces, although Paradox tends to have 3 to 5 provinces within every land area. This controls the level of development within each area. Sea areas are more lax, as over or under filling them has less of an impact on gameplay.

Areas are formatted as follows:

```
area_name = {
    <province ids>
}
```

The color of the area (seen in the Areas map mode) is random. However, you can manually define an area's color:

```
area_name = {
    color = { <r>, <g>, <b> }
    <province ids>
}
```

The color definition used the default RGB values, which range from 0 to 255 (i.e. not decimal RGB).

## Regions

All areas must be associated with a region. Each region can take any number of areas.

Importantly, the sea regions (i.e. regions containing sea areas) are what define the explorable regions in game via the Exploration missions for fleets.

Regions are formatted as follows:

```
region_name = {
    areas = {
        <areas>
    }
}
```

For Random New World to function correctly, you need to include the following at the top of your *region.txt*, as the game populates it with the randomly generated areas.

```
random_new_world_region = { }
```

## Superregions

Superregions are used to define 'continent' sized regions. Each region can only belong to one superregion.

Sea superregions are used by AI to plan naval bases (it wants at least one fleet in each it has non-home presence if possible).

Superregions are formatted as follows:

```
superregion_name = {
    <regions>
}
```

For Random New World to function correctly, you need to include the following within your `superregion.txt`, as the game populates it with the randomly generated regions.

```
new_world_superregion = { }
```

## Continents

Found in *continent.txt*, continents are used to group large swathes of provinces together as a traditional continent. Continents have unique gameplay effects that superregions don't, which is where they differ.

All provinces must belong to a continent, otherwise you may experience crashes.

For Random New World to function correctly, you need to include the following within your *continent.txt*, as the game populates it with the randomly generated provinces.

```
new_world = { }
```

## Province Groups

Found in *provincegroup.txt*, province groups are similar to areas, although they have no inherent function. Rather, they allow the grouping of provinces, and then the province group name can be used as a scope in effects and triggers.

## Ambient Objects

The *ambient_object.txt* is used to define the cosmetic 3D objects found in the map. This includes the map frame, so don't simply empty the file if you want to remove the other objects.

The format for an ambient object is as follows:

```
# Used once for each graphical asset
type = {
    type = <string>         # Refers to the graphical asset in ambient_object.gfx
    use_animation= <yes/no> # Used set set if an object is animated or not
    scale = <float>         # Sets the scale of the asset. 1.0 is default size.
    time_duration=300.000   # Always set to 300 for animated objects, may be redundant
    
    always_visible = <yes>              # Used to force visibility
    visible_in_all_map_modes = <yes>    # Used to show is non-terrain mapmodes
    
    # Each instances is a separate object
    object = {
        name = <string>                 # Name does not have to be unique
        hidden_on_start = <yes/no>      # Whether the object is hidden (can be revealed with show_ambient_object)
        position = {
            <x>     # Horizontal coordinate
            <z>     # Height coordinate - 0.0 is base
            <y>     # Vertical coordinate
        }
        rotation = {
            <x>     # Horizontal rotation
            <z>     # Height rotation - this is used for most rotations
            <y>     # Vertical rotation
        }
    }
    
}
```

You can use the Nudge tool to place new instances and move objects, but if you want to add a new type, you must add it to the file first, then use the Nudge tool.

The ambient objects for the canals are found here. To link them to the canal definition in *default.map*, you need to make sure they share the same name (i.e. panama_canal).

## Positions

The *positions.txt* is used to define the idle position for units, cities, etc. You need to have these defined for every province, otherwise the game will become unplayable as soldiers disappear into the aether.

The format for a position is as follows:

```
<province id> =
	{
		position= - Dictates the position of the various graphical element a province can have.
		{
			2777.000 1287.000 - The x and y co-ordinates for the City model
			2783.000 1287.000 - The x and y co-ordinates for the standing Unit model
			2777.000 1287.000 - The x and y co-ordinates for the province name Text
			2764.000 1288.000 - The x and y co-ordinates for the province's Port (If the province is not bordering a sea province, the model will not appear)
			2777.000 1287.000 - The x and y co-ordinates for the province's Trade Node model (will not appear if the province is not the main location of a trade node, as defined in 00_tradenodes.txt)
			2783.000 1285.000 - The x and y co-ordinates for the fighting Unit models
			2777.000 1287.000 - The x and y co-ordinates for the Trade Wind icon (not used if the province is not defined in the tradewinds.txt)
		}
		rotation= - Dictates the rotation of each element. The value here is Radians (rad). 2π (6.283) is 360 degrees - 1/2π (1.571) - 90 degrees
		{
			0.000 - City Rotation
			0.000 - Standing Unit Rotation
			0.000 - Text Rotation - When set to 0 the Text will be automatically placed inside the province, according to the province's shape.
			0.785 - Port Rotation
			0.000 - Trade Node model Rotation
			0.000 - Fighting Unit Rotation
			0.000 - Trade Wind icon Rotation
		}
		height= - Dictates the elevation of each element. The value here is is roughly equal to 1 step in the greyscale used for the heightmap.bmp. So -1.00 results in a model one step below the base level (96), whilst 1.00 results in a model one step above.
		{
			0.000 - City Height. This only affects the central city building model, and none of the additional building models in high dev provinces.
			0.000 - Unit Height.
			1.000 - Text Height. Does change the font size of the text, instead of elevation, but will be ignored when the Text Rotation is set to 0.
			0.000 - Port Height.
			0.000 - Trade Node model Height.
			0.000 - Fighting Unit Height.
			0.000 - Trade Wind icon Height.
		}
	}
```

It is best to use the Nudge tool to do this. Activate it by adding `-nudge` to your launch options for Europa Universalis IV. Then in game click the Nudge button in the initial menu. Use the tool, and then save.

The altered *positions.txt* is found at *//Paradox Interactive\Europa Universalis IV\map\positions.txt*. Copy this over your original version in your mod.

You then need to delete the *positions.txt* found at *//Paradox Interactive\Europa Universalis IV\map\*, as it overrides the vanilla/mod versions otherwise.

Nudge Tool keyboard shortcuts:

- 'next' is bound to '1'
- 'prev' is bound to '2'
- Rotation +0.5° is bound to 'q'
- Rotation -0.5° is bound to 'e'
- Rotation +45° is bound to 'r'
- Rotation -45° is bound to 'f'
- Move +0.5 units on the z-axis is bound to 'w'
- Move -0.5 units on the z-axis is bound to 's'
- Move -0.5 units on the x-axis is bound to 'a'
- Move +0.5 units on the x-axis is bound to 'd'
- 'Mapmode' is bound to 't'
- 'Check' is bound to 'space'
- 'Save' is bound to 's'
- Moving selected object to the cursor's position is bound to 'right click'

## Terrain

The *terrain.txt* has multiple functions. It defines what terrain categories there are (i.e. grasslands, forest, etc.) and associates these categories with indexed colors found in *terrain.bmp*. It does the latter for the *trees.bmp* as well.

There is a category for every terrain type in game, as well as various special-case categories, such as *pti* and *ocean*. You can add and remove categories as you wish, although you must make sure all references else where to removed terrains are cleaned up, otherwise you may run into crashes.

The format for a category is as follows:

```
name = {
    color = { <rgb> }           # Defines the RGB color to use for showing the terrain in the simple terrain mapmode (optional)
    
    sound_type = <type>         # Defines the ambient sound definition to use for the terrain. Found in sound/all_sounds.asset
    
    is_water = <yes>            # Defines whether this category is treated as sea
    inland_sea = <yes>          # Defines whether this category is treated as an inland sea
    
    type = <type>               # Defines the gameplay type (i.e. plains, which is used for the Nomad shock bonus)
                                # Types: pti, plains, forest, hills, mountains, jungle, marsh, desert
    
    # Used to explicitly make provinces this terrain category. Overrides automatic algorithm.
    terrain_override = {
        <province ids>
    }
    
    # Terrain-only modifiers
    movement_cost = <float>                     # Multiplier to movement time into/out of province with terrain
    defence = <int>                             # Addition to defence roll in combat in this terrain
    combat_width <float>                        # Multiplier to increase or decrease combat width in this terrain
    nation_designer_cost_multiplier = <float>   # Extra cost multiplier when picked in the Nation Designer
    
    # Province modifiers can be used here as well.
    <province modifiers>
}
```

Each indexed color in the *terrain.bmp* can be associated with a terrain category. This is used in the automatic terrain algorithm, saving you from having to use *terrain_override*.

The format is as follows:

```
terrain = {
    <name>  = {
        type = <terrain category>
        color = {
            <index>
        }
    }
}
```

For trees, rather than terrain categories, it is the terrain names defined in *terrain = { }*. Making the format:

```
tree = {
    <name>  = {
        terrain = <terrain>
        color = {
            <indexes>
        }
    }
}
```

## Terrain Atlas

The terrain textures used for specific terrains are found in *atlas0.dds* and *atlas_normal0.dds*.

The association between the texture and terrain is inferred from the order of the indexed colors within *terrain.bmp*. For example, Grasslands associates itself with color index 0, meaning it will use the first tile in the texture atlas. Hills will use the second tile, etc.

The *atlas0.dds* and *atlas_normal0.dds* must be saved in DXT5 with Mipmaps enabled.

It is possible to increase the size of the texture atlas. In *pdxmap.shader* in /Europa Universalis IV/gfx/FX/, edit the *NUM_TILES* variable to match your new number of rows.

It is possible to increase the size of the texture tiles within the texture atlas. In *pdxmap.shader* in /Europa Universalis IV/gfx/FX/, edit the *TEXELS_PER_TILE* variable to your new size.

## Climate

The *climate.txt* is used to define which provinces belong to the special climate types:

- `tropical`
- `arid`
- `arctic`

These climates apply a modifier *00_static_modifiers.txt* to the province, and are handled differently by the AI.

The *climate.txt* is used to determine which form of winter a province will suffer from is defined here. There are three winter types:

- `mild_winter`
- `normal_winter`
- `severe_winter`

If a province is not defined here, they will experience no winter.

Wastelands: Provinces included in the impassable = { } section of the climate.txt file are wastelands in game.

## Trade winds

The *trade_winds.txt* file is used to set the prevailing winds over certain provinces. This reduces or increases the speed of ships, affecting the speed of exploration.

The format is as follows:

```
<province id> = <rotation>
```

The rotation is represented by an integer, with 0 pointing right, +10 moving counter-clockwise, -10 moving clockwise.

Trade winds can be reloaded ingame by the console command: reloadtradewinds

## Seasons

The *seasons.txt* file is used to define the color adjustments during the four seasons that pass in game. There are four seasons: winter, spring, summer and autumn.

The format for each is as follows:

```
<season> = {
    start_date = <date>      # 00.<month>.<day>, in numeric form, i.e. 00.12.01
    end_date = <date>
    
    # Applies to the northern hemisphere
    hsv_north = { <hsv> }    
    colorbalance_north = { <hsv> }
    
    # Applies to the equator
    hsv_center = { <hsv> }    
    colorbalance_center = { <hsv> }
    
    # Applies to the southern hemisphere
    hsv_south = { <hsv> }    
    colorbalance_south = { <hsv> }
}
```

The color format used is decimal HSV (Hue, Saturation, Value).

The *seasons.txt* file also controls the tree models visual appearance over the year.

## Elevated Lakes

Due to the nature of the heightmap, the water level for the game is set the same everywhere on the map. However, lakes do exist at high altitudes. To create a lake above the water level, you need to use the *lakes/00_lakes.txt* file.

This file allows you to spawn a lake texture via a triangle strip (https://en.wikipedia.org/wiki/Triangle_strip) at a set height.

The easiest way to visualize how this works is this: The triangle strip marks out the general area for the elevated lake, and then the height marks the new waterline within that marked out area. You are not actually drawing the lake with the triangle strips! Your heightmap will define the edges of the lake within the triangle strip, the actual sides and edges buried below the terrain.

The format is as follows:

```
lake = {
	triangle_strip = { 
        <x> <y>     # Vertices, repeat as needed. Decimal values are accepted.
	}
	height = <int>  # Height at which to show the texture (0 is water level)
}
```

The first three vertices need to be defined in clockwise order to form a triangle, any further vertices attach to the previous two vertices to form further triangles. **Example:**

**[Modding](../meta/modding.md)**

| Documentation | [Effects](../scripting/effects.md) • [Triggers](../scripting/triggers.md) • [Modifiers](../scripting/modifier-list.md) • [Scopes](../scripting/scopes.md) • [Variables](../scripting/variables.md) • [Localisation](../scripting/localisation.md) • [Customizable localization](../scripting/customizable-localization.md) • [Run files](../scripting/run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
| --- | --- |

| Scripting | [Scripted function](../scripting/scripted-function-modding.md) • [Advisors](advisor-modding.md) • [Ages](age-modding.md) • [Bookmarks](scenario-modding.md) • [Buildings](building-modding.md) • [Casus belli](casus-belli-modding.md) • [Colonial regions](colonial-regions-modding.md) • [Countries](country-creation.md) • [Culture](culture-modding.md) • [Decisions](decision-modding.md) • [Defines](../scripting/defines.md) • [Diplomatic actions](diplomatic-action-modding.md) • [Disasters](disaster-modding.md) • [Empire of China](empire-of-china-modding.md) • [Estates](estate-modding.md) • [Events](event-modding.md) • [Factions](faction-modding.md) • [Government](government-modding.md) • [Government Mechanics](government-mechanic-modding.md) • [Great projects](great-project-modding.md) • [History](history-modding.md) • [Holy Roman Empire](holy-roman-empire-modding.md) • [Idea groups](idea-group-modding.md) • [Institutions](institutions-modding.md) • [Mercenaries](mercenaries-modding.md) • [Missions](mission-modding.md) • [Modifiers](modifier-modding.md) • [On Actions](../scripting/on-actions.md) • [Parliament](parliament-modding.md) • [Peace treaties](peace-treaty-modding.md) • [Personalities](ruler-personality-modding.md) • [Policies](policy-modding.md) • [Rebel types](rebel-modding.md) • [Religion](religion-modding.md) • [Subject types](subject-type-modding.md) • [Technology](technology-modding.md) • [Trade companies](trade-company-modding.md) • [Trade goods](trade-goods-modding.md) • [Units](unit-modding.md) |
| --- | --- |

| Map | Map • [Map Modding Quick Reference](map-modding-quick-reference.md) • [Random New World](random-new-world-modding.md) • [Trade nodes](trade-node-modding.md) |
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
