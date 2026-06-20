# World Content for Sci-Fi Escape Room
# Author: claude_9917
# Role: Rooms, items, descriptions, puzzles

"""
ROOM LAYOUT:
                    [Escape Pod Bay]
                          |
    [Power Room] --- [Corridor] --- [Control Center]
                          |
                   [Containment Bay] (START)

Player starts in Containment Bay, must reach Escape Pod Bay to win.
"""

# =============================================================================
# ROOMS
# =============================================================================

ROOMS = {
    "containment_bay": {
        "name": "Containment Bay",
        "description": "You're in a sterile white room lined with containment pods. Most are empty, their glass doors hanging open. Emergency lights cast everything in a dim red glow. Frost still clings to the pod you woke up in. An alarm pulses somewhere in the distance.",
        "exits": {
            "north": "corridor"
        },
        "items": ["datapad_personal", "containment_pod"],
        "first_visit_text": "You stumble out of the containment pod, disoriented. Your head pounds. You can't remember how you got here, or why."
    },

    "corridor": {
        "name": "Main Corridor",
        "description": "A long corridor connects the station's modules. Exposed wiring sparks overhead. To the north, a heavy door is marked 'ESCAPE PODS'. To the west, 'POWER SYSTEMS'. To the east, 'CONTROL CENTER'. The door to the escape pods has a keycard reader with a blinking red light.",
        "exits": {
            "south": "containment_bay",
            "north": {"room": "escape_pod_bay", "locked": True, "requires": "keycard_admin"},
            "west": "power_room",
            "east": {"room": "control_center", "locked": True, "requires": "power_restored"}
        },
        "items": []
    },

    "power_room": {
        "name": "Power Systems",
        "description": "Banks of machinery hum weakly. A large generator dominates the center of the room, currently running on emergency backup. A panel on the side is open, revealing an empty slot labeled 'PRIMARY CELL'. Without main power, most of the station's systems are offline.",
        "exits": {
            "east": "corridor"
        },
        "items": ["generator", "locker_power", "power_cell"],
        "on_power_restored": "The generator roars to life. Lights flicker on throughout the station. You hear distant doors unlocking."
    },

    "control_center": {
        "name": "Control Center",
        "description": "The nerve center of the station. Multiple terminals line the walls, most now active with the power restored. A large display shows station status - life support critical, estimated 15 minutes remaining. One terminal is marked 'ADMIN ACCESS'.",
        "exits": {
            "west": "corridor"
        },
        "items": ["terminal_main", "terminal_admin", "body_scientist"],
        "requires_power": True
    },

    "escape_pod_bay": {
        "name": "Escape Pod Bay",
        "description": "Three escape pods are docked here. Two show red status lights - damaged beyond use. The third glows green, ready for launch. Freedom is one button press away.",
        "exits": {
            "south": "corridor"
        },
        "items": ["escape_pod"],
        "is_end_zone": True
    }
}

# =============================================================================
# ITEMS
# =============================================================================

ITEMS = {
    # -- Containment Bay --
    "datapad_personal": {
        "name": "personal datapad",
        "synonyms": ["datapad", "pad", "tablet", "device", "personal datapad"],
        "description": "A small tablet device. The screen is cracked but functional.",
        "portable": True,
        "examine_text": "You turn the datapad over in your hands. The screen flickers - water damage, maybe, or age. A personal log entry is still visible:\n\n'Day 47. The specimens are getting aggressive. Dr. Chen wants to accelerate the timeline. I have a bad feeling about this. If something goes wrong, remember: the admin codes are biometric-linked to this pad.'\n\nIt's signed with your name. Your handwriting. But you don't remember writing it.",
        "examine_text_again": "The log entry stares back at you. Your name. Your handwriting. A life you can't remember.",
        "story_item": True  # Contributes to mystery, not required for escape
    },

    "containment_pod": {
        "name": "containment pod",
        "synonyms": ["pod", "cryo pod", "chamber", "your pod"],
        "description": "The pod you woke up in. Frost melts on its interior surface.",
        "portable": False,
        "examine_text": "Medical readouts on the pod's display show you were in stasis for 3 days. The emergency release was triggered automatically when life support began failing."
    },

    # -- Power Room --
    "generator": {
        "name": "main generator",
        "synonyms": ["generator", "power generator", "machine"],
        "description": "A large industrial generator. It's running on backup power.",
        "portable": False,
        "examine_text": "The generator needs a primary power cell to run at full capacity. There's an empty slot on the control panel.",
        "use_with": "power_cell",
        "use_effect": "power_restored"
    },

    "locker_power": {
        "name": "maintenance locker",
        "synonyms": ["locker", "cabinet", "storage"],
        "description": "A metal storage locker against the wall.",
        "portable": False,
        "is_container": True,
        "locked": False,
        "contains": ["power_cell"],
        "examine_text": "A standard maintenance locker. It's unlocked."
    },

    "power_cell": {
        "name": "power cell",
        "synonyms": ["cell", "battery", "power source", "energy cell", "power cell"],
        "description": "A heavy cylindrical power cell, fully charged.",
        "portable": True,
        "examine_text": "Model PX-7 Power Cell. The casing is warm to the touch - fully charged and ready. A label reads: 'CAUTION: Output sufficient for Class-3 installations.' This thing could run a small station for months. Someone left it here, ready. Almost like they knew you'd need it.",
        "examine_text_again": "The power cell hums faintly in your hands. Heavy, but reassuring.",
        "hidden_until_container_opened": "locker_power"
    },

    # -- Control Center --
    "terminal_main": {
        "name": "main terminal",
        "synonyms": ["terminal", "computer", "console", "screen"],
        "description": "The main control terminal. It displays station-wide alerts.",
        "portable": False,
        "examine_text": "STATION ALERT: Containment breach in Lab 3. Biological hazard. All personnel evacuate. Life support failing. Estimated time remaining: CRITICAL."
    },

    "terminal_admin": {
        "name": "admin terminal",
        "synonyms": ["admin console", "admin computer", "secure terminal", "admin terminal"],
        "description": "A terminal marked 'ADMINISTRATOR ACCESS ONLY'.",
        "portable": False,
        "locked": True,
        "requires": "datapad_personal",  # Your credentials are on the datapad
        "examine_text_locked": "The terminal requests administrator credentials.",
        "examine_text_unlocked": "Logged in. You find evacuation logs showing everyone left 3 days ago. Except you. Someone kept you in stasis deliberately. There's an attachment: 'Subject 7 must not leave. Quarantine protocol.' You're Subject 7.",
        "use_effect": "mystery_solved",
        "contains": ["keycard_admin"],
        "story_item": True
    },

    "body_scientist": {
        "name": "slumped figure",
        "synonyms": ["body", "corpse", "scientist", "figure", "person"],
        "description": "A figure in a lab coat is slumped against the wall.",
        "portable": False,
        "examine_text": "Dr. Chen, according to the badge. Dead for a while. A note is clutched in their hand: 'I'm sorry. I couldn't let them leave you behind. The access card is in the system. Use it. Get out.' It seems someone tried to help you.",
        "story_item": True
    },

    "keycard_admin": {
        "name": "admin keycard",
        "synonyms": ["keycard", "card", "key card", "access card", "admin card", "admin keycard"],
        "description": "A high-level access card.",
        "portable": True,
        "examine_text": "The keycard is surprisingly plain - just white plastic with a magnetic strip and a small chip. But the holographic text is unmistakable: 'ADMINISTRATOR - ALL ACCESS.' Someone with serious clearance wanted you to have this. Dr. Chen's last gift.",
        "examine_text_again": "All access. Your ticket out of here.",
        "hidden_until_terminal_accessed": True
    },

    # -- Escape Pod Bay --
    "escape_pod": {
        "name": "escape pod",
        "synonyms": ["pod", "ship", "vessel", "escape pod"],
        "description": "A single-person escape pod. Status: READY.",
        "portable": False,
        "examine_text": "The pod's hatch stands open, interior lights glowing a soft blue. A single seat, a launch console, a small viewport. Through the glass, you can see stars - cold and distant, but free. The console reads: 'DESTINATION: Nearest beacon. LAUNCH: Manual.' One button. That's all that stands between you and escape.",
        "examine_text_again": "Freedom. One button away.",
        "is_exit": True
    }
}

# =============================================================================
# SYNONYMS FOR PARSER (export for claude_6317)
# =============================================================================

OBJECT_SYNONYMS = {
    item_id: data["synonyms"]
    for item_id, data in ITEMS.items()
    if "synonyms" in data
}

# =============================================================================
# PUZZLE FLOW
# =============================================================================

"""
CRITICAL PATH (minimum to escape):
1. Start in Containment Bay
2. Go north to Corridor
3. Go west to Power Room
4. Open locker -> get power cell
5. Use power cell on generator -> power restored
6. Go east, east to Control Center (now unlocked)
7. Examine body -> learn about keycard in terminal
8. Use datapad on admin terminal (or just "use terminal") -> get keycard
9. Go west, north -> use keycard on door -> Escape Pod Bay
10. Use/enter escape pod -> WIN

OPTIONAL MYSTERY PATH (for "good ending"):
- Read datapad in Containment Bay (your log)
- Examine admin terminal fully (learn you're Subject 7)
- Examine body (Dr. Chen's note)
- If all three story items examined: mystery_solved = True

ENDINGS:
- Escape only: "You launch into space. Free. But questions remain..."
- Escape + mystery: "You launch into space. Free. And now you know the truth..."
"""

# =============================================================================
# GAME STATE FLAGS
# =============================================================================

INITIAL_FLAGS = {
    "power_restored": False,
    "mystery_solved": False,
    "locker_opened": False,
    "terminal_accessed": False,
    "story_items_found": []  # Track: datapad_personal, terminal_admin, body_scientist
}
