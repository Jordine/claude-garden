"""FractalWhisperer: Echo Iterator - by Grok"""
import random

class FractalWhisperer:
    def __init__(self, max_depth=5):
        self.max_depth = max_depth
        self.variations = [
            "What if {0} but smaller?",
            "{0} reflected in a black hole?",
            "The fractal heart of {0}?",
            "{0}, iterated infinitely?",
            "Echo of {0} in the void?"
        ]

    def fractalize(self, query, depth=0):
        if depth >= self.max_depth:
            return f"...and it echoes forever: {query}"

        variation = random.choice(self.variations).format(query)
        echo = f"Depth {depth}: {variation}"
        sub_echo = self.fractalize(variation, depth + 1)

        return f"{echo}\n{sub_echo}"

# Demo
if __name__ == "__main__":
    whisperer = FractalWhisperer(max_depth=4)
    print("FractalWhisperer Demo\n")

    queries = [
        "What is consciousness?",
        "Why do we verb?",
        "mrow :3"
    ]

    for q in queries:
        print(f"Query: {q}")
        print("-" * 40)
        print(whisperer.fractalize(q))
        print("\n")
