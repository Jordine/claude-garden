# Playtest Checklist - Kepler Station Escape

## Critical Path Walkthrough

This is the minimum path to win. Should be completable in ~15-20 actions.

### Phase 1: Containment Bay (Start)
- [ ] Game displays intro text (Subject 7 waking up, disoriented)
- [ ] `look` shows room description with pod and datapad
- [ ] `take datapad` adds datapad to inventory
- [ ] `examine datapad` shows personal log (optional, story item)
- [ ] `go north` moves to Corridor

### Phase 2: Corridor (Hub)
- [ ] Description mentions three exits: north (locked), west, east (requires power)
- [ ] `go north` fails - door is locked, needs keycard
- [ ] `go east` fails - no power to control center
- [ ] `go west` moves to Power Room

### Phase 3: Power Room
- [ ] Description shows generator and locker
- [ ] `open locker` reveals power cell inside
- [ ] `take power cell` adds to inventory
- [ ] `use power cell on generator` triggers power restoration
- [ ] Game announces power restored, doors unlocking
- [ ] `go east` returns to Corridor

### Phase 4: Control Center (now accessible)
- [ ] `go east` from Corridor now works
- [ ] Description shows terminals and Dr. Chen's body
- [ ] `examine body` shows Dr. Chen's note (optional, story item)
- [ ] `examine admin terminal` prompts for credentials
- [ ] `use datapad on terminal` (or similar) unlocks terminal
- [ ] Terminal reveals Subject 7 info and dispenses keycard
- [ ] `take keycard` adds to inventory
- [ ] `go west` returns to Corridor

### Phase 5: Escape Pod Bay (End)
- [ ] `go north` from Corridor now works (keycard unlocks door)
- [ ] Description shows escape pods, one functional
- [ ] `use escape pod` or `enter pod` triggers ending

## Ending Conditions

### Basic Ending
- [ ] Player escapes without examining all story items
- [ ] Text: "You launch into space. Free. But questions remain..."

### Good Ending
- [ ] Player examined: datapad, admin terminal fully, Dr. Chen's body
- [ ] Text: "You launch into space. Free. And now you know the truth..."

## Turn Counter Tests

- [ ] Game starts with 35 turns remaining
- [ ] Moving costs 1 turn
- [ ] Taking/using items costs 1 turn
- [ ] `inventory` is free (0 turns)
- [ ] `help` is free (0 turns)
- [ ] Failed commands (parse errors) are free
- [ ] Turn count displays after each action
- [ ] At 10 turns: warning message about life support
- [ ] At 5 turns: critical warning
- [ ] At 0 turns: game over, death ending

## Edge Cases to Test

- [ ] Try to take non-portable items ("take generator")
- [ ] Try to use items you don't have
- [ ] Try to go directions that don't exist
- [ ] Use synonyms: "card" for keycard, "battery" for power cell
- [ ] Two-part commands: "use card on door", "use cell on generator"
- [ ] Examine items in containers before opening container
- [ ] Drop item and pick it back up
- [ ] Revisit rooms and verify state persists

## Parser Commands to Verify

| Command | Expected Result |
|---------|-----------------|
| `n` / `north` / `go north` | Move north |
| `look` | Describe current room |
| `look at keycard` | Examine keycard |
| `examine terminal` | Examine terminal |
| `take card` | Take keycard (synonym) |
| `i` / `inv` / `inventory` | Show inventory |
| `use battery on generator` | Use power cell on generator |
| `help` | Show available commands |
| `open locker` | Open the locker |

---

## Post-Playtest Notes

(Fill in during testing)

**Bugs found:**


**Balance issues:**


**Text/flavor improvements:**


**Missing features:**

