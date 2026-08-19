# EU4 modding gotchas

Hard-won traps. Each has a check you can run to confirm the fact locally
(`$GAME` = the EU4 install root; `eu4-grep.sh` finds it automatically).

## 1. Base files are Windows-1252 → use `grep -a`
Plain `grep -r` treats base `.txt` as binary and skips them. Always `grep -a`
(the `eu4-grep.sh` helper does this).
Check: `grep -rl 'add_estate_loyalty' "$GAME/common" | head` (empty) vs
`grep -ral 'add_estate_loyalty' "$GAME/common" | head` (finds files).

## 2. DLC mechanics are in base `common/`, gated by `has_dlc`
You do NOT extract DLC to get mechanics — they ship in base `common/` behind
`has_dlc = "..."`. Copy the gate when replicating a DLC mechanic.
Check: `grep -ral 'has_dlc' "$GAME/common" | wc -l` → 150+ files.

## 3. DLC *assets* live in nested zips: `dlc/<pack>/<pack>.zip`
Unit sprite packs etc. are inside `dlc/<pack>/<pack>.zip` (NOT `dlc/*.zip` — the
zips are one level deeper), at `gfx/sprite_packs/NNN_sprites.txt`. Search with
`zipgrep` / `eu4-grep.sh -z`.
Check: `unzip -Z1 "$GAME/dlc/dlc100_imperator_unit_pack/dlc100.zip" | grep sprites`.

## 4. Unit models come from sprite-pack `country_trigger`, not graphical_culture
A country gets a unit look when a sprite pack's `country_trigger` matches it
(e.g. `primary_culture = roman` → Imperator pack). The key is **singular** —
`country_triggers` is not a thing (35 occurrences of the singular in vanilla,
zero of the plural). Setting `graphical_culture` alone does nothing to units.
Precedence is **not** filename or load order: `gfx/sprite_packs_order/00_sprite_pack_orders.txt`
gives each pack an explicit numeric apply order (default 0, higher wins;
0 = graphical culture, 30 = several primary cultures, 40 = one primary culture,
60 = specific TAG). A mod pack with no order entry sits at 0 and loses to any
DLC pack that also matches.

**So a mod pack needs its own order entry — a `zz_` filename buys nothing.** Live values
you must out-rank when reskinning a Latin- or German-cultured tag: `dlc120_TOU_sprite_pack
= 30`, `dlc137_WES_sprite_pack = 40`, `dlc120_LOR_sprite_pack = 42`; the highest value
anywhere in the file is 100, and `60` is the convention for a specific-TAG match. Miss
this and the reskin silently never appears, with no error.

Two further constraints. A pack file supports **exactly one** `country_trigger` block, and
**no `has_dlc` gate** — no vanilla pack uses one (41 DLC + 7 base packs checked) and
vanilla freely references entities from un-owned DLC unguarded, so a DLC-conditional
reskin is not expressible; ship it ungated. And the bare `0/1/2/3` indices inside
`sprite_infantry` / `sprite_cavalry` **are mil-tech tiers**, not an arbitrary list: they
map to `sprite_level = 1..4` declared at mil tech 0 / 12 / 21 / 26
(`common/technologies/mil.txt`), and they are sparse-assignable — vanilla's own
`dlc040_pap_sprite_pack` skips index 1.
Check: `zipgrep 'primary_culture = roman' "$GAME/dlc/dlc100_imperator_unit_pack/dlc100.zip"`.
Check: `grep -aE "dlc120_(TOU|LOR)|dlc137_WES" "$GAME/gfx/sprite_packs_order/00_sprite_pack_orders.txt"`

## 5. `historical_friend` is singular, in history/countries
Use `historical_friend = TAG` (one per line) in `history/countries/`, not a
plural block form.
Check: `grep -ral 'historical_friend' "$GAME/history/countries" | head`.

## 6. Adding government reform tiers needs a full `governments/` override
To add reform tiers you must override the whole
`common/governments/00_governments.txt` (base-verbatim + your keys), not just
append reforms.
Check: `grep -a 'government_reform' "$GAME/common/governments/00_governments.txt" | head`.

## 7. Localisation overrides go in `localisation/replace/`
To change vanilla text, put the key in `<mod>/localisation/replace/`; a plain
`<mod>/localisation/` file with a duplicate key can lose the load-order race.
Check: `ls "$GAME/localisation" | grep -c english` (pattern `*_l_english.yml`).

## 8. Verify tokens against base files — and never declare absence from one search
Before using any script key, confirm it exists in the base install:
`eu4-grep.sh 'the_token' | head`. If vanilla never uses it, it's likely wrong.

**The harder half: proving something does NOT exist.** A single negative grep is not
evidence of absence, and getting this wrong has cost real time twice:
- "Winged Hussars aren't moddable" — false. The search was for the wrong mechanism
  (`allowed_*_fraction`); the real keys are `can_recruit_hussars` / `amount_of_hussars`.
  A negative result means *your search was wrong* at least as often as it means the
  thing is missing.
- Before concluding a feature is absent, search **DLC zips too** (`eu4-grep.sh -z`),
  search for the *concept* under other plausible key names, and check `defines.lua`.
Say which of those you did. "I grepped and found nothing" is not a finding.

## 9. The wiki is Cloudflare-protected — read it via `wiki-read.py`, not WebFetch
`https://eu4.paradoxwikis.com/<Page>` (the pretty HTML) is behind a Cloudflare
"Client Challenge" that silently returns a JS challenge page to any automated
fetch — this is why the wiki looks "unusable." Two side doors work:
- MediaWiki `action=raw`: `…/index.php?title=<Page>&action=raw` returns clean
  wikitext, **but** Cloudflare rate-flags the IP after a burst (then challenges
  everything for a while).
- **Wayback Machine** (`web.archive.org`) is never Cloudflare-blocked — reliable
  fallback. EU4 is out of the update cycle, so snapshots are as good as live.

`scripts/wiki-read.py "Page title"` does cache → direct → Wayback automatically
and returns readable text. Use it instead of WebFetch/`ctx_fetch_and_index`.
Check: `python3 skills/eu4-modding/scripts/wiki-read.py "Government reform" | head`

## 10. `history/` files are REPLACED wholesale, not merged
A mod file in `history/countries/` **replaces** the vanilla file of the same name
entirely. A minimal override containing only your addition silently deletes that
country's government, culture, capital, tech group and entire monarch history —
with no error. Copy the vanilla file verbatim and add your line.
Matching is by exact filename, including spaces and the hyphen (`PAP - Papal.txt`);
a near-miss silently does nothing.
Check: `ls "$GAME/history/countries/" | grep -E '^(PAP|KNI)'`

## 11. `change_country_flag` is non-functional — flags can't change mid-campaign
It appears exactly once in the whole game, commented out, and in no patchnote.
A tag's flag is fixed for the campaign. If a formable needs a new look, ship a
redesigned flag for the base tag from game start.
Check: `grep -ran "change_country_flag" "$GAME" | head`  (one hit, `#`-commented)

## 12. There is no `add_government_mechanic` effect
A government mechanic exists **only** while a reform granting it is held, via
`government_abilities = { <mechanic> }` inside the reform. There is no effect to
grant one directly. Consequences: if the holder can swap that reform away, the
mechanic and everything on it vanish. Either lock the reform
(`lock_level_when_selected = yes`) or keep gameplay off the mechanic.
Check: `grep -raho "add_government_mechanic\|has_government_mechanic" "$GAME/common" | sort | uniq -c`
(205 trigger uses under `common/`, zero adders anywhere)

## 13. `government_mechanics` parse BEFORE `scripted_triggers`
A scripted trigger used in a mechanic's `available` block is "Unknown trigger type"
in error.log and the mechanic silently fails. **Inline the flag checks** there.
Check: `grep -a -A6 "available = {" "$GAME/common/government_mechanics/00_cossacks.txt"`

## 14. Reforms: per-key override works, and one key can span government types
Redefining a vanilla reform key in a **custom-named** file in
`common/government_reforms/` overrides it — published Workshop mods rely on this
(`rce_government_reforms_replace.txt`, `et_government_reforms.txt`, `VEF_reforms.txt`).
No whole-file shadow needed. But **registering a NEW reform** does require shadowing
`common/governments/00_governments.txt` whole to list its key in a tier.
One key may be listed in several government types' tiers, so a reform can follow a
country through `change_government`.
Check: `grep -raoE "^\t{4}[a-z_]+$" "$GAME/common/governments/00_governments.txt" | sort | uniq -c | sort -rn | head`
(keys appearing 4× span four government types)

## 15. `fixed_rank` on a reform pins the country's rank
`monastic_order_reform` carries `fixed_rank = 1`, holding its owner at Duchy
regardless of formations. Omit `fixed_rank` if the country must be able to rank up.
Check: `grep -a -A20 "^monastic_order_reform" "$GAME/common/government_reforms/03_government_reforms_theocracies.txt" | grep fixed_rank`

## 16. Editing a vanilla-derived file with text tools corrupts Win-1252 bytes
Vanilla files contain single-byte cp1252 accents in ruler names. Round-tripping one
through a UTF-8 text editor turns each into a multi-byte replacement sequence — a
silent content change that shows up as extra diff lines. Patch such files at the byte
level, and always `diff` against vanilla afterwards to confirm only intended lines moved.
Check: `diff <(iconv -f WINDOWS-1252 -t UTF-8 "$GAME/history/countries/KNI - The Knights.txt") <(iconv -f WINDOWS-1252 -t UTF-8 "<mod>/history/countries/KNI - The Knights.txt")`

## 17. Espionage actions are hardcoded — there is no `common/spy_actions/`
You cannot add a spy action. Use a **decision** gated on
`has_spy_network_in = { who = X value = N }`, a real trigger vanilla missions use.
Check: `ls "$GAME/common" | grep -i spy`  (empty) then
`grep -ral "has_spy_network_in" "$GAME/missions" | head`

## 18. Localisation values may contain unescaped double quotes
A value runs from the first quote to the **last** quote on the line, with an optional
trailing `#comment`. Embedded literal `"` are legal and vanilla never escapes them
(246 such lines). Any validator asserting "exactly two quotes" will reject real content.
Check: `grep -ahc '\\"' "$GAME/localisation/"*_l_english.yml | paste -sd+ | bc`  (→ 0)

## 19. What actually needs a localisation key
- **Missions and decisions**: `<key>_title` and `<key>_desc`, never a bare `<key>` —
  and only at brace **depth exactly 1**. Depth 0 is the series/`country_decisions`
  wrapper; depth ≥2 is content such as a parameterised scripted-effect invocation.
- **`scripted_effects/`, `scripted_triggers/`, `on_actions/`**: never localised.
- **`government_mechanics/`**: mixed — the wrapper uses `ability_<key>`, but nested
  `powers = { x_power = {...} }` leaves ARE bare-localised.

Also **grep vanilla loc for a new display title before shipping it.** A mod title that
duplicates a vanilla one is indistinguishable in the UI, and design docs happily name
things vanilla already used: "Restore the Hospitallers" is the existing vanilla mission
`EMP_crusader_antioch`, which forced a rename here.
Check: `grep -a -B2 "_title\|_desc" "$GAME/missions/00_Generic_missions.txt" | head`
Check: `grep -ah "Restore the Hospitallers" "$GAME/localisation/"*_l_english.yml`

## 20. `check_variable` means "at least N"
`check_variable = { which = X value = N }` is `>=`. Tier ladders must therefore test
the **highest** threshold first — ascending `if`/`else_if` makes a high score match
the lowest tier and never reach the top.
Check: `python3 skills/eu4-modding/scripts/wiki-read.py "Triggers" | grep -i -A1 check_variable`

## 21. Tag changes break the Catholic papacy
`papacy_reform` is gated `potential = { tag = PAP }`, and `common/religions/00_religion.txt`
hardcodes `papal_tag = PAP` / `seat_of_papacy = 118`. If PAP stops existing, the papacy
points at a dead tag. Papal formables must use `override_country_name` + a reform, the
way vanilla's Kingdom of God does — never `change_tag`.
Check: `grep -a -A4 "papacy = {" "$GAME/common/religions/00_religion.txt" | head`.
## 22. Mission slots cap at 5 — grow columns, don't add slots
A country's mission tree has **five** slots. No vanilla file uses slot 6+, and a
country series claims a numbered slot (overriding the generic series that would
otherwise fill it). To add a branch to a tree that already fills all five, **extend
an existing column downward** — vanilla positions run to 23, so there is plenty of
room. Per-key override the vanilla series (gotcha 23), reproduce its missions
verbatim, and append yours at higher `position` values.
Check: `grep -raho "slot = [0-9]*" "$GAME/missions" | sort -u`  (→ 1–5 only)
and `grep -raho "position = [0-9]*" "$GAME/missions" | grep -oE '[0-9]+' | sort -n | tail -1`

## 23. Per-key override works for ideas — but NOT for missions
Redefining a vanilla key in a **custom-named** file overrides it for `common/ideas/`
exactly as for `common/government_reforms/` (gotcha 14).

**`missions/` is the exception, and it was proven the expensive way.** This entry used to
claim missions behaved like ideas. They do not. EU4 loads *every* file in `missions/` and
registers *every* series it finds, so a custom-named file redefining a vanilla series key
gets loaded **in addition to** vanilla's, not instead of it. The tree renders twice.
Symptoms, straight out of `error.log` — a duplicated mission tree in-game and:
```
[mission.cpp:269]: Found duplicate mission key: emp_pap_slot_2
[mission.cpp:302]: Duplicate mission key found: emp_pap_swiss_guard
[mission.cpp:353]: Non-generic mission series emp_pap_slot_2 overlapping with emp_pap_slot_2
```
**To change a vanilla mission series you must shadow the vanilla FILENAME exactly**
(`missions/EMP_Papal_missions.txt`, not `missions/hc_papal_missions.txt`).

That makes it a whole-file replacement, with the trap gotcha 10 describes for `history/`:
**every series the vanilla file defines that you do not reproduce is deleted.** Vanilla
groups several series per file — `EMP_Papal_missions.txt` holds `emp_pap_slot_1`–`_5` and
`EMP_CrusaderMissions.txt` holds `EMP_crusader_1`–`_5` — so reworking one slot means
reproducing the other four verbatim, at the byte level (gotcha 16), preserving every
`has_dlc` gate and `position`.

Do not trust a published mod's filename as evidence either way here; check whether it
renames a vanilla series or only *adds* new ones, which is a different operation.
Check: after loading, `grep -c "Duplicate mission key" "$USERDIR/logs/error.log"` → 0.
`$USERDIR` = `~/.local/share/Paradox Interactive/Europa Universalis IV`.

## 24. A later definition of the same key WINS — including inside one file
This is the mechanism behind gotchas 14 and 23, and it cuts both ways. Paradox
resolves a duplicated key by taking the **last** occurrence. So an accidental second
`papal_tag = PAP` further down a block silently overrides the first, and a validator
that only checks a required string is *present* will not notice. **Assert occurrence
counts, not presence,** when guarding a whole-file override.
Check: the same evidence as gotcha 14 — per-key override working at all *is* this
rule operating at file scope.

## 25. Area and region names can be misleading — read their province lists
Never infer geography from an area/region name. This is not a stale-key artefact: the
misleading name is the **displayed** name too. Confirmed traps:
- `algiers_area` displays in game as **"Algiers"** and contains province 336 (Tlemcen),
  337 and 4562. The actual city of Algiers is province **338**, which sits in
  `barbary_coast_area` ("Barbary Coast").
- `niger_region` displays as **"Niger"** but holds the inland Sahel (Hausa, Adamawa,
  Lower Niger). The West African coast is `guinea_region`.
A wrong area in a mission trigger makes it **uncompletable with no error at all** — it
simply never turns green.
Ruled out as an explanation: DLC ships **no** `map/` entries at all, and `algiers_area`
is defined in exactly one place. There is no newer definition hiding in a DLC zip.
Check: `awk '/^algiers_area = \{/,/^\}/' "$GAME/map/area.txt"` then
`grep -ah "^ *algiers_area:" "$GAME/localisation/"*_l_english.yml`

## 26. A province has THREE independent names — only the localisation is authoritative
The filename, the `#` comment inside the file, and the `PROV<id>` localisation key can
all differ, and the **localisation is what the player sees**. Verify a province by its
id and its file contents, never by its filename.

| id | filename | displays as |
| --- | --- | --- |
| 1901 | `1901 - Lake Volta.txt` | **Mpangu** (owner KON, kongolese) |
| 338 | `338 - Al-Djazair.txt` | **Mitidja** (this is the city of Algiers) |

Ruled out as an explanation: DLC ships no `history/provinces/` entries and no
localisation override for these, and each province has exactly one history file.
Related parser trap: area definitions may contain a `color = { r g b }` block, and a
naive "collect the integers" parser will treat those three RGB values as province ids.
Check: `ls "$GAME/history/provinces/" | grep -E "^(1901|338)[ -]"` then
`grep -ah "^ *PROV1901:\|^ *PROV338:" "$GAME/localisation/"*_l_english.yml`

## 27. Modifier value ceilings are context-dependent — anchor to the right context
The same modifier key has different vanilla maxima depending on where it sits, so
"the vanilla maximum" is meaningless without saying maximum *of what*. `siege_ability`:
| Context | Vanilla max |
| --- | --- |
| plain named idea in a country idea set | **0.10** |
| an idea set's `bonus` (ambition) field | 0.15 |
| an idea *group* finisher | 0.20 |
| a mission-granted country modifier | 0.20 (0.15 common) |
Anchor a value to a vanilla example **in the same context**, or the number will look
justified and still be out of band.
Check: `grep -a -B40 "siege_ability" "$GAME/common/ideas/00_country_ideas.txt" | grep -aE "^[A-Z]{3}_ideas|bonus = \{|siege_ability"`

## 28. Release effects split on whether the target EXISTS — and formables break the test
The country-creation effects have opposite existence preconditions, and picking the wrong
one is a **silent no-op**, not an error:

| Effect | Target must | Also requires |
| --- | --- | --- |
| `create_vassal = TAG` / `release = TAG` | **not** exist | ROOT owns cores of TAG (`add_core = TAG` first) |
| `create_march = TAG` / `vassalize = TAG` | exist | TAG not already someone else's subject |
| `cede_province = TAG` (province scope) | exist | ROOT owns the province |

Vanilla's attested chain is province-scope `add_core = TAG` → `release = TAG` →
`create_march = TAG` (`decisions/MongolEmpire.txt:202-205`, Restore the Ilkhanate).

**The trap:** most formable nations are implemented with `change_tag`, so the moment a
player forms anything, `exists = <their old tag>` is false — and a decision written as
`create_march = OLDTAG` quietly does nothing forever. Any "restore nation X" content must
branch on `exists = X` and use the matching column above for each branch.
Direction is ROOT-relative and easy to invert: `vassalize = CYP` in MAM's scope makes
**CYP the vassal of MAM** (`events/flavorMAM.txt:224`), not the reverse.
Check: `grep -a -n -A4 "add_core = ILK" "$GAME/decisions/MongolEmpire.txt"`

## 29. `restore_country_color` wipes any scripted country colour
`change_country_color` is a real effect, but `on_change_tag_effect` calls
`restore_country_color`, which resets the country to its **static** colour — so a scripted
override survives only until the player forms, releases or otherwise changes tag. The
durable lever for a map colour is the `color = { r g b }` line in
`common/countries/<Country>.txt`, which means a **whole-file shadow** of that file.
Those files carry cp1252 accents in ruler/leader names, so gotcha 16 applies to the edit.
Check: `grep -ran "restore_country_color" "$GAME/common/scripted_effects" | head`

## 30. A monument's icon is resolved by NAMING CONVENTION, not by any key
Nothing in a `common/great_projects/` block points at art. EU4 derives the sprite name
from the monument key and looks up **`GFX_great_project_<key>`** — every `spriteType` in
`interface/great_project.gfx` is exactly that prefix plus a key from `01_monuments.txt`.
So a new monument needs a matching `spriteType` in your own `.gfx` or it lands in
error.log with nothing in the definition hinting why.
Useful corollary: a `spriteType` may point `texturefile` at a **vanilla** `.dds` path, so
you can alias existing art under a mod-scoped sprite name and ship a working monument
before its custom art exists — far better than inventing a placeholder binary.
Check: `grep -ah "GFX_great_project_" "$GAME/interface/great_project.gfx" | head`

## 31. EU4's binary art formats vary per directory — match the target, not "DDS"
"Save it as DDS" is not a spec. Each directory wants a specific layout and the wrong one
mis-renders **silently**, exactly like the TGA trap. Verify by byte count, which is
unambiguous: `W*H*bytes_per_pixel + 128` for DDS, `+ 54` for BMP.

| Target | Size | Layout | Byte count |
| --- | --- | --- | --- |
| `gfx/flags/*.tga` | 128×128 | 24-bit uncompressed, **top-left origin** | — |
| `gfx/loadingscreens/load_*.dds` | 2048×1536 | uncompressed, **no alpha** | 9437312 |
| `gfx/interface/great_projects/*.dds` | 300×150 | uncompressed, **with alpha** | 180128 |
| `gfx/loadingscreens/init.bmp` | 2048×1536 | 24-bit BMP | 9437238 |

Note the two DDS rows differ on alpha in the same game. ImageMagick incantations:
`-alpha off -define dds:compression=none` versus `-alpha set -define dds:compression=none`.
Monument icons also carry an **ornate gold frame baked into the pixels** — lift the real
one off a vanilla icon with a ring mask rather than approximating it, or the icon reads as
obviously foreign next to vanilla ones.
Adding art vs. overriding: a new `load_37.dds` relies on EU4 enumerating the directory,
which is unverified; overriding an existing `load_N.dds` is the proven route (both
eu4-rome-mod and eu4-holycrusade-mod ship `load_1.dds`) at the cost of one vanilla screen.
Check: `identify -verbose "$GAME/gfx/loadingscreens/load_0.dds" | grep -iE "Compression|Type:"`
then `ls -l` it and compare against the table.

## 32. Province renames: a `PROV` key is global, `common/province_names/` is not
Overriding `PROV<id>` renames the province for **every owner, for the whole campaign** —
so a flavour rename lands on whoever happens to hold it at the 1444 start, which usually
looks like a bug. `common/province_names/<CULTURE_or_TAG>.txt` instead maps
`<id> = "Name"` and applies **only while that culture or tag owns the province**. Tag-keyed
files are vanilla practice (`BPI.txt`, and `BPI = "countries/Biapas.txt"` confirms it is a
tag, not a culture). Use the tag form for anything owner-specific, and ship one file per
tag a formable can become.
**Related trap that caused this:** `grep -l "owner = KNI" history/provinces/` matches files
where that owner appears in a **dated block** (e.g. `1530.1.1 = { owner = KNI }`), not at
the start. To ask who owns a province in 1444, read the top of the file **above the first
date**, never a whole-file grep.
Check: `ls "$GAME/common/province_names/" | head` then
`grep -a -m3 "owner" "$GAME/history/provinces/354 - Tripolitania.txt"` (→ TUN, not KNI)

