---
title: Console commands
source: https://eu4.paradoxwikis.com/Console_commands
category: meta
description: "Lists debug console commands that can be entered in the in-game Console Window on non-ironman games."
---

# Console commands

: 
: *This page deals with commands used in the console. For the [modding](modding.md) term, see [effects](../scripting/effects.md).*

This page lists the codes which may be input into the Console Window, a special debugging window which may be accessed on non-ironman games by pressing `⇧Shift`+`2`, `Alt`+`2`+`1`, `⇧Shift`+`3`,`§`, `~`, `^`, `°`, `²`, or ``` (key varies based on keyboard layout). Press the up or down arrow keys to traverse through previously executed commands. Press `⇆Tab` after entering the beginning of a command to autocomplete it or display which commands start with the entered sequence. Many codes can be turned off by repeating the command, but sometimes reloading the save or exiting the game is necessary. Adding a | and a filename to the end of a console command, writes the output of the command to the specified file in the game installation folder.

## Commonly used

| Command | Effect |
| --- | --- |
| **cash (Insert Number) [&lt;Country tag&gt; OPTIONAL]** | Extra Money (if not specified, gives 5000) |
| **manpower (Insert Number) [&lt;Country tag&gt; OPTIONAL]** | Extra manpower (in thousands) |
| **sailors (Insert Number) [&lt;Country tag&gt; OPTIONAL]** | Extra sailors |
| **prestige [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL]** | Adds prestige. Gives 5 prestige if no amount is given. |
| **legitimacy [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL]** | Sets the legitimacy of the current ruler |
| **adm [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL]** | Get administrative power points (if not specified, gives 999) |
| **dip [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL]** | Get diplomatic power points (if not specified, gives 999) |
| **mil [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL]** | Get military power points (if not specified, gives 999) |
| **powerpoints [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL]** | Get power in all powers.*<br>Maximizes monarch points if no number specified.* |
| **yesman** | Toggle AI diplomatic responses (**on**: always accept; **off**: normal response) |
| **fow** | Toggles fog of war on/off |
| **ti** | Toggles terra incognita on/off |
| **debug_mode** | Displays province ID, country tag, and border distance when mousing over provinces. |
| **splendor** | ability can be gained. |
| **assimilate [&lt;Province&gt;] [&lt;Tag&gt; OPTIONAL]** | Change ownership, core, set culture and religion. |

## List of commands

| DLC | Command | Description |
| --- | --- | --- |
|  | absolutism [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Adds Absolutism to the player* |
|  | add_backer [&lt;prov id&gt;] | The province becomes a backer of the current issue in the parliament. |
|  | add_baseunrest [&lt;Province ID&gt;] [&lt;Base Unrest&gt;] | *Adds base unrest to a province* |
|  | add_cardinal | Adds 1 new cardinal to a Catholic nation. |
|  | add_cb [&lt;casus belli tag&gt;] [&lt;target country tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | *Add casus belli against target country* |
|  | add_claim [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add claim* |
|  | add_colonist [&lt;Country tag&gt;] | *Adds a colonist to a country.* |
|  | add_consort [&lt;Target Country Tag&gt; OPTIONAL] [&lt;Origin Country Tag&gt; OPTIONAL] | *Adds a consort from a tag* |
|  | add_core [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add core* |
|  | add_devastation [&lt;Province ID&gt;] [&lt;Devastation&gt;] | *Adds devastation to a province* |
|  | add_diplo [&lt;Country tag&gt; OPTIONAL] | *Adds diplomatic enroute* |
|  | add_faction [&lt;factionname&gt;] | *Adds a Faction to your country*<br> Celestial Empire Factions: temples / enuchs / bureaucrats<br> Merchant Republic Factions: mr_aristocrats / mr_traders / mr_guilds<br> Revolutionary Republic Factions: rr_jacobins / rr_royalists / rr_girondists<br> Pirate Republic Factions: pr_buccaneers / pr_smugglers / pr_captains |
|  | add_heir [&lt;Target Country Tag&gt; OPTIONAL] | *Adds an heir (the current heir is immediately killed)* |
|  | add_idea_group [&lt;Idea group key&gt;] [&lt;Country tag&gt; OPTIONAL] | *Adds the specified idea group* |
|  | add_interest [&lt;Country tag&gt;] | *Add specified country tag to your interest* |
|  | add_issue [&lt;issue tag&gt;] | Adds issue to a parliament |
|  | add_liberty_desire [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Add liberty desire to the player* |
|  | add_local_autonomy [&lt;Province ID&gt;] [&lt;Amount&gt;] | *Adds local autonomy to a province* |
|  | add_loyalty [&lt;Target Estate&gt;] [&lt;Amount&gt;] | *Adds loyalty to target estate*<br>The estates have the following identifier: estate_church estate_nobles estate_burghers estate_cossacks estate_nomadic_tribes estate_dhimmi estate_brahmins estate_maratha estate_vaisyas estate_jains estate_rajput estate_janissaries estate_eunuchs estate_qizilbash estate_ghulams |
|  | add_missionary [&lt;Country tag&gt;] | Sets missionary count to 1 |
|  | add_monarch [&lt;Target Country Tag&gt; OPTIONAL] | *Adds a monarch to a tag* |
|  | add_natives [&lt;ProvinceID&gt;] [&lt;Amount&gt;] | *Add natives to given province* (100× [&lt;Amount&gt;]) |
|  | add_opinion [&lt;Actor Country tag&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Add opinion to/from a tag* |
|  | add_pa [&lt;Country tag&gt;] | *Add patriarch authority to tag* |
|  | add_permanent_claim [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add permanent claim* |
|  | add_pi [&lt;Country tag&gt;] | *Add papal influence to tag* |
|  | add_prosperity [&lt;Province ID&gt;] [&lt;Prosperity&gt;] | Adds prosperity to a province's state |
|  | add_republican_tradition [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get republican tradition* |
| Emperor | add_to_curia_treasury [&lt;money&gt;] | *Add money to the Curia Treasury* |
|  | add_trait [&lt;personality tag&gt;, &lt;heir&gt; OPTIONAL, &lt;consort&gt; OPTIONAL] | *Add ruler personality* |
|  | add_unrest [&lt;CID Type&gt;] [&lt;CID Index&gt;] [&lt;Unrest&gt;] | *Adds unrest to a faction* |
|  | adm [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get administrative power* (default value: 999) |
|  | admiral [&lt;fire&gt;] [&lt;shock&gt;] [&lt;maneuver&gt;] [&lt;siege&gt;] [&lt;Country tag&gt; OPTIONAL] | *Create an admiral* |
|  | age [X] | Sets the age of the game: 0 is Age of Discovery,1 is Age of Reformation, 2 is Age of Absolutism and 3 is Age of Revolutions |
|  | age_consort [&lt;age&gt; &lt;Country tag&gt; OPTIONAL] | *Set consorts age* |
|  | age_heir [&lt;age&gt; &lt;Country tag&gt; OPTIONAL] | *Set heirs age* |
|  | age_ruler [&lt;age&gt; &lt;Country tag&gt; OPTIONAL] | *Set rulers age* |
|  | ai(ai) [&lt;Target Country Tag&gt;] | *Enables/Disables AI for all nations or a specific tag* |
|  | ai_army_tick [&lt;Country tag&gt; OPTIONAL] [&lt;File name for logging&gt; OPTIONAL] | *Makes ai reevaluate all army movements* |
|  | ai_budget [&lt;tag&gt; OPTIONAL] | prints AI budgeting information. Note: the commands always prints the information for the current country. The optional tag argument doesn't work. |
|  | ai_minister [&lt;0 = army, 1 = diplomacy, 2 = trade&gt;] | *Enables/Disables specific AI ministers* |
|  | ai_plan_regions [&lt;Country tag&gt; OPTIONAL] | *Makes ai reevaluate all region assignments* |
|  | ai_recalc_strategy [&lt;Country&gt; OPTIONAL] | *Recalculates AI strategy immediately* |
|  | aiinvalid | *Print invalid AI command counts* to ai.log |
|  | aiview | *Toggles additional AI info* |
|  | annex [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | Annex the specified tag without adding cores |
|  | annex_all | Annex all countries in the world as the current tag |
| Cradle of Civilization.png | army_drill [&lt;AMOUNT [0.0, 100.0]&gt;] [&lt;Country tag&gt; OPTIONAL] | *Sets drill for all your subunits* |
| Cradle of Civilization.png | army_professionalism [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | Sets army professionalism for the target country (default value: 100) |
|  | army_tradition [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | Adds army tradition to the target country (default value: 50) |
|  | assert [] | *Asserts trigger (otherwise causes test failure)* |
|  | assimilate [&lt;Province&gt;] [&lt;Tag&gt; OPTIONAL] | *Change ownership, core, set culture and religion* |
| El Dorado.png | authority [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add to a country's authority* (Inti religion) |
|  | autosave | *Triggers an autosave* |
|  | balance | Balance data dumped to game.log, with regions (development, number of provinces) and countries (tax, manpower, development, number of forts). |
|  | bearhaslanded [&lt;Province ID&gt; OPTIONAL] | *An unwise command to use*<br>Spawns Jan Mayen |
|  | bird_mana [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get diplomatic power* (default value: 999) |
| Wealth of Nations.png | canals | *Debug canals on map* |
|  | cash [&lt;Amount&gt; OPTIONAL] [&lt;Target Country tag&gt; OPTIONAL] | Adds ducats to the treasury. Default is 5000 ducats. |
|  | center_of_trade(cot) [CoT Level] [&lt;Province ID&gt;] | *Create or upgrade/downgrade a center of trade* |
|  | change_culture_court [&lt;ruler/heir/consort/admadv/dipadv/miladv&gt;] [&lt;Culture&gt;] | *Changes the culture of a court member* |
|  | change_religion [&lt;province ID&gt;/&lt;Target Country tag&gt;] [&lt;religion&gt;] | Change religion of a province or country. If no province id or tag is specified, the state religion of the current country is changed. If only a province id is specified the religion of the province is changed to the state religion of the current country<br>The religions have the following identifier: Catholic: catholic Protestant: protestant Hussite: hussite Reformed: reformed Anglican: anglican Orthodox: orthodox Coptic: coptic Sunni: sunni Shia: shiite Ibadi: ibadi Theravada: buddhism Vajrayana: vajrayana Mahayana: mahayana Confucian: confucianism Shinto: shinto Hindu: hinduism Sikh: sikhism Animist: animism Fetishist: shamanism Totemist: totemism Inti: inti Nahuatl: nahuatl Mayan: mesoamerican_religion Norse: norse_pagan_reformed Tengri: tengri_pagan_reformed Jewish: jewish Zoroastrian: zoroastrian Alcheringa: dreamtime ExpandAdditional religions in converted CK2 games: Nestorian: nestorian Fraticelli: fraticelli Cathar: cathar Messalian: messalian Waldensian: waldensian Lollard: lollard Monophysite: monophysite Bogomilist: bogomilist Monothelite: monothelite Iconoclast: iconoclast Paulician: paulician Zikri: zikri Yazidi: yazidi Kharijite: kharijite Druze: druze Hurufi: hurufi Mazdaki: mazdaki Manichean: manichean Samaritan: samaritan_faith Karaite: karaite_faith Jainism: jain Romuva: baltic_pagan_reformed Hellenic: hellenic_pagan Slavic: slavic_pagan_reformed Suomenusko: finnish_pagan_reformed Zunist: zun_pagan_reformed Bön: bon |
|  | change_religion_court [&lt;ruler/heir/consort/admadv/dipadv/miladv&gt;] [&lt;Religion&gt;] | *Changes the religion of a court member* |
|  | check_save | *Check save and load persistence* |
| Rule Britannia.pngEmperor | church_power [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Adds church power to the player* (Protestant, Anglican, Hussite and Jewish religion) |
|  | clear | *Clears the console* |
|  | clearae [&lt;Against Country Tag&gt;, &lt;By Country Tag (empty for all)&gt;] | *Clears Aggressive Expansion* |
|  | clearreforms [Target tag &lt;optional&gt;] | *Removes all government reforms* |
|  | clr_consort_flag [&lt;Tag&gt;] [&lt;Flag&gt;] | Clears a flag from a consort |
|  | clr_country_flag [&lt;Flag&gt;] | *Clears a country flag* |
|  | clr_flag [&lt;Flag&gt;] | *Clears a global flag* |
|  | clr_prov_flag [&lt;Flag&gt;] [&lt;Province&gt;] | *Clears a flag from a province* |
|  | collision(debug_collision) | *Toggles debug display of normals/bounding boxes/collision* |
|  | colonize [&lt;province ID/colonial region&gt;] | Colonizes and cores an unsettled province (and gets some prestige). The province retains its original culture and religion.<br>Note: Works also for settled provinces and keeps any previous owner's core. Also works for entire colonial regions at once, as listed in 00_colonial_regions.txt: colonial_alaska colonial_australia colonial_brazil colonial_california colonial_canada colonial_colombia colonial_eastern_america colonial_la_plata colonial_louisiana colonial_mexico colonial_peru colonial_the_carribean |
|  | combat_dice [number] | Fixes combat dice to a number you specify. -1 gives random dicerolls like normal |
|  | combatsound | *How often does the combat view give a random sound? 0-50* |
|  | control(controll) [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Change controller* |
|  | corrupt [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | Sets the corruption of the country to said amount |
|  | country_modifier [&lt;country tag&gt;] [&lt;Modifier type&gt;] | *Show country modifier values* |
|  | CrashReporter.DeleteCrashData [&lt;days&gt;] | *Delete local crash dumps older than X days* |
|  | CrashReporter.SimulateCrash | *Simulates a crash (resulting in the game exiting)* |
|  | CrashReporter.UploadCrash | *Upload the latest crash dump* |
|  | create_march [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | The specified tag becomes a march (of the actor country) |
|  | crownland [&lt;Amount&gt;] [&lt;Target Country Tag&gt;] | Changes crownland to a specified country, otherwise to a player's |
|  | ct | *Puts timer info in clipboard* |
|  | culture [&lt;Province ID&gt;] | *Changes culture on a province to your primary culture* |
|  | cv | *Prints the game version, and copies to clipboard* |
|  | date [date in format yyyy.mm.dd] | *Changes current date* |
|  | debug_achievements | *Enables popups for achievements to debug them*. When this command is used, it activates the ingame achievement list and makes its icon look like an ironman game. The list will show all achievements for which the starting conditions were fulfilled at the moment when the command was used(this differs from the behavior in an ironman game which only checks the conditions at the start of the campaign). |
|  | debug_achievements_clear | *Clear all achievements and user stats*. **Warning:** Do not use this command, because it removes all the earned achievements from steam account (and other stores) |
|  | debug_budgetall [&lt;tag&gt;] | *Will log income and expenditure for all countries. This will result in large files and a slower game !* |
|  | debug_budgettag [&lt;tag&gt;] | *Will log income and expenditure for a tag* |
|  | debug_crownland [&lt;tag&gt;] | *Will log the change in crownland for a tag* |
|  | debug_info | *Toggles Debug info* |
|  | debug_mode | *Makes some debug features available*. Displays province ID, country tag, and border distance when mousing over provinces. Also shows event ids and AI weight in the tooltip for event options. |
|  | debug_nogui | *Toggles GUI on/off* |
|  | debug_reload_areas | *Reload map areas* |
|  | debug_reload_regions | *Reload map regions* |
|  | declare_war [&lt;attacker tag&gt;] [&lt;defender tag&gt;] [&lt;call willing allies&gt;] | *Declares war between two nations (no CB)* |
|  | delete_wars [&lt;Country tag&gt; OPTIONAL] | *Delete wars without removing truces* |
|  | devotion [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Set the devotion of a theocracy* |
|  | die(kill) [&lt;Target Country Tag&gt; OPTIONAL] | The ruler (of the target) is killed. |
|  | dip [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get diplomatic power* (default value: 999) |
|  | diplocount | *Prints out global diploaction statistics* to game.log |
|  | diplomacy_info | *Print summary information about currently active diplomatic relations.* to console |
|  | disaster [disaster_key] | *Adds 100 progress to a disaster* |
|  | discover [&lt;Province ID&gt;] or [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | *Discover province or capital of target tag* |
| El Dorado.png | doom [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add to a country's doom* (Nahuatl religion) |
|  | echo [Echo] | *Echoes the arguments in the console (also useful for commenting script files)* |
|  | economy [] | *Prints out global economy statistics* to game.log |
|  | embrace [&lt;Province ID&gt;] [&lt;institution name&gt; optional] | *Embraces an institution in a province. If left blank, all institutions will be embraced.*<br>The institution has the following identifier: Feudalism: feudalism Renaissance: renaissance Colonialism: new_world_i Printing Press: printing_press Global Trade: global_trade Manufactories: manufactories Enlightenment: enlightenment Industrialization: industrialization |
|  | enable_all_commands [] | Seems to have no effect in the release version of the game. It just prints *Not Successful* |
|  | enable_game_controller | *Enables/disables support for game controller* |
|  | epicfail [&lt;Target Country Tag&gt; OPTIONAL] | *Makes all spies of target country fail* |
|  | estate_agenda [&lt;name&gt;] | *Start a estate agenda* |
|  | event [event id] [&lt;Target Country Tag&gt; OPTIONAL] [&lt;Option id&gt; OPTIONAL] | *Executes an event* |
|  | exhaust [&lt;Amount&gt;] [&lt;Country tag&gt; OPTIONAL] | *Alter your war exhaustion* |
|  | fast_colonize | Toggles the fast colonize cheat (affects AI as well) |
|  | fast_diplo | *Ignore the date check for enroute diplomats* |
| The Cossacks.png | favors [&lt;Target Country tag&gt;] [&lt;Amount&gt;] | *Adds favors with target country* |
| Conquest of Paradise.png | federation_cohesion [&lt;Amount&gt;] | *Will change federation cohesion by given value* (Native Council federations) |
| Wealth of Nations.png | fervor [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Adds fervor to the player* (Reformed religion) |
|  | findcommands [&lt;Search string&gt;] | *Finds console commands* |
|  | flagship_galley [&lt;Ship Name&gt;] [&lt;Ability 1&gt;] [&lt;Ability 2&gt;] [&lt;Ability 3&gt;] | Creates a galley as flagship. Abilities are: Captain's Log: captains_log Command Aftercastle: command_aftercastle Dutch Courage: dutch_courage Flag Officers: flag_officers Flagship: base_flagship_modification Hull Sheathing: hull_sheating Improved Crow's Nest: improved_crows_nest Integrated Marines: integrated_marines Mass Load Cannons: mass_load_cannons Mortars: mortars Portuguese Bombardier: portuguese_bombardier Portuguese Fusiliers: portuguese_corps_of_fusiliers Portuguese Navigators: portuguese_navigators Portuguese Trade Route Map: portuguese_trade_route_map Scandinavian Flag Officers: scandinavian_flag_officers Spanish Grand Armada: spanish_grand_armada Spanish Mass Load Cannons: spanish_mass_load_cannons Spanish Treasury Convoy: spanish_treasure_fleet Spare Jolly Roger: spare_jolly_roger Standardized Signal Book: standardized_signal_book Trade Route Map: trade_route_map |
|  | flagship_heavy [&lt;Ship Name&gt;] [&lt;Ability 1&gt;] [&lt;Ability 2&gt;] [&lt;Ability 3&gt;] | Creates a heavy ship as flagship. See flagship_galley for a list of abilities. |
|  | flagship_light [&lt;Ship Name&gt;] [&lt;Ability 1&gt;] [&lt;Ability 2&gt;] [&lt;Ability 3&gt;] | Creates a light ship as flagship. See flagship_galley for a list of abilities. |
|  | form_union [&lt;Country tag&gt;] [&lt;Country tag&gt; OPTIONAL] | *Forms Union with target with Junior and Senior order* |
|  | fow (debug_fow) [&lt;Province ID&gt; OPTIONAL] | *Turns off fog of war in a province or in general* |
|  | frenzy | *Force enable Great Power frenzy!!!* |
|  | frenzy_off | *Force disable Great Power frenzy!!!* |
|  | fullscreen | *Toggles fullscreen* |
|  | gamespeed(speed) [(0-5)] | *Set the current game speed, pausing the game at speed 0* |
| Leviathan.png | great_project [&lt;great project tag&gt;] | Create or destroy a great project |
|  | god | *godmode on/off*. One effect is that a battle is automatically won after the first day |
| Mandate of Heaven.png | golden_age [&lt;Country tag&gt;] | *Starts a golden age in that country* |
|  | guibounds | Allows debugging UI elements |
| Third Rome.pngCradle of Civilization.png | government_power [&lt;Amount&gt; OPTIONAL] | Grants full government ability points or specified amount.<br>Works for Russian government types added in Third Rome (e.g. Principality/Tsardom) as well as governments added/updated in Cradle of Civilization (e.g. Mamluk) |
| Mandate of Heaven.png | harmonization [&lt;AMOUNT [0, 100]&gt;] [&lt;Country tag&gt; OPTIONAL] | *Sets to country's Harmonization progress* (Confucian religion) |
| Mandate of Heaven.png | harmony [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Add to a country's Harmony* (Confucian religion) |
|  | heir_history [] | *Prints out heir history* |
|  | help [command name] | *Print out all console commands or a specific command description* |
|  | helphelp | Displays “No help for you!” in the command box |
|  | helplog | Print out all console commands to game.log file |
|  | highlight_islands [&lt;threshold&gt;] | Highlights provinces that would trigger the Province is on an island condition if SIZE_LIMIT_FOR_ISLANDS in defines.lua would be set to the specified threshold |
| The Cossacks.png | horde_unity [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Set the unity of a horde* |
|  | ideadump | *Dump all countries that have generic national ideas* to game.log |
|  | imperial_authority [&lt;Amount&gt;] [&lt;Country tag&gt; OPTIONAL] | Increases the imperial authority of the emperor. (Default is 6) |
| Emperor | imperial_incident [&lt;name&gt;] | *Start an imperial incident* |
| Mandate of Heaven.png | incident [&lt;IncidentTag&gt;, &lt;CountryTag&gt; OPTIONAL] | *Trigger an incident for a country.* (Shinto religion) |
|  | infinite_combat | Combat doesn't cause damage anymore |
|  | inflation [&lt;Amount&gt;] [&lt;Country tag&gt; OPTIONAL] | Changes inflation of the country |
| Rule Britannia.png | innovativeness [&lt;Amount&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Add Innovativeness* (Default is 100) |
|  | institution [&lt;Province ID&gt;] [&lt;institution tag&gt;] [&lt;Amount&gt; OPTIONAL] | *Add institution embracement to a province.* (Default is 100) <br>The institution has the following identifier: Feudalism: feudalism Renaissance: renaissance Colonialism: new_world_i Printing Press: printing_press Global Trade: global_trade Manufactories: manufactories Enlightenment: enlightenment Industrialization: industrialization |
| Dharma.png | insult [Sender Country tag] [Receiver Country tag] [Insult Index/Key] | Sends a scornful insult from sender to receiver |
|  | integrate [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | Integrates the specified tag into actor's country (adds cores) |
|  | invasion_target [&lt;Province ID&gt;] | *Force sets AI invasion target to province* |
| Dharma.png | invest [Investment Key] [Province ID] | *Toggles a Trade Company Investment defined by investment key in Trade Company defined by Province ID* |
|  | isolationism [level] | *Set your isolation level* (Shinto religion) |
|  | karma [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Adds karma to the player* (Buddhist religions) |
|  | kill_advisors [&lt;Country tag&gt;] | *Kills all advisors in the court and from the pool* |
|  | kill_cardinal [&lt;Countrytag&gt; OPTIONAL] | Kills first cardinal in the list |
|  | kill_consort [&lt;Target Country Tag&gt; OPTIONAL] | *Kills your consort* |
|  | kill_heir [&lt;Target Country Tag&gt; OPTIONAL] | *Kills the heir of a tag* |
|  | kill_leader | *Kill a random leader with given death cause* |
|  | landing_page [&lt;dlc_key&gt;] | *Show Red Queen dlc landing page*. The DLC keys can be found in the file name section of the DLC page. |
|  | leader [&lt;fire&gt;] [&lt;shock&gt;] [&lt;maneuver&gt;] [&lt;siege&gt;] [&lt;Country tag&gt; OPTIONAL] | Creates a general with the given values |
|  | leak | *Leaks memory* |
|  | leak_gpu [Chunk size (bytes)] [Number of Chunks] | *Leaks GPU memory* |
|  | legitimacy [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Set the legitimacy of the ruler* |
|  | low_memory | *Simulates a low memory alert and tries to reduce memory usage* |
|  | lucky [&lt;Country tag&gt; OPTIONAL] | Toggles lucky nation status |
|  | make_subject [&lt;Tag&gt;] [&lt;Overlord tag&gt; OPTIONAL] [&lt;Subject type&gt;] | *Make country a subject* Subject &lt;Subject Type&gt; Vassal vassal March march Daimyo daimyo_vassal Junior Partner personal_union Client State client_vassal Client State March client_march Colony colony Tributary State tributary_state Default default Dummy dummy |
| Mandate of Heaven.png | mandate [&lt;Amount&gt;] | Changes mandate of the Emperor of China (to maximum without value) |
|  | manpower [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | Adds manpower to pool (1000× [&lt;Amount&gt;]) (default 50) |
|  | map_random [&lt;seed=-1&gt;] [&lt;restore&gt;] [&lt;nosmooth&gt;] [&lt;nosmoothcoasts&gt;] [&lt;topology&gt;] [&lt;terrain&gt;] [&lt;colormap&gt;] [&lt;minimap&gt;] [&lt;rivers&gt;] [&lt;trees&gt;] | *Randomize new world part of map (heightmap, terrain, ...)* |
|  | map_vertextextures | *Toggle map rendering with vertex textures* |
|  | mapmode [Mapmode type] | *Change map mode.* Some special mapmodes are: mapmode type description aieval Seems to be an alias for *armyeval* aihre Toggles an AI mapmode allowing the player to see the logistics behind whether or not the AI will join the HRE airegion aithreateval armyeval buildingeval shows which buildings the AI would build in a province. Selecting a building in the macrobuilder shows the scores for that building controllerarea ownerarea pathfind pathfinding information for the previously selected army towards the currently selected province province_flags the tooltip shows otherwise hidden province flags and the date on which they were set winterpower the tooltip shows a value for the winter |
|  | memory | *Prints out the used memory* |
| Mandate of Heaven.png | meritocracy [&lt;AMOUNT&gt;] [&lt;Country tag&gt; OPTIONAL] | *Set the meritocracy of the Chinese Emperor* |
|  | mil [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get military power* (default value: 999) |
|  | mission [Mission identifier] | *Toggles mission completion* |
|  | mission_tree [&lt;true/false&gt;] [&lt;Tag&gt;] | *Toggles mission tree completion* |
|  | modifiers_debug | *Show all modifiers and icons in country modifier view* |
|  | morehumans(humans) [num] | *Adds more humans* |
|  | msg | *Toggles all messages popup* |
|  | native_uprising [&lt;ProvinceID&gt;] | *Create native uprising in given province* |
|  | navy_tradition [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | Adds navy tradition to the specified country |
|  | nextsong | *Changes the currently playing soundtrack* |
|  | nopausetext | *Toggles the pausebanner for nicer screenshots* |
|  | norevolts | *Toggles revolts* |
|  | nowar | *Toggles AI war declarations* |
|  | nudge | *Go to the nudge tool*. **Note:** Since 1.16 it only displays *Nudge console command deprecated, launch game with command line option -nudge instead* on the console. |
|  | observe (spectator) | *Switches to play no country at all, and no longer shows messages or pauses the game* |
|  | observe_mode [] | *Changes to the observe mode* |
|  | on_action [&lt;Identifier&gt;] | *Will run the giver on_action* |
|  | oos | *Make the client go oos* |
|  | own [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Change ownership* |
|  | own_core [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Change ownership + add core* |
|  | paper_mana [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get administrative power* (default value: 999) |
|  | pass_next_reform [&lt;reform key&gt; OPTIONAL] | *Add reforms to empire*. The reform keys are: Call for Reichsreform: reichsreform / emperor_reichsreform Institute Reichsregiment: reichsregiment / emperor_reichsregiment Reform the Hofgericht: hofgericht / emperor_hofgericht Enact Gemeiner Pfennig: gemeinerpfennig / emperor_gemeinerpfennig Ewiger Landfriede: landfriede / emperor_landfriede Proclaim Erbkaisertum: erbkaisertum / emperor_erbkaisertum Revoke The Privilegia: privilegia_de_non_appelando / emperor_privilegia_de_non_appelando Renovatio Imperii: renovatio / emperor_renovatio Absolute Reichsstabilität: emperor_reichsstabilitaet Perpetual Diet: emperor_perpetual_diet Create the Landsknechtswesen: emperor_landsknechtswesen Establish the Reichstag Collegia: emperor_reichstag_collegia Expand the Gemeiner Pfennig: emperor_expand_gemeiner_pfennig Embrace Rechenschaft Measures: emperor_rechenschaft Geteilte Macht: emperor_geteilte_macht Reichskrieg: emperor_reichskrieg Curtail the Imperial Estates: emperor_imperial_estates |
| Emperor | pick_golden_bull [&lt;name&gt;] | *Pick a golden bull* |
|  | piety [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | Adds piety (Muslim religions) (default: +10) |
|  | pirate [&lt;Province ID&gt;] | *Starts a Pirate in a province* |
|  | poll | *Polls valid Events* |
|  | population [&lt;ProvinceID&gt;] [&lt;Amount&gt;] | *Adds population to a province.* (only for colonies) |
|  | popup_pause_all | *Sets all messages to popup and pause* |
|  | power [&lt;stability/tech_table_key/idea_key&gt;] [&lt;Country tag&gt; OPTIONAL] | *Adds the specified idea group* |
|  | powerpoints [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get power in all powers.*<br>Maximizes monarch points if no number specified. |
|  | powerspend [] | *Prints out global powerspend statistics* to game.log |
|  | powerspend_count [] | *Prints out number of times powerspend was executed* to game.log |
|  | prestige [&lt;Amount&gt;] [&lt;Country tag&gt; OPTIONAL] | Changes prestige of the specified country. (default value: +6) |
|  | prices | *Price Info* to game.log |
|  | print_estate_land_share [&lt;estate_type&gt; [ &lt;\|&gt; percent]] | *Prints estates (or crown) land shares* |
|  | print_flags | *Prints global flags* |
|  | print_modifiers(file) | *Print gamestate modifiers to a file*<br>The file will be in `\Documents\Paradox Interactive\Europa Universalis IV\`. |
|  | print_prov_flags [&lt;Prov ID&gt;] | *Prints province flags* |
|  | PrintSynchStuff | *Prints random count and seed* |
|  | province_modifier | *Show province modifier values* |
|  | reform [&lt;Target Province ID&gt;] | *Begin reformation in the specified province ID* |
|  | reform_desire [[&lt;value&gt;]] | *Will add reform desire* |
|  | reformprogress [Points to add] [Target tag &lt;optional&gt;] | *Adds Government reform progress* (default is 500) |
|  | refresh_knowledge [] | *Will recalc bunch of stuff like neighbours, idea rules, etc.* |
|  | refreshknowledgecount [] | *Refresh knowledge perf couner* |
|  | reinitchat [] | *Posts a CChatSyncAllCommand* |
| Cradle of Civilization.png | religious_school [School] [&lt;Target Country tag&gt; OPTIONAL] | *Sets religious school for target country*<br>The religious schools have the following identifier: hanafi_school hanbali_school maliki_school shafii_school ismaili_school jafari_school zaidi_school |
|  | reload [file name] | *Reloads the gui or lua file* |
|  | reload_canals | *Reload the canal bitmaps* |
|  | reload_heightmap | *Reloads the heightmap* |
|  | reload_lakes | *Reloads the lakes* |
|  | reload_map | *Reloads the map* |
|  | reload_provincemap | *Reloads the provincemap* |
|  | reload_straits | *Update strait vertex buffers* |
|  | reload_treemap | *Reloads the treemap* |
|  | reloadfx [Arguments: map/mapname/postfx or *.fx filename] | *Reloads the shader* |
|  | reloadinterface | *Reloads the entire interface* |
|  | reloadloc | *Reloads the localisation* |
|  | reloadtexture [texture file name] | *Reloads the specified texture* |
|  | reloadtradewinds | *Reloads trade winds* |
|  | remove_cb [&lt;casus belli tag&gt;] [&lt;target country tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | *Remove casus belli from target country* |
|  | remove_claim [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Remove claim* |
|  | remove_core [&lt;Province ID&gt;] [&lt;Country tag&gt; OPTIONAL] | *Remove core* |
|  | remove_country [&lt;Target Country Tag&gt;] | *Obliterate a country from the map*. All its provinces become uncolonized. |
|  | remove_defender_faith | *Removes the defender of the Faith for the players religion* |
|  | remove_interest [&lt;Country tag&gt;] | *Removes specified country tag from your interest* |
|  | remove_march [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | Revokes march status of the specified country (with its normal effects) |
|  | remove_rival [&lt;Country tag&gt;] | Removes a rival |
|  | remove_trait [&lt;personality tag&gt;] | *Remove ruler personality* |
|  | rendertype | *Reports what render backend is used* |
|  | repair [&lt;Country tag&gt;] | *Repairs all ships of country* |
|  | reset_economy [] | *Resets global economy statistics* |
| Wealth of Nations.png | reset_god | *Resets personal deity* |
|  | reset_powerspend [] | *Resets global powerspend statistics* |
|  | reshuffle_seat_bribes | *Will reshuffle all the seat bribes* |
|  | revolt [&lt;Province ID&gt;] | *Starts a Revolt in a province* |
|  | revolution_target [&lt;CountryTag&gt;] | *Sets the revolution target* |
|  | rgb(rgb) [&lt;Amount&gt;] | *Prints desired amount of random color values to game.log* |
|  | run [] | *Runs effects in specified file*. <br>Example: `run my_script.txt`<br>By default looks in `\Documents\Paradox Interactive\Europa Universalis IV\` for files. <br>For mods, the game will look in `\Documents\Paradox Interactive\Europa Universalis IV\mod\name_of_mod\`. See [run files](../scripting/run-files.md) for more details. |
|  | run_commands | *Runs the specified file with list of console commands* |
|  | runyear [&lt;year&gt;] [&lt;command filename&gt;] | *Runs command once we reach year* |
|  | sailors [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | Adds sailors (default value: 5000) |
|  | savegame | *Creates an savefile.* |
|  | score | Score data dumped to game.log |
|  | selflearningai | *Enables/Disables Self-Learning AI* |
|  | set_base_manpower [&lt;province id&gt;, &lt;value&gt;] | Sets base manpower of province to value |
|  | set_base_production [&lt;province id&gt;, &lt;value&gt;] | Sets base production of province to value |
|  | set_base_tax [&lt;province id&gt;, &lt;value&gt;] | Sets base tax of province to value |
|  | set_consort_flag [&lt;Tag&gt;] [&lt;Flag&gt;] | Sets a flag for a consort |
|  | set_country_flag [&lt;Flag&gt;] | *Sets a country flag* |
|  | set_flag [&lt;Flag&gt;] | *Sets a global flag* |
|  | set_leader_trait [&lt;personality&gt;] | *Set selected leader's personality trait* |
|  | set_prov_flag [&lt;Flag&gt;] [&lt;Province&gt;] | *Sets a flag for a province* |
|  | setmissionaryprogress [&lt;ProvinceID&gt;] [&lt;Amount&gt;] | *Sets the missionary progress for a province* |
|  | SetRandomCount | *Sets the randomcount to 0 or arg* |
|  | show_ideas [&lt;Country tag&gt;] | National ideas of the specified country dumped to game.log |
|  | siege [&lt;Province ID&gt;] | *Wins the siege in the specified province* |
|  | smoothframelog | *Toggles smooth frame logging* |
|  | spawn [&lt;Province ID&gt;] [&lt;SubUnit Type&gt;] | *Spawns an unit in a province.* For example, "spawn 1 western_medieval_infantry" spawns a Latin Medieval Infantry in Stockholm. See the file names in the common/units folder for a complete list of &lt;SubUnit Type&gt;. |
|  | spawn_all_units [&lt;Animation state&gt;] | *Spawns all units in capital for all existing countries. Requires unit_tester mod under Art/Test Resources enabled.* |
|  | spawnactor [&lt;Actorname&gt;] [&lt;Province ID&gt;] [&lt;Animation&gt; OPTIONAL] | *Spawns an actor with an optional animation* |
|  | spectate(spectate) | *Goes into Spectator mode* |
|  | splendor [&lt;Amount&gt;] [&lt;Target Country tag&gt; OPTIONAL] | *Adds splendor to the player* (Default: 1000) |
| Emperor | spread_revolution [&lt;province ID or tag&gt;] | *Spread the Revolution* |
|  | sprite_pack_debug [&lt;Country Tag&gt; Optional] | *Prints debug data for sprite packs* |
|  | spritelevel [&lt;Sprite level&gt;] | *Sets a forced sprite level. Specify no argument to reset.* |
|  | spynetwork [&lt;Target Country tag&gt;] [&lt;Amount&gt;] | *Adds spy network with target country* |
|  | stability [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | Changes the stability of the specified country (to maximum without value) |
|  | startup_screen | *Creates a new startup screen* |
|  | state [&lt;Province ID&gt;] | *Toggles State for owner of region of province* |
|  | stats | Stats dumped to game.log |
|  | stop [&lt;YYYY.MM.DD&gt;] | *Pauses the game at a specified date* |
|  | surrender | *Surrender* |
|  | sword_mana [&lt;AMOUNT&gt; OPTIONAL] [&lt;Country tag&gt; OPTIONAL] | *Get military power* (default value: 999) |
|  | syntheticdawn [&lt;Target Tag&gt; OPTIONAL] | Specified country changes to Synthetics. This country needs to have more than 10 provinces. Otherwise a random country is selected. |
|  | tag [&lt;Country tag&gt;] | *Switch tag to another country* |
|  | tech [&lt;AMOUNT&gt;] | Gets levels in all technology types |
|  | test [&lt;test ID&gt;] | *Runs a code test* |
|  | test_achievement [&lt;achievement&gt;] | *tests a specific achievement* |
|  | test_neighbour [&lt;Tag&gt;] | *Will tell you if target Tag counts as neighbour to your country* |
|  | testevent [&lt;Event ID&gt;] [&lt;Character ID&gt;] | *Tests an event without triggering it* |
|  | texture_usage | *Prints texture usage* to memory.log |
|  | ti(debug_ti) | *Toggles Terra Incognita on/off* |
|  | time | Displays the current time in the command box. |
|  | timer | *Prints out debug timing info* |
|  | timer_dump | *Dumps debug timing info* to logs |
|  | timer_reset | *Resets debug timing* |
|  | timer_restart | *Restarts (resets and starts) debug timing* |
|  | timer_show | *Shows live timing data* |
|  | timer_start | *Starts debug timing* |
|  | timer_stop | *Stops debug timing* |
|  | touch_test | *Testing touch* |
| Conquest of Paradise.png | tribal_development [&lt;province id&gt;, &lt;value&gt;] | *adds tribal development to the federation* Note: the command always adds 1 adm/dip/mil tribal development to the current country if in a Native Council, province id and value arguments don't work |
| Mandate of Heaven.png | tributary [&lt;Tag&gt;] | *Make country a Tributary State* |
|  | trust [&lt;Target Country tag&gt;] [&lt;Amount&gt;] | *Adds trust with target country* |
|  | update_loc [localization tag] | *Updates the localization tag file* |
|  | validateevents | *Validates all events without triggering it* |
|  | vassalize [&lt;Target Country Tag&gt;] [&lt;Actor Country tag&gt; OPTIONAL] | *Vassalize the specified tag* |
|  | verify_loc | *Verifies the localization keys*<br>Unlocalized keys are written to error.log |
|  | version | *Prints the game version* |
|  | victorycard | *Force enables victory cards in singleplayer* |
|  | window(wnd) [Arguments: open/close] [window gui name] | *Opens or closes the specified window* |
|  | winwars | *Gives max war score in all wars for the country* |
|  | writetestentities | Writes test entities for all countries to local_temp.log |
|  | yesman | *Toggles AI positive responses* (on: always accept; off: normal response) |
| Emperor | zeal [&lt;Amount&gt;] [&lt;Target Country Tag&gt;] | *Adds revolutionary zeal to a country* |
|  | zombie | *Zombie army debug on/off.*<br>On by default, when turned off, armies will be immediately stackwiped on losing a battle instead of doing a shattered retreat. |

## Casus belli IDs

For use with add_cb and remove_cb.

- cb_restore_personal_union – Restoration of Union
- cb_defection – Defected Province
- cb_loan_cancelled – Canceled Loan
- cb_spy_discovered – Discovered Spy
- cb_disloyal_vassal – Disloyal Vassal
- cb_hre_attacked – Imperial Liberation
- cb_insult – Diplomatic Insult
- cb_dishonored_call – Dishonored Call
- cb_vassalize_mission – Subjugation
- cb_fabricated_claims – Obscure Documents
- cb_religious_conformance – Religious Unity
- cb_border_war – Border Friction
- cb_trade_war_triggered – Trade War
- cb_trade_conflict – Trade Conflict
- cb_trade_league_conflict - Trade Conflict
- cb_annex – Annexation War
- cb_change_government – Government Form War
- cb_humiliate – Humiliate
- cb_conquest – Conquest
- cb_core – Reconquest
- cb_independence_war – Independence
- cb_colonial_independance_war – Colonial Independence
- cb_nationalist – Nationalism
- cb_imperial – Imperialism
- cb_war_against_the_world - War Against the World
- cb_daimyo_annex – War for the Emperor
- cb_independent_daimyo_annex – War for the Emperor
- cb_shogun_annex – Annex Daimyo
- cb_sengoku – Sengoku
- cb_revolutionary – Revolutionary War
- cb_colonial – Colonialism
- cb_liberation – Liberation
- cb_crusade – Holy War
- cb_defender_of_the_faith – Defender of the Faith
- cb_heretic – Cleansing of Heresy
- cb_excommunication – Excommunicated Ruler
- cb_trade_war – Trade Dispute
- cb_trade_league_dispute – Trade League Dispute
- cb_imperial_ban – Imperial Ban
- cb_liberate_elector – Liberate Elector
- cb_super_badboy – Coalition
- cb_claim_throne – Claim on Throne
- cb_horde_vs_civ – Tribal Conquest
- cb_tribal_feud – Tribal Feud
- cb_revoke_electorate – Revoke Electorate
- cb_privateers – Trade Protection
- cb_support_rebels – Support Rebels
- cb_crush_the_revolution – Crush the Revolution
- cb_spread_the_revolution – Spread the Revolution
- cb_religious_league – Religious League
- cb_flower_wars – Flower Wars
- cb_maya_expansion – Maya Confederation
- cb_humiliate_rotw – Humiliate Rival
- cb_chinese_unification – Unify China
- cb_take_mandate - Take Mandate of Heaven
- cb_force_migration – Force Migration
- cb_forced_break_alliance – Forced ally to break alliance
- cb_force_tributary - Force Tributary State
- cb_hundred_years_union - Force Union
- cb_force_join_hre - Expand Empire
- cb_ottoman_subjugation_war - Ottoman Campaign of Conquest

## List of events

| Event ID | Name of event | Event's effect |
| --- | --- | --- |
| **700** | *Election!* | Allows player to gain 1Military power.png / 1Administrative power.png / 1Diplomatic power.png to the current leader (Will Replace Queen Regents and Regency Councils) |
| **862** | *The New World Beckons!* | Pick between a Conquistador Conquistador with 25 army tradition, or a 5-year bonus to settler chance and global settler increase (or both with Expansionist ruler) |
| **881** | *Merchant arranges an expedition.* | Gain Explorer Explorer with 20 naval tradition. |
| **2001** | *The Protestant Reformation* | Starts the Protestantism protestant reformation and spawns a Center of reformation.png center of reformation in the capital. |
| **5056** | *Diplomatic Insult* | Get Diplomatic Insult CB on neighbor / +60 opinion to neighbors |
| **9469** | *Lux Stella* | gives choice between heir with at least a 6 in Military power.png / Administrative power.png / Diplomatic power.png |
| **flavor_pol.1** | *The Commonwealth Navy* | gains Navy tradition.png**20** navy tradition. starts the free construction of Heavy ship.png 5 heavy ships with Local shipbuilding time.png **−90%** ship building time in a random owned coastal province. |
| **flavor_sco.8** | *The Glasgow Chamber of Commerce* | Mercantilism.png**+5%** mercantilism |
| **colonial.1 [&lt;Province ID&gt;]** | *The [empty_neighbor_target.GetAreaName] Company* | A new colony with **200** settlers will appear in a random neighbor province and that province gets Local settler increase.png **+15** local settler increase |
| **colonial.12 [&lt;Province ID&gt;]** | *The Call of the Hunt* | Sets trade good to Fur.pngfur |
| **colonial.13 [&lt;Province ID&gt;]** | *Fur Trade Dwindles* | Sets trade good to Naval supplies.pngnaval supplies / Grain.pnggrain |
| **colonial.18 [&lt;Province ID&gt;]** | *New World Coffee* | Sets trade good to Coffee.pngcoffee |
| **flavor_gbr.200** **[&lt;Province ID&gt;]** | *Colonial Ventures* | May change provincial trade good |
| **ideagroups.1** | *New Traditions & Ambitions* | Changes your national ideas to match your current country tag. |
| **ideagroups.606** | *Improved Reputation* | Increase diplomatic reputation by 1 for 10 years. |
| **ideagroups.608** | *Justify my War!* | "Justified Demands" modifier for 10 years, reducing AE by 5% and Unjustified Demands by 20% |
| **ideagroups.1801** | *Our Cause is Just* | Gives the "Just Causes" modifier for 10 years, reducing Aggressive Expansion by 20% |
| **culture_religion_events.21** | *A Question of Faith* | Changes the state religion of the country to that of the ruler. |
| **culture_religion_events.22** | *The Court of [Root.Monarch.GetName]* | Changes the primary culture of country to that of the ruler. |

## See also

- List of provinces - Province IDs are used in many commands
- [Country tags](../mechanics/countries.md) - Country tags are used in many commands
- Event ids - Event IDs used for event and testevent commands
