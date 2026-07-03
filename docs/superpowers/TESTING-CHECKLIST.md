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

<!-- new phases appended below as they are built -->
