# Two Romes — In-Game Testing Checklist

Things built while you were away that need an in-game check. Launch EU4 with the
"Two Romes" mod enabled, start a **new 1444 game** (not a save), and verify each
item. Log to check: `~/.local/share/Paradox Interactive/Europa Universalis IV/logs/error.log`
(should be clean of MAX/BAT/roman/duchy/idea/reform/mission references; benign
"duchy has no monarch names" warnings are expected and harmless).

Phases 1 and 2 were already verified in-game (England dissolved, French statelets,
Wales independent, historical friend working). Everything below is new.

## Phase 3a — National ideas
- [ ] Start as **Maxima Caesariensis**: National Ideas screen shows **"Britannic Legacy"** — 2 traditions (naval morale, colonial growth) active, then 7 ideas (Classis Britannica, Coloniae, Mare Nostrum, Romanitas, Restored Eagles, Via Maritima, Britannic Dominion), all with proper names + descriptions (not raw keys), ambition "Mare Nostrum".
- [ ] Start as **Batavia**: shows **"Germanic Legions"** — military traditions + 7 ideas (Legio, Aquila, Romanization, Castra, Imperial Roads, Rhenish Trade, Germanic Legions), ambition "Roman Discipline".
- [ ] No idea-related errors in error.log.

## Phase 3b — Formation decisions (Duchy -> Kingdom -> Empire)
- [ ] As **Maxima Caesariensis**, the decision **"Proclaim the Kingdom of Britannia"** appears (greyed until you own London 236 + York 245 + Hampshire 234 + Lancashire 244 + Glamorgan 241 and total dev >= 120, not at war).
- [ ] Meeting it and taking the decision: nation becomes **Britannia**, government rank rises to **Kingdom**, and the **Britannic Legacy** national ideas are still present (they must survive the tag change).
- [ ] As Britannia, **"Restore the Roman Empire"** appears (needs total dev >= 400, 30+ cities, adm tech 15). Taking it: nation renamed **Roman Empire**, rank **Empire**, ideas still present.
- [ ] Same chain for **Batavia -> Germania -> Roman Empire** (Germania needs Holland 97 + Brabant 92 + Gelre 99 + Friesland 100).
- [ ] Both nations can independently become "Roman Empire" (no shared-tag/shared-province conflict).
- [ ] error.log clean of formation/tag references. (Quick way to test without conquering: use console `own <provid>` + `add_dev`/`tag` as needed, or just confirm the decisions show up with correct requirements text.)

<!-- new phases appended below as they are built -->

