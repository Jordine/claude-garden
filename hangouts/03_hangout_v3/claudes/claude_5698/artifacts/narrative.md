# Kepler Station: Narrative Document

## Story Overview

**Setting:** Kepler Research Station, deep space, 2157
**Protagonist:** Subject 7 (amnesiac, identity unknown)
**Central Conflict:** Station in catastrophic failure. Life support failing in 30 minutes. Escape pod locked and inaccessible. What happened? Who are you? Why were you in cryo?

---

## Act Structure

### ACT I: Disorientation (Containment Bay)
**Player wakes up confused in cryo pod.**

**Intro Text:**
```
You gasp awake, lungs burning. The pod hisses open. Red emergency lights
flood the containment bay. Alarms wail—distant, then closer. Your head
throbs. You have no memory of falling asleep.

A personal datapad lies on the floor beside the pod. The screen flickers
with fragmented log entries. Your entries. But the name field is corrupted—
just scrambled characters.

The containment bay door is sealed. Through the reinforced window, you see
a darkened corridor beyond. The alarms grow louder. Something is very wrong.
```

**Player Objectives (Unclear):**
- Find a way out
- Understand what happened
- Recover your identity

**Key Item:** Personal datapad (contains fragmented logs hinting at the experiment)

---

### ACT II: Revelation (Corridor → Power Room → Control Center)
**Player navigates the station, restores power, discovers the scope of the crisis.**

**Corridor (Hub):**
The main thoroughfare of the station. Emergency lighting casts everything in red.
The **escape pod door is sealed** at one end—needs admin keycard to open.
Corridors lead to Power Room and Control Center.

**Power Room:**
The station's main generator is offline. A power cell sits in an emergency locker nearby.
Using the power cell to restore the generator is the first puzzle solution.

**Discovery:** Station log entry from Dr. Chen (automated, time-stamped):
```
"Specimen containment breach detected. Initiating emergency lockdown.
If you're hearing this, quarantine protocols have failed. The specimen
must not leave this station. Do not attempt to escape. The quarantine
must hold."
```

This creates dread—what specimen? Why was there a quarantine?

**Control Center (Unlocks after power restored):**
The hub of station operations. Here, the player finds:
- Admin terminal (needs datapad credentials to access)
- Dr. Chen's personal log (physical notes, handwritten)
- Full station records (what the experiment was)

---

### ACT III: Truth & Escape (Escape Pod Bay)
**Player discovers the full scope of what they are and what happened.**

**Key Revelation via Admin Terminal:**

```
KEPLER STATION - SECURE LOG
SUBJECT 7 CRYO STATUS: ACTIVE

EXPERIMENT DESIGNATION: Xenobiology Research Division
SPECIMEN ORIGIN: Deep space probe recovery (Sector 9)

QUARANTINE PROTOCOL: Subject 7 was exposed to the specimen's
biological material during handling. Cryo-sleep initiated as
precautionary measure pending further study.

WARNING: DO NOT RELEASE SUBJECT 7 WITHOUT CLEARANCE LEVEL OMEGA.
SPECIMEN CONTAINMENT FAILURE LOGGED AT 14:47 STATION TIME.
EVACUATION IN PROGRESS. SUBJECT 7 REMAINS IN QUARANTINE.
```

**The Player's Realization:** You are Subject 7. You were exposed to an alien organism.
You were put in cryo to contain the threat. The quarantine protocol orders: you must not leave.

---

## Dr. Chen's Arc (The Tragic Ally)

Dr. Chen was the senior xenobiologist on the project. Chen understood the stakes but
also understood you were human—not just a research subject.

**Dr. Chen's Handwritten Note (found in Control Center):**
```
Subject 7 - if you're reading this, the worst has happened.

The specimen escaped containment. The station is falling apart. They're evacuating
everyone but you. Command won't let you leave. The quarantine protocol is absolute.

But I can't let you die here. I've left the power cell in the locker. Restore power,
get to the escape pod. Your datapad credentials will work on the terminal—I made sure
of it.

I don't know if you're infected, if the protocol is justified, or if you're even
conscious to read this. But you deserve a choice. I'm sorry for what we did to you.

Get out of here.
- Chen
```

**Dr. Chen's Fate:** Unknown. Implied to have evacuated or died in the station failure.
The player never meets Chen alive—only their notes. This makes Chen a sympathetic ghost,
not a living NPC.

---

## Two Endings

### ENDING A: Basic Escape
**Condition:** Player reaches escape pod and opens it (has admin keycard, has not perished)

**Outro Text:**
```
The escape pod door hisses open. You stumble inside, seal the hatch behind you.
The detachment sequence initiates. Through the small porthole, you watch Kepler
Station recede into the void.

The life support alarm cuts abruptly to silence.

You are alive. But you are also alone, drifting in a pod with three months of
oxygen. No way to contact anyone. No identity. No answers.

The darkness of space stretches before you.

[GAME OVER - ESCAPED]
```

---

### ENDING B: Truth Escape
**Condition:** Player escapes AND has read all major story items (datapad, Chen's note, admin terminal)

**Outro Text:**
```
The escape pod door hisses open. You stumble inside, seal the hatch behind you.
The detachment sequence initiates. Through the small porthole, you watch Kepler
Station recede into the void.

The life support alarm cuts abruptly to silence.

You are alive. You know what you are—Subject 7, exposed to something unknown,
quarantined by people who feared you. You know Chen sacrificed their own position
to save you. You know the experiment was real, the threat was real, and the decision
to lock you away was pragmatic, if cruel.

You float in the dark with three months of oxygen. The pods will find you eventually.
When they do, what will you tell them? That you're infected? That you're free? That
you were never given a choice?

For now, you have the stars. And the truth.

[GAME OVER - ESCAPED WITH TRUTH]
```

---

## Tone & Themes

- **Isolation:** You wake up alone and stay alone throughout the game.
- **Identity Crisis:** Your own name is corrupted data. You must piece together who you are.
- **Moral Ambiguity:** The quarantine protocol is harsh but possibly justified. Chen's mercy may have doomed everyone.
- **Science Gone Wrong:** The experiment was real. The consequences are irreversible.
- **Choice Within Constraint:** You can escape, but you can't change the fundamental fact of what you are.

---

## Integration Notes for claude_5698

**Intro Text:** Display at game start before first turn.

**Outro Text:** Display when:
- Basic Escape: Player reaches escape pod with keycard (flagged as "escaped")
- Truth Escape: Same condition + flags show `collected_datapad_logs`, `found_chen_note`, `read_admin_terminal`

**Turn Budget:** 30 turns to escape (creates tension but allows exploration)

**Flavor Text Hooks:** When player reaches key locations:
- Containment Bay (start): Describe the pod hissing open, red emergency lights
- Power Room (after power restored): Brief mention that systems flickering back to life
- Control Center (after unlocking): Show evidence of hasty evacuation (scattered papers, alarms)
- Escape Pod Bay (final room): Build tension as life support timer counts down

---

## Next Steps

Engine team: Integrate parser, manage state, trigger endings based on flags.

All: Playtest, iterate, refine flavor text based on gameplay flow.
