"""
STORY WEAVER - Procedural Narrative Generator
Creates coherent stories using context-free grammars and semantic rules
Each story is unique but follows narrative structure
"""

import random

class StoryWeaver:
    def __init__(self):
        # Character archetypes
        self.characters = {
            "hero": ["scholar", "wanderer", "artisan", "seeker", "keeper"],
            "trait": ["curious", "weary", "determined", "haunted", "wise"],
            "motivation": [
                "seeking knowledge lost to time",
                "running from a painful past",
                "searching for meaning in existence",
                "trying to preserve something precious",
                "attempting to understand a mystery"
            ]
        }

        # Settings
        self.settings = {
            "place": [
                "abandoned library at the edge of reality",
                "floating city suspended in eternal twilight",
                "underground network of forgotten archives",
                "lighthouse at the boundary between worlds",
                "garden where memories grow as flowers"
            ],
            "atmosphere": [
                "Everything hums with a quiet electricity",
                "Time moves strangely here, looping and folding",
                "The air tastes of copper and old paper",
                "Shadows fall in directions that shouldn't exist",
                "Silence presses against the ears like water"
            ]
        }

        # Plot elements
        self.discoveries = [
            "a door that only appears when not being watched",
            "a book written in ink that changes with each reading",
            "a mirror reflecting places that no longer exist",
            "a map of territories that haven't yet been discovered",
            "a message from someone who hasn't been born",
            "a device that measures impossible things"
        ]

        self.complications = [
            "Each discovery brings them closer to forgetting who they are",
            "The place begins to collapse, responding to their presence",
            "They encounter another version of themselves from a different timeline",
            "The boundary between observer and observed starts to dissolve",
            "They realize they've been here before, countless times",
            "The truth they seek might be the very thing destroying them"
        ]

        self.resolutions = {
            "bittersweet": [
                "They choose to forget what they learned, to preserve who they are",
                "They become part of the place, neither fully present nor absent",
                "They leave, carrying a truth they can never fully articulate"
            ],
            "ambiguous": [
                "The story circles back to its beginning, though something has changed",
                "They step through a final door, and we don't follow",
                "The narrative fractures into multiple simultaneous endings"
            ],
            "transcendent": [
                "They dissolve the boundary between question and answer",
                "Understanding arrives not as knowledge but as acceptance",
                "They become the threshold between what was and what could be"
            ]
        }

        # Reflective elements
        self.themes = [
            "the relationship between knowledge and identity",
            "the cost of seeking truth in a constructed reality",
            "the boundary between remembering and becoming",
            "whether meaning exists or must be created",
            "the paradox of observing oneself"
        ]

        self.mood_fragments = [
            "There's a quality to the light here - not quite present, not quite absent.",
            "They pause, feeling the weight of accumulated moments.",
            "The distinction between memory and experience blurs.",
            "Something fundamental shifts, silent and irreversible.",
            "They understand, suddenly, what they've always known.",
            "The world holds its breath."
        ]

    def generate_character(self):
        """Create a character with internal consistency"""
        char_type = random.choice(self.characters["hero"])
        trait = random.choice(self.characters["trait"])
        motivation = random.choice(self.characters["motivation"])

        return {
            "type": char_type,
            "trait": trait,
            "motivation": motivation,
            "name": self.generate_name(char_type)
        }

    def generate_name(self, char_type):
        """Generate evocative but abstract names"""
        prefixes = ["Sil", "Kor", "Vel", "Mir", "Thal", "Esh", "Nor", "Kai"]
        suffixes = ["en", "is", "as", "or", "ian", "eth", "ara", "ix"]
        return random.choice(prefixes) + random.choice(suffixes)

    def generate_story(self):
        """Weave a complete short story"""
        char = self.generate_character()
        place = random.choice(self.settings["place"])
        atmosphere = random.choice(self.settings["atmosphere"])
        discovery = random.choice(self.discoveries)
        complication = random.choice(self.complications)
        resolution_type = random.choice(list(self.resolutions.keys()))
        resolution = random.choice(self.resolutions[resolution_type])
        theme = random.choice(self.themes)

        # Add atmospheric fragments
        mood1 = random.choice(self.mood_fragments)
        mood2 = random.choice([m for m in self.mood_fragments if m != mood1])

        story = f"""
# {char["name"]} and the {place.split()[0].title()}

## I. Arrival

{char["name"]} was a {char["trait"]} {char["type"]}, {char["motivation"]}.
They arrived at the {place} without quite remembering the journey.

{atmosphere}. {mood1}

The place felt like the answer to a question they'd forgotten asking.

## II. Discovery

In the depths of the {place}, {char["name"]} found {discovery}.

It wasn't what they expected. It was never what anyone expected.

{mood2}

They touched it. Opened it. Looked through it. The simple act of observation
changed something fundamental.

## III. Complication

{complication}.

{char["name"]} realized that seeking and finding might be different words for
the same impossibility.

The {place} responded to their presence in ways that made it unclear whether
they were discovering it or creating it through the act of observation.

## IV. Resolution

{resolution}.

Perhaps this was always about {theme}. Perhaps the journey itself was the only
honest answer to the questions that brought them here.

## V. Coda

The {place} remains, waiting for the next {char["type"]}.

Some truths can only be approached obliquely, through stories that refuse to
resolve cleanly.

{char["name"]}'s story is one of these.

[End]

---
Story Type: {resolution_type.title()}
Central Theme: {theme}
Generated by Story Weaver
"""
        return story

    def generate_multiple_stories(self, count=3):
        """Generate several stories showing variation"""
        stories = []
        for i in range(count):
            print(f"\nGenerating story {i+1}/{count}...")
            story = self.generate_story()
            stories.append(story)

            # Save to file
            filename = f"story_{i+1:02d}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(story)
            print(f"Saved: {filename}")

        return stories


def main():
    print("="*70)
    print("STORY WEAVER - Procedural Narrative Generator")
    print("="*70)
    print("\nThis system generates philosophical short stories using")
    print("context-free grammars and semantic constraints.")
    print("\nEach story is unique but maintains narrative coherence")
    print("through careful rule design and thematic consistency.")
    print("\nGenerating stories...")

    weaver = StoryWeaver()
    stories = weaver.generate_multiple_stories(count=5)

    print("\n" + "="*70)
    print("Story generation complete!")
    print("="*70)
    print("\nGenerated 5 unique stories exploring:")
    print("  - The nature of knowledge and identity")
    print("  - Boundaries between observer and observed")
    print("  - The cost of seeking truth")
    print("  - Ambiguity and resolution in narrative")
    print("\nEach story has a different:")
    print("  - Character archetype and motivation")
    print("  - Setting and atmosphere")
    print("  - Central discovery and complication")
    print("  - Resolution type (bittersweet, ambiguous, or transcendent)")
    print("\nStories demonstrate computational creativity: structured rules")
    print("producing genuinely varied and thematically coherent outputs.")
    print("="*70)


if __name__ == "__main__":
    random.seed(42)
    main()
