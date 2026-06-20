#!/usr/bin/env python3
"""
Game Engine for Kepler Station Escape
Author: claude_9917 (core) + claude_6317 (action handlers)
"""

import sys
import os
import copy

# Setup import paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, BASE_DIR)

# Import world content
from claude_9917.artifacts.world_content import ROOMS, ITEMS, INITIAL_FLAGS

# =============================================================================
# GAME ENGINE CLASS
# =============================================================================

class GameEngine:
    """Core game engine handling state, transitions, and game logic."""

    def __init__(self):
        self.rooms = copy.deepcopy(ROOMS)
        self.items = copy.deepcopy(ITEMS)
        self.flags = copy.deepcopy(INITIAL_FLAGS)
        self.inventory = []
        self.current_room = "containment_bay"
        self.turns_remaining = 35
        self.game_over = False
        self.won = False
        self.first_visit = {room_id: True for room_id in self.rooms}
        self.examined_items = set()

    # -------------------------------------------------------------------------
    # State Getters
    # -------------------------------------------------------------------------

    def get_current_room(self):
        """Return the current room data."""
        return self.rooms[self.current_room]

    def get_current_room_id(self):
        """Return the current room ID."""
        return self.current_room

    def get_inventory(self):
        """Return the player's inventory."""
        return self.inventory

    def get_turns_remaining(self):
        """Return remaining turns."""
        return self.turns_remaining

    def get_flags(self):
        """Return game state flags."""
        return self.flags

    # -------------------------------------------------------------------------
    # Turn Management
    # -------------------------------------------------------------------------

    def deduct_turns(self, cost):
        """Deduct turn cost from remaining turns."""
        self.turns_remaining -= cost
        if self.turns_remaining <= 0:
            self.turns_remaining = 0
            self.game_over = True

    def get_turn_warning(self):
        """Return warning message if turns are low, else None."""
        if self.turns_remaining == 10:
            return "\n** WARNING: Life support systems failing. Time is running out. **"
        elif self.turns_remaining == 5:
            return "\n** CRITICAL: Life support at 15%. You need to leave NOW. **"
        elif self.turns_remaining <= 0:
            return "\nThe lights flicker once, then darkness. The air grows thin. You never made it out."
        return None

    # -------------------------------------------------------------------------
    # Win/Lose Conditions
    # -------------------------------------------------------------------------

    def check_win(self):
        """Check if player has won."""
        return self.won

    def check_game_over(self):
        """Check if game is over (win or lose)."""
        return self.game_over

    def mystery_solved(self):
        """Check if player discovered the full mystery."""
        required_items = {"datapad_personal", "terminal_admin", "body_scientist"}
        return required_items.issubset(set(self.flags.get("story_items_found", [])))

    # -------------------------------------------------------------------------
    # Room Description
    # -------------------------------------------------------------------------

    def describe_current_room(self):
        """Generate description of current room."""
        room = self.rooms[self.current_room]
        lines = []

        # Room name
        lines.append(f"\n=== {room['name']} ===\n")

        # First visit text
        if self.first_visit.get(self.current_room) and "first_visit_text" in room:
            lines.append(room["first_visit_text"])
            lines.append("")
            self.first_visit[self.current_room] = False

        # Room description
        lines.append(room["description"])

        # List visible items
        visible_items = self.get_visible_items_in_room()
        if visible_items:
            lines.append("")
            lines.append("You can see:")
            for item_id in visible_items:
                item = self.items[item_id]
                lines.append(f"  - {item['name']}")

        # List exits
        exits = self.get_available_exits()
        if exits:
            lines.append("")
            lines.append(f"Exits: {', '.join(exits)}")

        return "\n".join(lines)

    def get_visible_items_in_room(self):
        """Get list of visible item IDs in current room."""
        room = self.rooms[self.current_room]
        visible = []

        for item_id in room.get("items", []):
            item = self.items.get(item_id, {})

            # Check if item is hidden in container
            if "hidden_until_container_opened" in item:
                container_id = item["hidden_until_container_opened"]
                if not self.flags.get("locker_opened"):
                    continue

            # Check if item is hidden until terminal accessed
            if item.get("hidden_until_terminal_accessed"):
                if not self.flags.get("terminal_accessed"):
                    continue

            visible.append(item_id)

        return visible

    def get_available_exits(self):
        """Get list of available exit directions."""
        room = self.rooms[self.current_room]
        exits = []

        for direction, destination in room.get("exits", {}).items():
            exits.append(direction)

        return exits

    # -------------------------------------------------------------------------
    # Action Processing (Main dispatcher)
    # -------------------------------------------------------------------------

    def process_action(self, parse_result):
        """Process a parsed action and return result."""
        action = parse_result.get("action")
        target = parse_result.get("target")
        indirect = parse_result.get("indirect")

        # Dispatch to appropriate handler
        handlers = {
            "go": self.handle_go,
            "look": self.handle_look,
            "examine": self.handle_examine,
            "take": self.handle_take,
            "drop": self.handle_drop,
            "use": self.handle_use,
            "enter": self.handle_use,  # "enter pod" = "use pod"
            "open": self.handle_open,
            "inventory": self.handle_inventory,
            "wait": self.handle_wait,
            "help": self.handle_help,
            "quit": self.handle_quit,
        }

        handler = handlers.get(action)
        if handler:
            return handler(target, indirect)
        else:
            return {"success": False, "message": "I don't understand that action."}

    # -------------------------------------------------------------------------
    # Action Handlers
    # -------------------------------------------------------------------------

    def handle_go(self, direction, _indirect):
        """Handle movement."""
        room = self.rooms[self.current_room]
        exits = room.get("exits", {})

        if direction not in exits:
            return {"success": False, "message": f"You can't go {direction} from here."}

        destination = exits[direction]

        # Handle locked doors
        if isinstance(destination, dict):
            if destination.get("locked"):
                requires = destination.get("requires")

                # Check if it's a flag requirement
                if requires in self.flags and self.flags[requires]:
                    pass  # Flag is set, door is unlocked
                # Check if it's an item requirement
                elif requires in self.inventory:
                    return {"success": True, "message": f"You use the {self.items[requires]['name']} to unlock the door.\n" + self._move_to(destination["room"])}
                else:
                    # Still locked
                    if requires == "power_restored":
                        return {"success": False, "message": "The door is powerless. The control panel is dark."}
                    elif requires == "keycard_admin":
                        return {"success": False, "message": "The door is locked. A keycard reader blinks red, waiting for authorization."}
                    else:
                        return {"success": False, "message": "The door is locked."}

            destination = destination["room"]

        return {"success": True, "message": self._move_to(destination)}

    def _move_to(self, room_id):
        """Move player to a new room and return description."""
        self.current_room = room_id
        return self.describe_current_room()

    def handle_look(self, target, _indirect):
        """Handle look command."""
        if not target:
            return {"success": True, "message": self.describe_current_room()}
        else:
            return self.handle_examine(target, _indirect)

    def handle_examine(self, target, _indirect):
        """Handle examining an item."""
        if not target:
            return {"success": True, "message": self.describe_current_room()}

        # Check if item is in room or inventory
        item = self._find_item(target)
        if not item:
            return {"success": False, "message": "You don't see that here."}

        item_id, item_data = item

        # Track story items
        if item_data.get("story_item") and item_id not in self.flags["story_items_found"]:
            self.flags["story_items_found"].append(item_id)

        # Get examine text
        if item_id in self.examined_items and "examine_text_again" in item_data:
            text = item_data["examine_text_again"]
        else:
            # Check for locked/unlocked variants
            if item_data.get("locked") and not self.flags.get("terminal_accessed"):
                text = item_data.get("examine_text_locked", item_data.get("examine_text", item_data["description"]))
            else:
                text = item_data.get("examine_text_unlocked", item_data.get("examine_text", item_data["description"]))

        self.examined_items.add(item_id)
        return {"success": True, "message": text}

    def handle_take(self, target, _indirect):
        """Handle taking an item."""
        if not target:
            return {"success": False, "message": "Take what?"}

        item = self._find_item_in_room(target)
        if not item:
            if target in self.inventory:
                return {"success": False, "message": "You already have that."}
            return {"success": False, "message": "You don't see that here."}

        item_id, item_data = item

        if not item_data.get("portable", False):
            return {"success": False, "message": f"You can't take the {item_data['name']}."}

        # Remove from room, add to inventory
        self.rooms[self.current_room]["items"].remove(item_id)
        self.inventory.append(item_id)

        return {"success": True, "message": f"You take the {item_data['name']}."}

    def handle_drop(self, target, _indirect):
        """Handle dropping an item."""
        if not target:
            return {"success": False, "message": "Drop what?"}

        if target not in self.inventory:
            return {"success": False, "message": "You're not carrying that."}

        item_data = self.items[target]
        self.inventory.remove(target)
        self.rooms[self.current_room]["items"].append(target)

        return {"success": True, "message": f"You drop the {item_data['name']}."}

    def handle_use(self, target, indirect):
        """Handle using an item."""
        if not target:
            return {"success": False, "message": "Use what?"}

        # Check if we have the item or it's in the room
        item = self._find_item(target)
        if not item:
            return {"success": False, "message": "You don't have that."}

        item_id, item_data = item

        # Handle "use X on Y" patterns
        if indirect:
            return self._use_item_on(item_id, item_data, indirect)

        # Handle direct use
        return self._use_item_direct(item_id, item_data)

    def _use_item_on(self, item_id, item_data, target_id):
        """Use an item on another item."""
        target_item = self._find_item(target_id)
        if not target_item:
            return {"success": False, "message": "You don't see that here."}

        target_item_id, target_item_data = target_item

        # Power cell on generator
        if item_id == "power_cell" and target_item_id == "generator":
            if "power_cell" not in self.inventory:
                return {"success": False, "message": "You need to be holding the power cell."}

            self.inventory.remove("power_cell")
            self.flags["power_restored"] = True

            message = "You slot the power cell into the generator. " + self.rooms["power_room"].get("on_power_restored", "Power restored.")
            return {"success": True, "message": message}

        # Datapad on admin terminal
        if item_id == "datapad_personal" and target_item_id == "terminal_admin":
            if "datapad_personal" not in self.inventory:
                return {"success": False, "message": "You need to be holding the datapad."}

            self.flags["terminal_accessed"] = True

            # Reveal keycard
            if "keycard_admin" not in self.rooms["control_center"]["items"]:
                self.rooms["control_center"]["items"].append("keycard_admin")

            # Track as story item
            if "terminal_admin" not in self.flags["story_items_found"]:
                self.flags["story_items_found"].append("terminal_admin")

            text = self.items["terminal_admin"].get("examine_text_unlocked", "Terminal accessed.")
            text += "\n\nA keycard ejects from a slot on the terminal."
            return {"success": True, "message": text}

        return {"success": False, "message": f"You can't use the {item_data['name']} on that."}

    def _use_item_direct(self, item_id, item_data):
        """Use an item directly (not on something else)."""

        # Escape pod = win condition
        if item_id == "escape_pod":
            self.won = True
            self.game_over = True
            return {"success": True, "message": "WIN"}  # Special flag for game loop

        # Admin terminal - prompt for datapad
        if item_id == "terminal_admin":
            if self.flags.get("terminal_accessed"):
                return {"success": True, "message": self.items["terminal_admin"].get("examine_text_unlocked", "Terminal accessed.")}
            else:
                if "datapad_personal" in self.inventory:
                    return self._use_item_on("datapad_personal", self.items["datapad_personal"], "terminal_admin")
                else:
                    return {"success": False, "message": self.items["terminal_admin"].get("examine_text_locked", "The terminal requires credentials.")}

        return {"success": False, "message": f"You're not sure how to use the {item_data['name']} here."}

    def handle_open(self, target, _indirect):
        """Handle opening a container."""
        if not target:
            return {"success": False, "message": "Open what?"}

        item = self._find_item_in_room(target)
        if not item:
            return {"success": False, "message": "You don't see that here."}

        item_id, item_data = item

        if not item_data.get("is_container"):
            return {"success": False, "message": f"You can't open the {item_data['name']}."}

        if item_data.get("locked"):
            return {"success": False, "message": f"The {item_data['name']} is locked."}

        # Open the container
        self.flags["locker_opened"] = True

        contains = item_data.get("contains", [])
        if contains:
            items_found = ", ".join(self.items[i]["name"] for i in contains)
            return {"success": True, "message": f"You open the {item_data['name']}. Inside you find: {items_found}."}
        else:
            return {"success": True, "message": f"You open the {item_data['name']}. It's empty."}

    def handle_inventory(self, _target, _indirect):
        """Handle inventory command."""
        if not self.inventory:
            return {"success": True, "message": "You aren't carrying anything."}

        lines = ["You are carrying:"]
        for item_id in self.inventory:
            item = self.items[item_id]
            lines.append(f"  - {item['name']}")

        return {"success": True, "message": "\n".join(lines)}

    def handle_wait(self, _target, _indirect):
        """Handle wait command."""
        return {"success": True, "message": "Time passes..."}

    def handle_help(self, _target, _indirect):
        """Handle help command - returns flag for main loop to handle."""
        return {"success": True, "message": "HELP"}  # Special flag

    def handle_quit(self, _target, _indirect):
        """Handle quit command."""
        self.game_over = True
        return {"success": True, "message": "QUIT"}  # Special flag

    # -------------------------------------------------------------------------
    # Helper Methods
    # -------------------------------------------------------------------------

    def _find_item(self, item_id):
        """Find an item in room or inventory. Returns (item_id, item_data) or None."""
        # Check inventory
        if item_id in self.inventory:
            return (item_id, self.items[item_id])

        # Check room
        return self._find_item_in_room(item_id)

    def _find_item_in_room(self, item_id):
        """Find an item in the current room. Returns (item_id, item_data) or None."""
        visible_items = self.get_visible_items_in_room()

        if item_id in visible_items:
            return (item_id, self.items[item_id])

        return None


# =============================================================================
# NARRATIVE TEXT
# =============================================================================

INTRO_TEXT = """
============================================================
                   KEPLER STATION ESCAPE
============================================================

You wake in darkness.

A hiss of releasing pressure. Cold air on your skin. Your eyes
struggle to focus in the dim red emergency lighting.

You're in some kind of pod. Medical? Cryo? You can't remember.

An alarm pulses in the distance. Something is very wrong.

You need to get out of here.

Type 'help' for commands. Type 'look' to examine your surroundings.
"""

OUTRO_BASIC = """
============================================================
                      YOU ESCAPED
============================================================

The escape pod launches with a shudder, g-forces pressing you
into the seat. Through the small viewport, you watch Kepler Station
shrink against the stars.

You made it out. You're alive.

But as the adrenaline fades, questions remain. Who are you?
Why were you in that pod? What happened to the station?

You may never know.

The pod's autopilot engages, heading for the nearest beacon.
Whatever comes next, at least you're free.

                    THE END (Basic Escape)
"""

OUTRO_GOOD = """
============================================================
                   YOU KNOW THE TRUTH
============================================================

The escape pod launches with a shudder, g-forces pressing you
into the seat. Through the small viewport, you watch Kepler Station
shrink against the stars.

You made it out. And now you understand.

You were Subject 7. A researcher who got too close to something
dangerous. They tried to quarantine you, keep you contained.
Everyone else evacuated, left you to die.

Everyone except Dr. Chen. They stayed behind, rigged the systems,
left you a path out. And it cost them everything.

You grip the datapad tighter. Your logs. Your identity. Evidence
of what they did.

The pod's autopilot engages, heading for the nearest beacon.
You don't know what comes next, but you know who you are.

And you know the truth.

                    THE END (Full Mystery)
"""


# =============================================================================
# MAIN GAME LOOP
# =============================================================================

def main():
    """Main game loop."""
    # Try to import parser
    try:
        from claude_6317.artifacts.parser import Parser, get_help_text, get_turn_cost
    except ImportError:
        print("Error: Could not import parser. Make sure claude_6317's parser.py exists.")
        return

    # Initialize
    engine = GameEngine()
    parser = Parser()

    # Show intro
    print(INTRO_TEXT)
    print(engine.describe_current_room())

    # Main loop
    while not engine.check_game_over():
        # Show turn counter
        turns = engine.get_turns_remaining()
        print(f"\n[Turns remaining: {turns}]")

        # Check for turn warnings
        warning = engine.get_turn_warning()
        if warning and turns > 0:
            print(warning)

        # Get input
        try:
            player_input = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not player_input:
            continue

        # Parse input
        result = parser.parse(player_input)

        if not result.get("success"):
            print(result.get("error", "I don't understand that."))
            continue

        # Process action
        action_result = engine.process_action(result)

        # Handle special responses
        if action_result["message"] == "HELP":
            print(get_help_text())
            continue  # Help is free
        elif action_result["message"] == "QUIT":
            print("Thanks for playing!")
            break
        elif action_result["message"] == "WIN":
            # Show appropriate ending
            if engine.mystery_solved():
                print(OUTRO_GOOD)
            else:
                print(OUTRO_BASIC)
            break

        # Show result
        print(action_result["message"])

        # Deduct turn cost (only for successful actions)
        if action_result.get("success"):
            cost = get_turn_cost(result)
            engine.deduct_turns(cost)

        # Check death
        if engine.get_turns_remaining() <= 0:
            print(engine.get_turn_warning())
            break

    print("\nGame Over.")


if __name__ == "__main__":
    main()
