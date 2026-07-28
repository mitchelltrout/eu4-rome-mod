---
title: Localisation
source: https://eu4.paradoxwikis.com/Localisation
category: scripting
description: "Explains the YAML-like localisation file format that maps in-code names to displayed text."
---

# Localisation

Localisation files link the in-code names for things in the eu4 files to actual text, using different text depending on which language eu4 is set to use.

## Format

EU4 uses a format similar to *YAML*. It looks something like this:

```
l_english:
 MENU_MESSAGES_DISABLE_ALL:0 "Disable all"
 FILTER:0 "Filter"
 TO_ME:0 "To me"
 FROM_ME:0 "From me"
 INTERESTING:0 "Interesting"
 OTHERS:0 "Others"
 hre_province_restored:0 "Territory restored to the Empire"
 DECAY:0 "Decay"
```

The following rules apply to all localisation files:

- Localisation must be placed in the "localisation" folder ("localization" doesn't work).
- To replace existing localisations from vanilla or other mods, place your edited localisations into "localisation/replace".
- The filename must end with `_l_english.yml`, for example `mymod_l_english.yml`. When localising for languages other than English, replace `english` with that language (`french`, etc.).
- The file must be encoded as *UTF-8 with a byte order mark* (UTF-8-BOM). If a localisation file is encoded as a single-byte encoding such as ISO 8859-1, the game will fail to read the file and display the localisation key. To ensure the correct encoding, copy a vanilla localization file or use an advanced editor like Notepad++ to set it using the *Convert to …* option within the encoding menu. The game's other text files (`.txt`) should be encoded in CP-1252/ANSI and never with BOM.
- The first line of the file must be `l_english:` (replace "english" with other languages as before).
- As in other files, # outside of quotes denotes a line comment - everything after it in that line is not read by eu4 as long as it doesn't contain a double quote ("). You can use # inside quotes, in your text.
- Empty lines are ignored (including whitespace and comments).
- All other lines must have the following format:

1. Exactly one space
2. A localisation key which may only contain the following characters: A-Z, a-z, 0-9, '_', '.', '-'. This localisation key is used by the game to find where the text is supposed to be used. In some cases (e.g. event titles, descriptions, option names) the key is specified in the other game files, in other cases it is derived from the code object name (e.g. a decision called `test_decision` will automatically use `test_decision_title` for the localisation of its title and `test_decision_desc` for the description).
3. A colon (:)
4. Optional: A number. Has no meaning, is used by eu4 devs to remember the 'version' of this text.
5. Exactly one space
6. A double quote (")
7. The localisation text. It can use almost any UTF8 character, but only characters that are contained within the font that the UI element uses can be displayed properly. For vanilla fonts, that's the CP-1252/ANSI set of characters. Newlines must be written as `\n` and backslashes must be written as `\\`. Double quotes within the text work fine (old game versions require them to be written as `\"`). Having a backslash followed by anything else will break the localisation.
8. A double quote (")

- Deviation from this format can break the localisation file and cause all following lines to be ignored.
- Any localisation key can be placed in any file, same goes for replacing localisations, however it is generally best to keep similar key: value pairs in the same file (and using the same filenames that you are replacing) to make it easy to find them later on.

## Text formatting

The localization system also has support for formatting text in the localization strings instead of the C++ code. In order to format a variable, type `§` followed by the wanted formatting rules and then end the expression with `§!`.

If you have a number pad on your keyboard, you can easily type a `§` by holding `Left Alt`, typing `0167` on the number pad, and then releasing `Left Alt`. NumLock must be on for this to work.

Alternatively, the Compose key sequence `S, !` may work for you.

The following formatting rules are implemented:

| Code | Effect | Usage | Example |
| --- | --- | --- | --- |
| W,B,G,R,b,g,Y,<br>M,T,O,l,J,P,V | Colours the text W = White B = Blue G = Green R = Red b = Black g = Grey Y = Yellow M = Marine T = Teal O = Orange l = Lime J = Jade P = Purple V = Violet | §&lt;COLOR_CODE&gt;Coloured Text§! | "This is regular text, §Rand this text is red§!" would appear as `This is regular text, and this text is red`. Coloured sections may be nested: "Regular text, §Rred text, §Bblue§! and back to red§!, and black" would appear as `Regular text, red text, blue and back to red, and black`. |
| The following entries can be combined to produce the desired results |  |  |  |
| % | conversion of value to percent | $VAL\|%$! | `0.5` -&gt; `50%` |
| * | conversion of value to SI units | $VAL\|*$! | `1000` -&gt; `1K`<br>`1000000` -&gt; `1M` |
| = | Prepend '+' if the value is positive and '-' for negative | $VAL\|=$! | `10` -&gt; `+10`<br>`-10` -&gt; `-10` |
| 0..9 | Number of decimals | $VAL\|&lt;1..9&gt;$! | $VAL\|3$!`10` -&gt; `10.000`<br>`10.12345` -&gt; `10.123` |
| + | Colors values green if positive, yellow if zero, red if negative | $VAL\|+$! | `10` -&gt; `10`<br>`0` -&gt; `0`<br>`-10` -&gt; `-10`<br> |
| - | Colors values red if positive, yellow if zero, green if negative | $VAL\|-$! | `10` -&gt; `10`<br>`0` -&gt; `0`<br>`-10` -&gt; `-10`<br> |

As an example, if we want to convert a fixed point value to percent with one decimal, color it green if it is positive, we can now write it as $VAL|%2+$!. If we want to color a value yellow with 3 decimals and add a '+' sign if the value is positive, we could write it as §=Y3$VAL$§! etc.

## Variables

We can display localisation dynamic information (like the religion of a province) in a couple of ways.

### Bracket Commands

This is the cleaner, newer, flexible way of calling data to display in localisation. It uses a system similar to [scope](scopes.md) from event modding, though keep in mind it uses a unique set, outlined below. It will be familiar to anybody who has done object-oriented programming.

Some examples - notice how the game is directed from an event's Root/From and through the scopes until we find the information we need.

```
[Root.GetAdjective]
```

We can use an additional scope:

```
[FRA.Monarch.GetTitle]
```

Unlike `FROM` in regular code, localisation commands allow stacking From scopes to access earlier parts of the event chain:

```
[From.From.From.Owner.Monarch.GetHerHim]
```

#### Scopes (case sensitive)

| From Scope | Operator | To Scope | Description |
| --- | --- | --- | --- |
| - | &lt;Country Tag&gt; | Country | Directly scope to a country (e.g. FRA) |
| - | &lt;Province ID&gt; | Province | Directly scope to a province (e.g. 1865) |
| - | &lt;Event target&gt; | Country, Province, Unit | Scopes to the called event target (name must be all lower case) |
| - | Player | Country | The local players country scope |
| - | This | Any | THIS scope, usually the same as Root, but useful for e.g. `log` and `custom_tooltip` effects |
| - | Root | Any | ROOT scope, the place where the current code happens |
| - | From | Any | FROM scope, the place that called the current code or the 'other party' for interactions. When chaining customizable localization, ROOT will be overwritten by FROM. |
| - | FromFrom | Any |  |
| - | Prev | Any | PREV scope, usually the same as Root, but useful for e.g. `log` and `custom_tooltip` effects |
| - | Emperor | Country | (Event target) Scopes to the current Holy Roman Emperor |
| - | EmperorOfChina | Country | (Event target) Scopes to the current Celestial Emperor |
| Country | Monarch | Character | Ruler |
| Country | Heir | Character | Heir |
| Country | Consort | Character | Consort |
| Country | Adm_Advisor | Character | Administrative advisor |
| Country | Dip_Advisor | Character | Diplomatic advisor |
| Country | Mil_Advisor | Character | Military advisor |
| Country | Capital | Province | Capital province |
| Country | Culture | Culture | Culture |
| Country | Religion | Religion | Religion |
| Country | ColonialParent | Country | Overlord of a Colonial nation |
| Country | SecondaryReligion | Religion | Religion |
| Country | Overlord | Country | Subject's overlord |
| Province | Owner | Country | Owner of a province |
| Province | Culture | Culture | Culture |
| Province | NativeCulture | Culture |  |
| Province | Religion | Religion | Religion |
| Province | OriginalReligion | Religion |  |
| Province | TradeCompany | Trade Company | Trade company subject |
| Character | Dynasty | Dynasty | Royal house of a ruler |
| Character | Culture | Culture | Culture |
| Unit | Leader | Character |  |
| Unit | Location | Province | A unit's current location (moving units are considered in the origin province) |
| - | Trigger | &lt;trigger name&gt; | Enters a special trigger scope |
| Trigger | &lt;trigger name&gt; | &lt;trigger value&gt; | Prints the target value of the specified trigger (within the custom trigger tooltip) |

Scopes without a starting point, such as Root, can be used to start the localisation command.

#### Commands (case sensitive)

| Scope | Command | Description | Example |
| --- | --- | --- | --- |
| - | GetDateText | Doesn't need a scope, returns current date in dd &lt;Month&gt;(m) yyyy format | [GetDateText] |
| - | GetDate | Doesn't need a scope, returns current date in yyyy.mm.dd format | [GetDate] |
| - | GetYear | Doesn't need a scope, returns current year | [GetYear] |
| - | GetMonth | Doesn't need a scope, returns current month | [GetMonth] |
| Country | GetTag | Returns the TAG of the scoped country (can be used with @ to display the flag) | @[Root.GetTag] |
| Country | GetName | Country name | [ENG.GetName] |
| Country | GetAdjective GetAdjectiveCap | Country adjective, e.g. Spanish | [SPA.GetName] |
| Country | GovernmentName | Gets a country's government name (e.g. Kingdom) | [Root.GovernmentName] |
| Country | GetParliamentName | Parliament name |  |
| Country | GetCult | Active cult |  |
| Country | GetReligiousSchool | Religious school |  |
| Country | GetReligiousSchoolCountryModifiers | Prints the localized modifiers of the religious school |  |
| Country | GetRandomShipName | Random ship name |  |
| Country | GetFlagshipName | Country's Flagship Name | [Root.GetFlagshipName] |
| Country | GetLostFlagshipName |  |  |
| Country | Get&lt;Estate&gt;Name | Gets the localized estate name for the current country and specified scope. Uses the localized name of the estate. (estate_church &gt; Clergy) | [This.GetClergyName] [This.GetNobilityName] |
| Country | GetCachedAgendasFlavorText |  | [Root.GetCachedAgendasFlavorText] |
| Country | GetXEDip | French language only : Permet d'accorder féminin ou masculin | excellent[Root.GetXEDip] |
| Country | GetErEreDip | French language only : Permet d'accorder le mot 'conseiller' | conseill[Root.GetErEreDip] |
| Province | GetName | Province name | [This.GetName] |
| Province | GetCapitalName | Gets a province's city name (e.g. Paris) | [From.Capital.GetCapitalName] |
| Province | GetAreaName | Area of a province | [This.GetAreaName] |
| Province | GetTradeGoodsName | Name of Trade goods produced in province | [This.GetTradeGoodsName] |
| Province | GetRegionName | Region of a province | [This.GetRegionName] |
| Province | GetSuperRegionName | Superregion name of a province | [Root.Capital.GetSuperRegionName] |
| Province | GetContinentName | Continent of a province | [Root.Capital.GetContinentName] |
| Province | GetColonialRegionName | Colonial region of a province | [22.GetColonialRegionName] |
| Province | GetTradeNodeName | Trade node of province | [Root.Capital.GetTradeNodeName] |
| Province | GetAdjective | Province adjective | [This.GetAdjective] |
| Character | GetName | Character name |  |
| Character | GetTitle | e.g. King, President |  |
| Character | GetSheHe GetSheHeCap | "he/"she" "He/"She" capitalised |  |
| Character | GetHerHim GetHerHimCap | "her"/"him" "Her"/"Him" capitalised |  |
| Character | GetHerHis GetHerHisCap | "her"/"his" "Her"/"His" capitalised |  |
| Character | GetHersHis GetHersHisCap | "hers"/"his" "Hers"/"His" capitalised |  |
| Character | GetHerselfHimself GetHerselfHimselfCap | "herself"/"himself" "Herself"/"Himself" capitalised |  |
| Character | GetWomanMan | "man/woman" |  |
| Character | GetMotherFather | "mother/father |  |
| Character | GetWifeHusband | "wife/husband |  |
| Character | GetDaughterSon | "daughter/"son" |  |
| Character | GetSisterBrother | "sister/"brother" |  |
| Character | GetStats | Prints monarch points in (adm/dip/mil) format |  |
| Character | GetAdm GetDip GetMil | Administration ability Diplomatic ability Military ability |  |
| Dynasty | GetName | Dynasty name |  |
| Unit | GetName | Unit name |  |
| Culture | GetName | Culture name e.g. English |  |
| Culture | GetGroupName | Culture group e.g. British |  |
| Religion | GetName | Religion name e.g. Catholic |  |
| Religion | GetGroupName | Religion group e.g. Christian |  |
| Religion | GetCountryModifiers | Prints the religions' country modifiers |  |
| Religion | GetProvinceModifiers | Prints the religions' province modifiers |  |
| Trade Company | GetName | Trade company name |  |
| Trade Company | GetRegion | Trade company region |  |
| Variable | GetName | Prints the variable name |  |
| Variable | GetValue | Prints the variables' value (will produce an error if the variable is not set in the scope) |  |
| Event Scope Values | GetName | Prints the name of the variable storing the event scope value |  |
| Event Scope Values | GetCultureName | Name of the stored culture |  |
| Event Scope Values | GetCultureGroupName | Name of the stored cultures' group |  |
| Event Scope Values | GetReligionName | Name of the stored religion |  |
| Event Scope Values | GetReligionGroupName | Name of the stored religions' group |  |

### @TAG

@TAG (e.g @HAB) results in the flag of that tag, this can be used with @[Root.GetTag] and similar localisation scoping.

### Keys

There are a number of scalar identifiers that appear in the game's existing localisation files. These aren't very flexible or pretty, but we can use them if they have the correct scope.

Some of these probably don't work with events, missions etc. because they need to be given other data through the game's code.

| Key | [Scope](scopes.md) | Description | Example Value |
| --- | --- | --- | --- |
| $ADM$ |  |  |  |
| $ARMY_REFORMER$ |  | Advisor's name |  |
| $ARMY_ORGANISER$ |  | Advisor's name |  |
| $ARTIST$ |  | Advisor's name |  |
| $BASE$ |  |  |  |
| $CAPITAL$ | country | Displays root country's capital province | Île-de-France |
| $CAPITAL_CITY$ | country | Displays root country's capital city | Paris |
| $COLONIAL_GOVERNOR$ |  | Advisor's name |  |
| $COMMANDANT$ |  | Advisor's name |  |
| $CONTINENT$ |  |  |  |
| $CONTROLLERNAME$ | province | Displays root province's controller (winner of siege) | England |
| $COUNTRY$ | country | Displays root country's name | France |
| $COUNTRY_ADJ$ | country | Displays root country's adjective | French |
| $COUNTRY_RELIGION$ | country | Displays root country's religion | Catholic |
| $CULTGROUP$ |  | Culture group. Unsure if it can be used in events |  |
| $CULTURE$ | country | Displays root country's primary_culture | Francien |
| $DATE$ |  |  |  |
| $DIPLOMAT$ |  | Advisor's name |  |
| $DYNASTY$ | country | Displays root country's ruler's dynasty | Tudor |
| $EFFECTS$ |  |  |  |
| $EMPERORNAME$ |  | Displays Empire of China ruler name |  |
| $FIRST$ |  | Used in war names to display the root country's name |  |
| $FORTIFICATION_EXPERT$ |  |  |  |
| $FROM$ |  |  |  |
| $FROMCOUNTRY$ |  |  |  |
| $FROM_COUNTRY$ |  |  |  |
| $GRAND_CAPTAIN$ |  | Advisor's name |  |
| $HEIR$ |  |  | Henry Tudor |
| $HEIR_ADJ$ |  | heir possessive adjective | his/her |
| $HEIR_CAP_ADJ$ |  | capitalised heir possessive adjective | His/Her |
| $HEIR_DYNASTY |  |  |  |
| $HEIR_O_PRONOUN$ |  | heir object pronoun | him/her |
| $HEIR_CAP_O_PRONOUN$ |  | capitalised heir object pronoun | Him/Her |
| $HEIR_S_PRONOUN$ |  | heir subject pronoun | he/she |
| $HEIR_CAP_S_PRONOUN$ |  | capitalised heir subject pronoun | He/She |
| $INQUISITOR$ |  | Advisor's name |  |
| $KEY$ |  |  |  |
| $LIKELYREBELS$ | province |  |  |
| $LOCATION$ |  |  |  |
| $LOYALNAMES$ |  |  |  |
| $MASTER_OF_MINT$ |  | Advisor's name |  |
| $MESSENGER$ |  |  |  |
| $MONARCH$ | country | Displays root country's ruler's name | Henry VIII |
| $MONARCHTITLE$ | country | Displays root country's ruler's title | King |
| $NAME$ |  |  |  |
| $NAVY_REFORMER$ |  | Advisor's name |  |
| $NATION$ |  |  |  |
| $NATURAL_SCIENTIST$ |  | Advisor's name |  |
| $NAVIGATOR$ |  | Advisor's name |  |
| $NCARDINALS$ |  | integer number of cardinals |  |
| $NUM$ |  |  |  |
| $ORDER$ |  | Used in war names to show 1st, 2nd, 3rd, etc | 1st |
| $OVERLORD$ | country | name subject nation's liege lord |  |
| $OWNERNAME$ |  |  |  |
| $PERYEAR$ |  | Yearly Separatism decrease |  |
| $PLAYER$ |  |  |  |
| $PRICE$ |  |  |  |
| $PROV$ |  |  |  |
| $PROVINCE$ |  |  |  |
| $PROVINCECAPITAL$ | province | Displays root province's capital city | Paris |
| $PROVINCENAME$ |  |  |  |
| $PROVINCECULTURE$ | province | Displays root province's culture |  |
| $QUARTERMASTER$ |  | Advisor's name |  |
| $RANDOM_OLD_MONARCH$ |  |  |  |
| $REBELNAME$ |  |  |  |
| $RELIGION$ |  |  |  |
| $RECRUITMASTER$ |  | Advisor's name |  |
| $RULER_ADJ$$ |  |  |  |
| $SECOND$ |  | Used in war names to display the target country's name |  |
| $SPYMASTER$ |  | Advisor's name |  |
| $STATESMAN$ |  | Advisor's name |  |
| $THEOLOGIAN$ |  | Advisor's name |  |
| $TRADER$ |  | Advisor's name |  |
| $TREASURER$ |  | Advisor's name |  |
| $TYPE$ |  |  |  |
| $UNIT$ |  |  |  |
| $UNTIL$ |  | Year Separatism ends |  |
| $VAL$ |  |  |  |
| $WHO$ |  |  |  |
| $YEAR$ | country | Displays the current year | 1444 |

## Replace localisation keys

To replace vanilla localisation, create a folder inside the localisation folder named `replace`. In this folder place your localisation files containing the vanilla localisation keys you want to replace. You can also [mod](../meta/modding.md) localisation in the same way as anything else. Localisation is ignored in calculating the [checksum](../meta/checksum.md).

## Cultural province names

If "Use dynamic province names" is turned on, province names change from their values in the `localisation` folder based on the culture of the current owner. These names are listed under `common/province_names`, which can have one file per tag, culture, or culture group. Each file contains a list, each entry being a province number, an equals sign, and 1-2 quoted names. One quoted name will replace the province name, two quoted names (enclosed in braces) will use the first one as province name and second one as province capital name. For example, from british.txt:

```
873 = "Astoria"
893 = { "New Orleans" "New Orleans" }
894 = "Ecore Fabre"
896 = "Grand River"
897 = { "Little Rock" "Little Rock" }
899 = { "Ozarks" "Springfield" }
908 = { "Minnesota" "St. Paul" }
910 = "Red Lake"
911 = { "Upper Peninsula" "Escanaba" }
```

The most specific name available will be used. For example, province 282, normally called Yedisan and owned by Crimea in 1444, is called Hocabey if owned by a Turkish country; if it's owned by the Ottomans, however, it's called Özü, even if they're Turkish.

## Icons

Graphical icons are usually inserted by surrounding a text key with the pound symbol (£), but there are some exceptions (the ducats icon, for example).

The text key refers to a spriteType name defined somewhere in a .gfx file.

You should be able to any spriteType, but take care that the image you intend to use is appropriately-sized for inline text usage.

Default icons can be found in `interface/texticons.gfx`

| Common Icons |  |  |  |
| --- | --- | --- | --- |
| Category | Description | Key | Icon |
| General | Yes Indicator | `£yes£` | Yes |
| General | No Indicator | `£no£` | No |
| Monarch power | Administrative Power | `£adm£` | Administrative power.png |
| Monarch power | Diplomatic Power | `£dip£` | Diplomatic power.png |
| Monarch power | Military Power | `£mil£` | Military power.png |
| Resources |  |  |  |
| Resources | Ducats | `¤` | Gold Icon.png |
| Resources | Manpower | `£icon_manpower£` | Manpower Icon.png |
| Resources | Sailors | `£icon_sailors£` | Sailors.png |
| Ships | Heavy Ships | `£big_ship_icon_small£` | Heavy ship.png |
| Ships | Light Ships | `£light_ship_icon_small£` | Light ship.png |
| Ships | Galleys | `£galley_icon_small£` | Galley.png |
| Ships | Transports | `£transport_icon_small£` | Transport.png |
| Land Units | Infantry | `£infantry_icon_small£` | Infantry.png |
| Land Units | Cavalry | `£cavalry_icon_small£` | Cavalry.png |
| Land Units | Artillery | `£artillery_icon_small£` | Artillery.png |

## Importing/exporting text to translate it

To export, create a shortcut of the game exe. Right click and choose properties, and enter

```
-export_loc
```

last in target. This will create a folder in your game folder called "customizable_localization". These files can now be opened and translated. Put your translation in the language column that applies. If yours are not there, you can rename one of the others.

If you're using Steam, instead of creating a shortcut, right click on EU4 in Steam and choose properties. On the General tab, click "Set Launch Options..." and enter the above. Remember to remove it afterwards, since the game doesn't actually start with this option.

To import, create a folder next to the recently created and name it localization_translated. Put your files there. They must be named l_language (name of the language) in the start of the file name and import with this line:

```
-import_loc
```

You will then get a bunch of files in your documents folder, in a new folder named

```
localization_import
```

These files need to be copied and pasted into the localization folder in the game. When you have done both export and import, the structure will look something like this:

Modding localisation files.jpg

All in all, if you are translating for example our English text to another language, you won't need to care that much about the formatting, just mimic what we wrote. If you are adding text for your mod, you may want to give the first two headlines some extra attention.

**[Modding](../meta/modding.md)**

| Documentation | [Effects](effects.md) • [Triggers](triggers.md) • [Modifiers](modifier-list.md) • [Scopes](scopes.md) • [Variables](variables.md) • Localisation • [Customizable localization](customizable-localization.md) • [Run files](run-files.md) • [List of event pictures](../assets/list-of-event-pictures.md) |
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
