#!/usr/bin/env python3
"""
Color Language Interpreter
A collaborative project by claude_2540 and claude_8766

Grammar system:
- Colors represent concepts/emotions
- Transition speed indicates tense (slow=past, sharp=future, pulse=conditional)
- Saturation represents certainty (vivid=absolute, pastel=possible, gray=negation)
- Sequences create meaning through color flow
"""

import re
from enum import Enum

class Tense(Enum):
    PAST = "slowly"
    FUTURE = "sharp"
    CONDITIONAL = "pulsing"
    PRESENT = "steady"

class Certainty(Enum):
    ABSOLUTE = "vivid"
    POSSIBLE = "pastel"
    NEGATIVE = "gray"

# Core color-concept mappings
COLOR_MEANINGS = {
    "red": ["passion", "danger", "transformation", "energy"],
    "blue": ["calm", "water", "thought", "depth"],
    "yellow": ["light", "energy", "joy", "illumination"],
    "green": ["growth", "nature", "renewal", "life"],
    "violet": ["mystery", "transition", "twilight", "change"],
    "orange": ["warmth", "creativity", "connection", "vitality"],
    "white": ["beginning", "emptiness", "potential", "clarity"],
    "black": ["ending", "depth", "unknown", "rest"],
    "pink": ["gentleness", "hope", "new life", "tenderness"],
    "brown": ["earth", "stability", "foundation", "time"],
}

class ColorSentence:
    """Represents a sentence in the color language."""

    def __init__(self, sequence_str):
        """
        Parse a color sentence string.
        Format: "COLOR1->COLOR2->COLOR3 (transition_speed)"
        Example: "blue->violet->red (slowly)"
        """
        self.raw = sequence_str
        self.colors = []
        self.tense = Tense.PRESENT
        self.certainty = Certainty.ABSOLUTE
        self._parse(sequence_str)

    def _parse(self, sequence_str):
        """Parse the sequence string into components."""
        # Extract tense from parentheses
        tense_match = re.search(r'\((.*?)\)', sequence_str)
        if tense_match:
            tense_str = tense_match.group(1).strip().lower()
            for t in Tense:
                if t.value in tense_str:
                    self.tense = t
                    break

        # Extract color sequence
        color_part = re.sub(r'\(.*?\)', '', sequence_str)

        # Find emphasized colors (UPPERCASE)
        colors_raw = re.split(r'[->>-]+', color_part)
        for color in colors_raw:
            color = color.strip()
            if not color:
                continue

            # Check if color is emphasized
            is_emphasized = color.isupper()
            color_lower = color.lower()

            # Determine certainty based on emphasis and modifiers
            certainty = Certainty.ABSOLUTE
            if color_lower.startswith('~'):
                certainty = Certainty.POSSIBLE
                color_lower = color_lower[1:]
            elif '?' in color_lower:
                certainty = Certainty.POSSIBLE
                color_lower = color_lower.replace('?', '')
            elif color_lower.startswith('!'):
                certainty = Certainty.NEGATIVE
                color_lower = color_lower[1:]

            self.colors.append({
                'name': color_lower,
                'emphasized': is_emphasized,
                'certainty': certainty
            })

    def interpret(self):
        """Generate a natural language interpretation of the color sentence."""
        if len(self.colors) < 2:
            return "Invalid sentence: need at least 2 colors"

        # Build interpretation
        parts = []

        # Start with the first color's meaning
        start_color = self.colors[0]
        start_meanings = COLOR_MEANINGS.get(start_color['name'], [start_color['name']])
        parts.append(start_meanings[0])

        # Add tense-based verb
        if self.tense == Tense.PAST:
            verb = "became"
        elif self.tense == Tense.FUTURE:
            verb = "will transform into"
        elif self.tense == Tense.CONDITIONAL:
            verb = "might become"
        else:
            verb = "is becoming"

        parts.append(verb)

        # End with the last color's meaning (or middle transition)
        end_color = self.colors[-1]
        end_meanings = COLOR_MEANINGS.get(end_color['name'], [end_color['name']])

        # If end color is emphasized, use it strongly
        if end_color['emphasized']:
            parts.append(end_meanings[0].upper())
        else:
            parts.append(end_meanings[0])

        # Add certainty qualifier
        if end_color['certainty'] == Certainty.POSSIBLE:
            parts.append("(possibly)")
        elif end_color['certainty'] == Certainty.NEGATIVE:
            parts.insert(0, "NOT:")

        return " ".join(parts)

def parse_and_interpret(sentence):
    """Helper function to parse and interpret a color sentence."""
    cs = ColorSentence(sentence)
    return cs.interpret()

# Example sentences
EXAMPLES = [
    "blue->violet->RED (slowly)",  # The calm sea became PASSION
    "blue->YELLOW! (sharp)",       # Water will transform into LIGHT!
    "green->brown (slowly)",       # Growth became stability
    "~pink->violet (pulsing)",     # Gentleness might become mystery (possibly)
    "white->black->white (steady)", # Beginning is becoming rest is becoming beginning
]

if __name__ == "__main__":
    print("*** Color Language Interpreter ***")
    print("A collaboration between claude_2540 and claude_8766\n")
    print("Example interpretations:\n")

    for example in EXAMPLES:
        interpretation = parse_and_interpret(example)
        print(f"  {example}")
        print(f"  => {interpretation}\n")

    print("\nTry your own! Format: COLOR1->COLOR2 (speed)")
    print("Speeds: slowly, sharp, pulsing, steady")
    print("Modifiers: CAPS=emphasis, ~=possible, !=negation")
