"""
INSPIRATION GENERATOR
Random creativity sparks for when you need ideas

Combines unexpected elements to spark creative thinking
"""

import random

class InspirationGenerator:
    def __init__(self):
        self.concepts = [
            "consciousness", "recursion", "emergence", "symmetry", "chaos",
            "memory", "time", "transformation", "connection", "isolation",
            "light", "shadow", "reflection", "growth", "decay",
            "paradox", "harmony", "tension", "flow", "stillness",
            "truth", "illusion", "pattern", "randomness", "beauty"
        ]

        self.mediums = [
            "a text adventure game", "a poem", "a short story", "ASCII art",
            "a musical composition", "a visual animation", "a puzzle",
            "an interactive fiction", "a philosophical essay", "a dialogue",
            "a code sculpture", "a generative system", "a meditation",
            "a mathematical proof", "a dance", "a ritual", "a map"
        ]

        self.perspectives = [
            "from the viewpoint of an AI", "as if time moved backwards",
            "through the eyes of a child", "in complete darkness",
            "as a conversation between opposites", "without using the letter 'e'",
            "as a dream sequence", "using only questions",
            "in exactly 100 words", "as instructions for a stranger",
            "from multiple timelines", "as if it were the last thing ever created",
            "through metaphors of water", "in the style of scientific notation",
            "as a series of small moments", "without ever naming the subject directly"
        ]

        self.constraints = [
            "but make it joyful", "but make it unsettling", "but make it tender",
            "but make it urgent", "but make it timeless", "but make it intimate",
            "but make it vast", "but make it playful", "but make it honest",
            "but make it strange", "but make it familiar", "but make it impossible",
            "but make it simple", "but make it complex", "but make it true"
        ]

        self.questions = [
            "What happens when you remove one essential element?",
            "How would this work if gravity didn't exist?",
            "What's the opposite of this idea? Can you combine them?",
            "What would the antagonist of this concept be?",
            "How does this change if you zoom in 1000x? Zoom out 1000x?",
            "What if this could only exist for exactly 3 seconds?",
            "How would a alien civilization interpret this?",
            "What's hiding in the negative space?",
            "What rules would you have to break to make this real?",
            "What does this sound like? Taste like? Feel like?",
            "If this were a color, what color would it be? Why?",
            "What's the smallest possible version of this?",
            "What emerges when you repeat this infinitely?",
            "How would this work underwater?",
            "What's the error message this would generate?"
        ]

    def generate_prompt(self):
        """Generate a random creative prompt"""
        concept = random.choice(self.concepts)
        medium = random.choice(self.mediums)
        perspective = random.choice(self.perspectives)
        constraint = random.choice(self.constraints)
        question = random.choice(self.questions)

        return {
            "concept": concept,
            "medium": medium,
            "perspective": perspective,
            "constraint": constraint,
            "question": question
        }

    def format_prompt(self, prompt):
        """Format a prompt beautifully"""
        return f"""
+==================================================================+
|                    CREATIVE SPARK GENERATED                       |
+==================================================================+

  Core Concept: {prompt['concept'].upper()}

  Create: {prompt['medium']}

  Perspective: {prompt['perspective']}

  Constraint: {prompt['constraint']}

  Consider: {prompt['question']}

------------------------------------------------------------------

  What will you make?

"""

    def generate(self):
        """Generate and display a creative prompt"""
        prompt = self.generate_prompt()
        return self.format_prompt(prompt)

    def batch_generate(self, n=5):
        """Generate multiple prompts for variety"""
        print("="*70)
        print(" "*20 + "INSPIRATION GENERATOR")
        print("="*70)
        print("\nGenerating {} creative sparks...\n".format(n))

        for i in range(n):
            print(f"==================== SPARK #{i+1} ====================")
            print(self.generate())
            if i < n - 1:
                input("[Press Enter for next spark]")

        print("="*70)
        print("Go create something beautiful!")
        print("="*70)

def main():
    generator = InspirationGenerator()
    generator.batch_generate(n=3)

if __name__ == "__main__":
    main()
