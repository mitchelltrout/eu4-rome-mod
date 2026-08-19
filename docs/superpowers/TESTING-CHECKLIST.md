# Two Romes — In-Game Testing Checklist

Things built while you were away that need an in-game check. Launch EU4 with the
"Two Romes" mod enabled, start a **new 1444 game** (not a save), and verify each
item. Log to check: `~/.local/share/Paradox Interactive/Europa Universalis IV/logs/error.log`
(should be clean of MXC/BAT/roman/duchy/idea/reform/mission references; benign
"duchy has no monarch names" warnings are expected and harmless).

Phases 1 and 2 were already verified in-game (England dissolved, French statelets,
Wales independent, historical friend working). Everything below is new.

## Phase 3a — National ideas
- [x] Start as **Maxima Caesariensis**: National Ideas screen shows **"Britannic Legacy"** — 2 traditions (naval morale, colonial growth) active, then 7 ideas (Classis Britannica, Coloniae, Mare Nostrum, Romanitas, Restored Eagles, Via Maritima, Britannic Dominion), all with proper names + descriptions (not raw keys), ambition "Mare Nostrum".
- [x] Start as **Batavia**: shows **"Germanic Legions"** — military traditions + 7 ideas (Legio, Aquila, Romanization, Castra, Imperial Roads, Rhenish Trade, Germanic Legions), ambition "Roman Discipline".
- [ ] No idea-related errors in error.log.

## Phase 3b — Formation decisions (Duchy -> Kingdom -> Empire)
- [x] As **Maxima Caesariensis**, the decision **"Proclaim the Kingdom of Britannia"** appears (greyed until you own London 236 + York 245 + Hampshire 234 + Lancashire 244 + Glamorgan 241 and total dev >= 120, not at war).
- [x] Meeting it and taking the decision: nation becomes **Britannia**, government rank rises to **Kingdom**, and the **Britannic Legacy** national ideas are still present (they must survive the tag change).
- [x] As Britannia, **"Restore the Roman Empire"** appears (needs total dev >= 400, 30+ cities, adm tech 15). Taking it: nation renamed **Roman Empire**, rank **Empire**, ideas still present.
- [x] Same chain for **Batavia -> Germania -> Roman Empire** (Germania needs Holland 97 + Brabant 92 + Gelre 99 + Friesland 100).
- [x] Both nations can independently become "Roman Empire" (no shared-tag/shared-province conflict).
- [ ] error.log clean of formation/tag references. (Quick way to test without conquering: use console `own <provid>` + `add_dev`/`tag` as needed, or just confirm the decisions show up with correct requirements text.)

## Phase 3c - Mission trees

Start a **new 1444 game** as each nation and open the Missions tab (the shield icon).
- [x] As **Maxima Caesariensis**: the Missions tab shows **three Britannia columns** - "The British Isles" (Secure Londinium -> Home Counties -> Reclaim the North -> Subjugate Wales -> Britannia Reborn), "Mare Nostrum" (Classis Britannica -> Command the Channel -> North Sea Supremacy -> Atlantic Reach -> Roman Thalassocracy), and "Nova Roma" (Seek New Lands -> Found Nova Roma -> Colonial Empire -> Wealth of the Provinces -> Restore the Roman Empire). All titles/descriptions render (not raw keys). "Secure Londinium" should already be completable (you own London).
- [x] As **Batavia**: shows the **three Germania columns** - "The Low Countries", "The Legions March" (Muster the Legions -> Into Gaul -> Cross the Alps -> the Eternal City -> Master of the Continent), and "Imperium" ending in "Restore the Roman Empire". "Secure the Rhine Delta" already completable.
- [x] Both nations also show the **Pax Romana** column (slot 4): Brothers of Rome -> Joint Campaign -> Shared Prosperity -> Concordia -> Two Empires, One Legacy. "Brothers of Rome" completes once the two Romes are allied (they start allied), verifying the symmetric other-Rome trigger works for BOTH sides.
- [x] The tree **survives forming**: console `tag MXC`, grant the isles + dev, take *Proclaim the Kingdom of Britannia* -> the same three columns remain and "Britannia Reborn" (tag = BTA) completes; then *Restore the Roman Empire* -> columns remain and "Restore the Roman Empire" (tag = RMW) completes. Same for Batavia -> Germania -> Roman Empire (RME).
- [x] Base **generic missions still fill slot 5** (mod mission files are additive, not a full replace).
- [ ] error.log clean of mission references (no "unknown mission", missing icon, unresolved required_missions, or missing localisation for brit_/germ_/pax_ keys).

## Province romanization (theater core)

- [x] On the map (and in province tooltips), the campaign-theater provinces show **romanized names**: London -> **Londinium**, York -> **Eboracum**, Paris -> **Lutetia**, Cologne -> **Colonia Agrippina**, Trier -> **Augusta Treverorum**, Milan -> **Mediolanum**, etc. (57 provinces across the British Isles, Low Countries, Gaul, Rhineland, and N. Italy).
- [ ] error.log clean of PROV/localisation references.
- [x] Names read correctly in-context (spot-check a few for the right place - e.g. Amiens = **Samarobriva**, Exeter/Devon = **Isca Dumnoniorum**). Most are attested Roman names; a handful (Oxonia, Bruxella, Antverpia, Cadomus, Valesia) are medieval-Latin forms where no Roman town existed - flag any you'd rename.

## Multiplayer packaging (needs both clients)

- [ ] Run `./scripts/package-mod.sh`; both you and Steve install from the **same** `dist/two_romes-v*.zip`.
- [ ] After extracting into `.../Europa Universalis IV/mod/`, both launchers show "Two Romes" and the **same checksum**. If they differ, someone has stale/extra files - re-extract the identical zip.
- [ ] A multiplayer game starts and stays in sync (no out-of-sync popups) through the first several years.

## Flags + player colours

Regenerate with `./scripts/build-flags.sh` (needs `art/aquila_emblem.png`). Then in-game:
- [x] Each of the 12 new tags shows its unique flag (no black/checkerboard "missing texture") on the map, country selection, and diplomacy view. Roman tags (MXC/BTA/RMW, BAT/GEA/RME) carry the gold aquila; duchies (YRK/LNC/MRC/NBR/WSX/ANG) show their heraldry.
- [x] Player colours read correctly: **Mitchell's line red** (deepening MXC->BTA->RMW), **Steve's line purple** (deepening BAT->GEA->RME).
- [ ] error.log clean of flag/texture references.
- (If a Roman flag is missing-texture in-game, the 24-bit TGA path was rejected -> change the `tga()` export in build-flags.sh to 32-bit or match base 16-bit RLE, and rerun.)

## Round 2 - retest (ideas/explorer, religion, flags, mission teeth)

- [ ] **Log**: error.log clean of the earlier `brit_secure_londinium ... development ... wrong scope` spam (was fixed).
- [ ] **Mitchell ideas**: `via_maritima` now shows **+20% naval force limit** (not "may recruit explorers"); exploration is available from the start (innate), and Maxima Caesariensis begins with a free **explorer (Gaius Maritimus)** in the leader pool.
- [ ] **Religion**: taking **Embrace the Eastern Rite** flips the nation to Orthodox AND **all owned provinces convert immediately**; the Eastern Rite modifier shows **+3% missionary strength**. Uphold the Roman Church still works as the Catholic alternative.
- [ ] **Flags**: the aquila now **fits inside the shield** (not overflowing) and reads clearly (less washed out). If still too light/large against the real shield, tell me and I'll adjust the medallion/size.
- [ ] **Mission teeth - modifiers**: completing key/capstone missions grants **permanent country modifiers** (check the country modifier list): Classis Britannica, Nova Roma, Wealth of the Provinces, The Legions, The Eternal City, Imperial Roads, Romanitas, Roman Imperium, Pax Aeterna, Emporium Nostrum.
- [ ] **Mission teeth - harder objectives**: e.g. "Britannia Reborn" now needs the WHOLE British Isles; "Into Gaul" needs 6 French provinces; "Master of the Continent" needs 55 cities / 1000 dev; "Romanize the Conquered" needs 25 Roman-culture provinces.
- [ ] **Slot 5 trade columns**: Britannia "Emporium Britanniae" + Germania "Emporium Germaniae" both build toward dominating the **English Channel** node; both award **Emporium Nostrum**. (No base generic missions in slot 5 anymore.)
- [ ] **Apex missions (multi-prereq)**: "A Thalassocratic Empire" (Britannia) and "Roman Hegemony" (Germania) at the bottom of the empire column each need **two** parent missions (the Empire capstone + Emporium Nostrum).
- [ ] **Special unit (Britannia)**: completing **A Roman Thalassocracy** gives a heavy-ship flagship "Aquila Maris" (or a free heavy ship in Londinium without Rule Britannia).
- [ ] **Legionary Castra (Germania)**: completing **Muster the Legions** grants the permanent **Legionary Castra** country modifier (**+1 fort level** to every fort — check that owned forts show one star higher).
- [ ] **Unit models (sprite packs)**: **Mitch** (Maxima / Britannia / Roman Empire West) keeps the **Roman legionary** models (crested helmets, from the Imperator Unit Pack DLC via `primary_culture = roman`). **Steve** (Batavia / Germania / Roman Empire East) shows the **eastern / Byzantine (Trebizond)** unit sprites instead — while his **cities/ports stay western** (`graphical_culture` unchanged). Zoom in on armies to confirm Steve is NOT showing legionaries. If he still shows legionaries, the sprite-pack priority didn't win — see the fallback note in `gfx/sprite_packs/zz_two_romes_sprites.txt`.
- [ ] error.log clean of mission/modifier/decision references.

### Pax Romana cooperation system (Phase 4 — needs a LIVE + MP game)
- [ ] **Load clean**: `logs/error.log` has no `two_romes_pax` / `pax_*` / variable / on_action errors on startup. Base `on_yearly_pulse` content (e.g. `flavor_mos.3`) still fires — if it broke, switch our hook to `on_yearly_pulse_2` (noted in `two_romes_on_actions.txt`).
- [ ] **Single-player tick**: as a Rome (debug: hover the variable or run `event two_romes_pax.1`), `pax_points` seeds to 10 and rises ~+2/yr while allied → **Foederati** modifier appears; ~+40 → **Concordia**; ~+75 → **Two Empires, One Legacy**. Each tier-up event fires **once**.
- [ ] **Strain**: break the alliance → `pax_points` drifts down (-1/yr); make the two Romes **war each other** → drops sharply (-5/yr) and tiers/modifiers step back down.
- [ ] **Joint Triumph decision**: appears at Concordia (tier ≥ 2) while allied; taking it grants prestige/splendor to the taker **and** prestige to the other Rome (no subject relationship created).
- [ ] **MP determinism (2 clients, with Steve)**: play several years — **no out-of-sync**. Both Romes' `pax_points` stay mirrored; break the alliance on one client and confirm both stay in sync.
- [ ] **Pax panel (government view)**: a **Pax Romana** power bar shows in the government view (granted by the Restored Empire reforms), tracking the score 0–100; the active tier's bonuses (Foederati/Concordia/Two Empires) show on the bar and actually apply. `error.log` clean of `pax_romana_mechanic` / `government_mechanic` refs. **If the bar doesn't render** (power-only mechanics can need an interaction), the fix is to add a small info interaction to `two_romes_pax_mechanic.txt` — a UI-tuning iteration, not a redesign.

### Roman government reforms + ruler titles (needs a LIVE game)
- [ ] **Load clean**: `logs/error.log` has no `government`/`reform`/`government_names` errors. The `00_governments.txt` override is base-verbatim + 6 added reform keys (diff-verified: additions only, nothing dropped) — but confirm in-game that a **non-Rome** monarchy (e.g. France) still has all its normal reform choices.
- [ ] **Starting reform**: **Mitch (MXC)** starts on **Restored Western Empire**; **Steve (BAT)** on **Restored Eastern Empire**. Each unique reform is offered **only** to its own side (tier 0, `feudalism_vs_autocracy`).
- [ ] **Shared reforms**: both Romes can pick **Senatus Populusque Romanus** (tier 1, hereditary_vs_nobility) and **The Imperial Cult** (tier 3, state_and_religion).
- [ ] **Ruler titles (the "Chief" fix)**: the ruler is titled **Rex** at Duchy rank (not "Chief"), **Augustus** at Kingdom, **Imperator** at Empire; female **Regina/Augusta/Imperatrix**, heir **Nobilissimus**. Applies to both Romes through all tag changes (MXC→BTA→RMW, BAT→GEA→RME).

### Roman culture expansion (Phase: culture — needs a LIVE + MP game)
- [ ] **Own group (collision fix)**: `roman` shows under a **Roman** culture group, **not** Lost Cultures. `logs/error.log` clean of culture errors. Sanity: a non-Rome that had roman culture (base Italian minors) isn't broken. If roman is still under Lost Cultures, the per-group override didn't take → fall back to a full `00_cultures.txt` override (see plan Task 3).
- [ ] **19 cultures present**: `roman`, the 6 provincial blends (Britto-/Germano-/Gallo-/Hispano-/Afro-/Graeco-Roman), and the 12 Nova cultures all appear and are named (demonyms).
- [ ] **Romanisation**: as a Rome, **core** a foreign-culture province in Britain/Gaul/Iberia/etc.; within a year it converts to the matching blend (British Isles→Britto-Roman, France→Gallo-Roman, Low Countries/Germany→Germano-Roman, Iberia→Hispano-Roman, Maghreb→Afro-Roman, Balkans→Graeco-Roman). One-time **"A Roman Land"** event fires on the first conversion.
- [ ] **New-World colony name + culture**: as a Rome, found a colonial nation in **Eastern America** → it is **named Nova Roma** and its provinces become **Nova Roman**; spot-check 2–3 other regions get their toponym + demonym. First Nova founding fires **"A New Rome Overseas"** on the overlord.
- [ ] **Cultural union**: the two Romes + their blends/colonies are mutually **accepted culture** (low unrest, cheaper coring between them).
- [ ] **Mission tie-in**: "Romanize the Conquered" completes off **roman_group** provinces (blends count, not just base `roman`).
- [ ] **error.log** clean of culture/colonial/on_action/event refs; base `on_yearly_pulse` (flavor_mos.3 + two_romes_pax.1) still fires; base colonial naming for non-Romes unaffected.
- [ ] **2-client MP**: several years with colonisation + romanisation → **no out-of-sync**.

### Mission tree changes (needs a LIVE game — arrows are visual)
- [ ] **Arrows**: the apex missions (**Restore the Roman Empire** / **A Thalassocratic Empire** on Britannia, **Restore the Roman Empire (East)** / **Roman Hegemony** on Germania) now sit **below** their prerequisites (positions 6/7), so the convergence arrows point **down**, not sideways. Eyeball both trees; if an arrow still looks off, it's a one-number `position` tweak.
- [ ] **Region claims**: completing the early missions grants **permanent claims on whole regions** — Britannia's *Secure Londinium* → all of the **British Isles**; Germania: *Secure the Delta* → **Low Countries**, *Flemish Cities* → **North German**, *Muster the Legions* → **France**, *Into Gaul* → **Italy**. Check the claims appear (map lens) so home areas can be conquered with a CB.

### Flavour events (needs a LIVE game; MTTH-driven, so play a while)
- [ ] **They fire**: over a playthrough the Roman flavour events pop up (Ruins of the Old Empire, Games in the Circus, The Eagle Aloft, Mare Nostrum, etc.) — 14 of them, `fire_only_once`, gated to the two Romes. `logs/error.log` clean of `two_romes_flavor` refs (esp. no missing-picture / bad-modifier lines).
- [ ] **Diverging choice**: "The Character of Our Rome" (~adm tech 8) offers **Rome of the Sword / Sea / Law**, each a permanent modifier; the two Romes can pick differently.
- [ ] **Milestones**: "A Triumph Shared" fires when the two Romes first fight side by side; "The World Divided" fires once both empires (RMW + RME) exist.
- [ ] **MP**: flavour events fire in sync on both clients, **no out-of-sync** (they use MTTH + deterministic effects).

