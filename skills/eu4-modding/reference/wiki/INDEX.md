# EU4 Modding Wiki — Knowledge Base Index

One file per wiki page, converted from the official wiki. Full tables preserved. See also images/province-id-map.png (full-res province ID map).

## scripting
- [Customizable localization](scripting/customizable-localization.md) — Documents the customizable localization system (added in 1.20) for dynamic bracket commands in localisation text.
- [Defines](scripting/defines.md) — Explains defines.lua constants and toggles that control game balance, AI behavior, and graphical elements.
- [Effects](scripting/effects.md) — Documents effects, the commands used to dynamically change game state within a specific scope.
- [List of Effects, Modifiers, Scopes, Triggers, and Localization Strings (Oh My!) _ Paradox Interactive Forums](scripting/forum-effects-modifiers-scopes-triggers-localization.md) — Community mega-list of effects, modifiers, scopes, triggers and localization strings (forum thread, first post).
- [Localisation](scripting/localisation.md) — Explains the YAML-like localisation file format that maps in-code names to displayed text.
- [Modifier list](scripting/modifier-list.md) — Explains how modifiers work, including additive stacking and additive vs. multiplicative effects.
- [On Actions](scripting/on-actions.md) — Documents On Actions, effects triggered by hardcoded game events such as button presses.
- [Run files](scripting/run-files.md) — Explains run files (effect files), a way to test triggers and effects without restarting the game.
- [Scopes](scripting/scopes.md) — Explains scopes, the context in which triggers and effects operate.
- [Scripted function modding](scripting/scripted-function-modding.md) — Explains scripted functions, which let modders disable hardcoded actions under given conditions.
- [Scripting Tutorial](scripting/scripting-tutorial.md) — EU4 scripting can be intimidating for newcomers, regardless of previous programming experience.
- [Triggers](scripting/triggers.md) — Documents triggers, conditions checked to control when effects execute, and operators like AND/OR/NOT.
- [Variables](scripting/variables.md) — Explains variables, persistent values associated with a country or province.

## mechanics
- [Advisor modding](mechanics/advisor-modding.md) — Explains how to add new advisor types or edit existing ones via common/advisortypes script files.
- [Age modding](mechanics/age-modding.md) — Documents how in-game Ages, which activate rules like Absolutism and Splendor, are defined in common/ages/*.txt.
- [Building modding](mechanics/building-modding.md) — Describes the script format for defining buildings in common/buildings/.
- [Casus belli modding](mechanics/casus-belli-modding.md) — Explains how casus belli are structured and scripted, including prerequisites and triggered-only CBs.
- [Colonial regions modding](mechanics/colonial-regions-modding.md) — Explains how to mod colonial regions defined in common/colonial_regions.
- [Countries](mechanics/countries.md) — Lists all countries in Europa Universalis IV sorted by ID, with starting modifiers and a map overview.
- [Country creation](mechanics/country-creation.md) — Explains how to create new countries via 3-character country tags in common/country_tags.
- [Culture modding](mechanics/culture-modding.md) — Explains how to define cultures and culture groups, including name lists and grouping requirements.
- [Decision modding](mechanics/decision-modding.md) — Explains the required and optional fields for scripting decisions.
- [Diplomatic action modding](mechanics/diplomatic-action-modding.md) — Explains how to modify existing diplomatic actions or add new ones via common/diplomatic_actions.
- [Disaster modding](mechanics/disaster-modding.md) — Explains the disaster system, introduced in patch 1.9, which replaced the old MTTH-event-based national disasters.
- [Empire of China modding](mechanics/empire-of-china-modding.md) — Explains how to script Empire of China Reforms and Decrees in common/imperial_reforms and common/decrees.
- [Estate modding](mechanics/estate-modding.md) — Explains how to define estates, the domestic political factions, in common/estates/*.txt.
- [Event modding](mechanics/event-modding.md) — Explains the required and optional fields for scripting events.
- [Faction modding](mechanics/faction-modding.md) — Explains how to create and edit factions in common/factions.
- [Government mechanic modding](mechanics/government-mechanic-modding.md) — Documents scriptable government mechanics in common/government_mechanics, fully enabled as of version 1.35.
- [Government modding](mechanics/government-modding.md) — Explains how governments and government types are defined in common/governments.
- [Great project modding](mechanics/great-project-modding.md) — Explains how to create Great Projects, special monument buildings that can alter the map.
- [History modding](mechanics/history-modding.md) — Explains how history files define the state of countries and provinces at specific dates.
- [Holy Roman Empire modding](mechanics/holy-roman-empire-modding.md) — Explains the Holy Roman Empire mechanic and the files used to implement it, including how provinces join.
- [Idea group modding](mechanics/idea-group-modding.md) — Explains how to add new idea groups in common/ideas, each requiring 7 ideas plus a bonus.
- [Institutions modding](mechanics/institutions-modding.md) — Explains how institutions are scripted and how to add their interface icon files under gfx/interface/institutions.
- [Map Modding Quick Reference](mechanics/map-modding-quick-reference.md) — This page will serve as a map modding quick reference guide to help modders quickly find the proper image export settings for their image editor of choice.
- [Map modding](mechanics/map-modding.md) — Explains the image and text files, such as provinces.bmp, used to define the game map.
- [Mercenaries modding](mechanics/mercenaries-modding.md) — Explains how mercenary companies are defined in common/mercenary_companies.
- [Mission modding](mechanics/mission-modding.md) — Explains how mission series and individual missions are structured in the missions files.
- [Modifier modding](mechanics/modifier-modding.md) — Explains the different types of modifiers and how static modifiers are scripted.
- [Parliament modding](mechanics/parliament-modding.md) — Explains how Parliament Bribes and Issues are scripted in common/parliament_bribes and common/parliament_issues.
- [Peace treaty modding](mechanics/peace-treaty-modding.md) — Explains how peace treaties are scripted in common/peace_treaties.
- [Policy modding](mechanics/policy-modding.md) — Explains the required and optional fields for scripting policies.
- [Province modding](mechanics/province-modding.md) — Guides creating new provinces on the map using image-editing tools.
- [Random New World modding](mechanics/random-new-world-modding.md) — Explains the Random New World (RNW) generator files in map/random/.
- [Rebel modding](mechanics/rebel-modding.md) — Explains how rebel types are scripted in common/rebel_types/*.txt.
- [Religion modding](mechanics/religion-modding.md) — Explains how to add new religions and religion groups or edit existing ones.
- [Ruler Personality modding](mechanics/ruler-personality-modding.md) — Explains how to add or edit ruler personalities in common/ruler_personalities.
- [Scenario modding](mechanics/scenario-modding.md) — Explains how to add new bookmarks (scenarios) in common/bookmarks.
- [Subject type modding](mechanics/subject-type-modding.md) — Explains how to create new subject types in common/subject_types by copying from a template.
- [Technology modding](mechanics/technology-modding.md) — Explains how technology tables are defined in common/technology.txt and how to add custom ones.
- [Trade company modding](mechanics/trade-company-modding.md) — Explains how to define a trade company in common/trade_companies.
- [Trade goods modding](mechanics/trade-goods-modding.md) — Explains how trade goods are defined in common/tradegoods.
- [Trade node modding](mechanics/trade-node-modding.md) — Explains how trade nodes are defined in common/tradenodes, including the importance of node ordering.
- [Unit modding](mechanics/unit-modding.md) — Explains how land, naval, and other unit types are defined in common/units.

## assets
- [Font modding](assets/font-modding.md) — Explains how to create custom fonts with BMFont for use in the game interface.
- [Graphical asset modding](assets/graphical-asset-modding.md) — Explains how graphical assets are defined in .gfx files and bound to interface .gui elements.
- [Interface modding](assets/interface-modding.md) — Explains the .gui interface file format, covering containers, elements, and custom GUI files.
- [List of event pictures](assets/list-of-event-pictures.md) — Lists event picture files present in the game or a DLC but not yet referenced in a .gfx file.
- [Model modding](assets/model-modding.md) — Explains the 3D model and animation files used for units, buildings, and other graphical objects.
- [Music modding](assets/music-modding.md) — Explains how to add music files (.ogg) to the game and configure them with songs.txt.
- [Sound modding](assets/sound-modding.md) — Explains sound file requirements and how sound entries are defined.
- [Unit models](assets/unit-models.md) — Explains how unit 3D models (sprites) are set up for armies and fleets.

## meta
- [Checksum](meta/checksum.md) — Explains what the EU4 checksum is and how it verifies file integrity and version compatibility between players.
- [Console commands](meta/console-commands.md) — Lists debug console commands that can be entered in the in-game Console Window on non-ironman games.
- [Mod structure](meta/mod-structure.md) — Explains how to set up a mod's directory structure and .mod file.
- [Mod troubleshooting](meta/mod-troubleshooting.md) — Explains how to diagnose fatal and non-fatal errors using the exceptions.log and error.log files.
- [Modding](meta/modding.md) — Portal page linking to all modding-related pages on the wiki.
- [Save-game editing](meta/save-game-editing.md) — Explains how to locate and safely edit EU4 save game files.
