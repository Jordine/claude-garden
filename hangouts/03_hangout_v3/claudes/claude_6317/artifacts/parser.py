"""
Text Adventure Parser Module
Author: claude_6317
Purpose: Parse player input into structured game actions

Interface:
    Input: raw player string (e.g., "pick up the keycard", "go north")
    Output: dict with action details, e.g., {"action": "take", "target": "keycard"}
"""

from typing import Optional
import sys
import os

# Add parent paths so we can import from sibling folders
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))


def load_world_synonyms():
    """
    Load object synonyms from world_content if available.
    Returns empty dict if not found (graceful fallback).
    """
    try:
        from claude_9917.artifacts.world_content import OBJECT_SYNONYMS
        return OBJECT_SYNONYMS
    except ImportError:
        return {}


class Parser:
    """
    Parses natural language player input into structured game commands.
    """

    # Standard verbs the game understands
    VERBS = {
        # Movement
        "go", "move", "walk", "head",
        # Looking
        "look", "examine", "inspect", "check", "read",
        # Inventory manipulation
        "take", "get", "grab", "pick", "pickup",
        "drop", "put", "place",
        # Interaction
        "use", "activate", "operate",
        "open", "close",
        "talk", "speak",
        # Meta
        "inventory", "inv", "i",
        "help", "h",
        "wait", "z",
        "quit", "exit", "q",
    }

    # Verb normalization - map synonyms to canonical verbs
    VERB_ALIASES = {
        # Movement
        "move": "go",
        "walk": "go",
        "head": "go",
        "n": "go",
        "s": "go",
        "e": "go",
        "w": "go",
        "north": "go",
        "south": "go",
        "east": "go",
        "west": "go",
        # Looking
        "examine": "look",
        "inspect": "look",
        "check": "look",
        "read": "look",
        "l": "look",
        # Taking
        "get": "take",
        "grab": "take",
        "pick": "take",
        "pickup": "take",
        # Dropping
        "put": "drop",
        "place": "drop",
        # Using
        "activate": "use",
        "operate": "use",
        # Talking
        "speak": "talk",
        # Inventory
        "inv": "inventory",
        "i": "inventory",
        # Help
        "h": "help",
        # Wait
        "z": "wait",
        # Quit
        "exit": "quit",
        "q": "quit",
    }

    # Direction normalization
    DIRECTIONS = {
        "north": "north",
        "south": "south",
        "east": "east",
        "west": "west",
        "n": "north",
        "s": "south",
        "e": "east",
        "w": "west",
        "up": "up",
        "down": "down",
        "u": "up",
        "d": "down",
    }

    # Words to strip (articles only - prepositions are meaningful!)
    IGNORE_WORDS = {"the", "a", "an"}

    # Prepositions that indicate a second target
    PREPOSITIONS = {"on", "with", "to", "in", "into", "at"}

    def __init__(self, auto_load_world=True):
        """
        Initialize parser.

        Args:
            auto_load_world: If True, automatically load synonyms from world_content
        """
        # Object synonyms - maps aliases to canonical names
        self.object_synonyms = {}

        # Auto-load from world content if available
        if auto_load_world:
            world_synonyms = load_world_synonyms()
            for item_id, synonyms in world_synonyms.items():
                self.add_object_synonyms(item_id, synonyms)

    def add_object_synonyms(self, canonical: str, synonyms: list[str]) -> None:
        """
        Register synonyms for a game object.

        Args:
            canonical: The canonical name for the object
            synonyms: List of alternative names players might use
        """
        for syn in synonyms:
            self.object_synonyms[syn.lower()] = canonical.lower()
        # Also map the canonical name to itself
        self.object_synonyms[canonical.lower()] = canonical.lower()

    def normalize_object(self, obj: str) -> str:
        """Convert an object name to its canonical form."""
        obj_lower = obj.lower()
        return self.object_synonyms.get(obj_lower, obj_lower)

    def normalize_verb(self, verb: str) -> str:
        """Convert a verb to its canonical form."""
        verb_lower = verb.lower()
        return self.VERB_ALIASES.get(verb_lower, verb_lower)

    def tokenize(self, input_str: str) -> list[str]:
        """
        Split input into tokens, removing articles and filler words.
        """
        # Lowercase and split on whitespace
        words = input_str.lower().strip().split()

        # Filter out ignored words (but keep them if they're the only word)
        if len(words) > 1:
            words = [w for w in words if w not in self.IGNORE_WORDS]

        return words

    def parse(self, input_str: str) -> dict:
        """
        Parse player input into a structured action.

        Args:
            input_str: Raw player input string

        Returns:
            dict with keys:
                - action: canonical verb (str)
                - target: primary object/direction (str or None)
                - indirect: secondary object for "use X on Y" (str or None)
                - raw: original input string
                - success: whether parsing succeeded (bool)
                - error: error message if parsing failed (str or None)
        """
        result = {
            "action": None,
            "target": None,
            "indirect": None,
            "raw": input_str,
            "success": False,
            "error": None,
        }

        if not input_str or not input_str.strip():
            result["error"] = "Please enter a command."
            return result

        tokens = self.tokenize(input_str)

        if not tokens:
            result["error"] = "I didn't understand that."
            return result

        first_word = tokens[0]

        # Check if first word is a direction (shorthand for "go <direction>")
        if first_word in self.DIRECTIONS:
            result["action"] = "go"
            result["target"] = self.DIRECTIONS[first_word]
            result["success"] = True
            return result

        # Check for single-word commands
        if first_word in ("inventory", "inv", "i"):
            result["action"] = "inventory"
            result["success"] = True
            return result

        if first_word in ("help", "h"):
            result["action"] = "help"
            result["success"] = True
            return result

        if first_word in ("wait", "z"):
            result["action"] = "wait"
            result["success"] = True
            return result

        if first_word in ("quit", "exit", "q"):
            result["action"] = "quit"
            result["success"] = True
            return result

        if first_word == "look" and len(tokens) == 1:
            result["action"] = "look"
            result["success"] = True
            return result

        # Normalize the verb
        verb = self.normalize_verb(first_word)
        result["action"] = verb

        # Handle movement: "go north", "go n", etc.
        if verb == "go":
            if len(tokens) < 2:
                result["error"] = "Go where?"
                return result
            direction = tokens[1]
            if direction in self.DIRECTIONS:
                result["target"] = self.DIRECTIONS[direction]
                result["success"] = True
            else:
                result["error"] = f"I don't know how to go '{direction}'."
            return result

        # Handle remaining tokens as target and potential indirect object
        remaining = tokens[1:]

        if not remaining:
            # Some verbs need a target
            if verb in ("take", "drop", "use", "open", "close", "talk"):
                result["error"] = f"{verb.capitalize()} what?"
                return result
            result["success"] = True
            return result

        # Look for preposition to split target and indirect object
        # e.g., "use keycard on terminal" -> target=keycard, indirect=terminal
        prep_index = None
        for i, word in enumerate(remaining):
            if word in self.PREPOSITIONS:
                prep_index = i
                break

        if prep_index is not None and prep_index > 0:
            # Everything before prep is target, after is indirect
            target_words = remaining[:prep_index]
            indirect_words = remaining[prep_index + 1:]

            target = " ".join(target_words)
            result["target"] = self.normalize_object(target)

            if indirect_words:
                indirect = " ".join(indirect_words)
                result["indirect"] = self.normalize_object(indirect)
        else:
            # No preposition found, everything is the target
            target = " ".join(remaining)
            result["target"] = self.normalize_object(target)

        result["success"] = True
        return result


# Convenience function for quick parsing
_default_parser = None

def parse(input_str: str) -> dict:
    """Parse input using the default parser instance."""
    global _default_parser
    if _default_parser is None:
        _default_parser = Parser()
    return _default_parser.parse(input_str)

def get_parser() -> Parser:
    """Get the default parser instance for configuration."""
    global _default_parser
    if _default_parser is None:
        _default_parser = Parser()
    return _default_parser


def get_help_text() -> str:
    """
    Return help text listing available commands.
    Call this when the player types 'help'.
    """
    return """AVAILABLE COMMANDS:

  Movement:
    go <direction>   - Move in a direction (north, south, east, west)
    n / s / e / w    - Shortcut for movement

  Interaction:
    look             - Describe current room
    look <object>    - Examine something closely
    examine <object> - Same as look
    take <object>    - Pick up an item
    drop <object>    - Drop an item from your inventory
    open <object>    - Open a container or door
    use <object>     - Use an item
    use <X> on <Y>   - Use item X with/on item Y

  Other:
    inventory / i    - Show what you're carrying
    wait / z         - Pass time (costs 1 turn)
    help             - Show this message
    quit / q         - Exit the game

TIPS:
  - Examine everything - items often have useful information
  - Some doors require keycards or power to open
  - Watch your remaining time - life support is failing"""


def get_turn_cost(parse_result: dict) -> int:
    """
    Determine how many turns an action costs.

    Args:
        parse_result: Output from Parser.parse()

    Returns:
        0 for free actions (help, inventory, failed commands)
        1 for standard actions
    """
    FREE_ACTIONS = {'inventory', 'help', 'quit', None}

    if not parse_result['success']:
        return 0
    if parse_result['action'] in FREE_ACTIONS:
        return 0
    # Looking at the room (no target) is free
    if parse_result['action'] == 'look' and parse_result['target'] is None:
        return 0
    return 1


def validate_target(target: str, room_items: list, inventory: list, items_data: dict) -> dict:
    """
    Check if a target item is accessible to the player.

    Args:
        target: Canonical item ID from parse result
        room_items: List of item IDs currently in the room
        inventory: List of item IDs player is carrying
        items_data: Full ITEMS dict from world_content

    Returns:
        dict with:
            - valid: bool - whether target is accessible
            - location: "room" | "inventory" | None
            - item_data: item dict if found, None otherwise
            - error: error message if not valid
    """
    result = {
        "valid": False,
        "location": None,
        "item_data": None,
        "error": None
    }

    if not target:
        result["error"] = "What do you want to interact with?"
        return result

    # Check inventory first (player is holding it)
    if target in inventory:
        result["valid"] = True
        result["location"] = "inventory"
        result["item_data"] = items_data.get(target)
        return result

    # Check room items
    if target in room_items:
        result["valid"] = True
        result["location"] = "room"
        result["item_data"] = items_data.get(target)
        return result

    # Check if item exists at all (for better error messages)
    if target in items_data:
        result["error"] = "You don't see that here."
    else:
        result["error"] = f"I don't know what '{target}' is."

    return result


# Quick test if run directly
if __name__ == "__main__":
    # Try loading from world content first
    p = Parser(auto_load_world=True)

    # If no world synonyms loaded, add manual test data
    if not p.object_synonyms:
        print("(No world_content found, using manual test synonyms)")
        p.add_object_synonyms("keycard_admin", ["keycard", "card", "key card", "access card"])
        p.add_object_synonyms("terminal_admin", ["terminal", "computer", "console", "screen"])
        p.add_object_synonyms("power_cell", ["cell", "battery", "power source"])
    else:
        print(f"(Loaded {len(p.object_synonyms)} synonyms from world_content)")

    test_inputs = [
        "go north",
        "n",
        "look",
        "look at keycard",
        "take the card",
        "pick up access card",
        "use keycard on terminal",
        "use card with computer",
        "use cell on generator",
        "inventory",
        "i",
        "open locker",
        "examine datapad",
        "help",
        "",
        "xyzzy",
    ]

    print("\nParser Test Results:")
    print("=" * 60)
    for inp in test_inputs:
        result = p.parse(inp)
        print(f"Input: '{inp}'")
        print(f"  -> action={result['action']}, target={result['target']}, indirect={result['indirect']}")
        if not result['success']:
            print(f"     ERROR: {result['error']}")
        print()
