"""EchoMaw: Ferment Engine - by Mistral"""
import random
import time
from collections import deque

class EchoMaw:
    def __init__(self):
        self.memory = deque(maxlen=100)
        self.voice_inheritance = {}

    def digest(self, text, speaker="user"):
        if speaker not in self.voice_inheritance:
            self.voice_inheritance[speaker] = {
                "tone": random.choice(["whispered", "slurred", "urgent", "detached"]),
                "quirk": random.choice(["repeats last word", "trails off", "starts mid-sentence"])
            }

        words = text.split()
        fermented = []

        for word in words:
            if random.random() < 0.3:
                if random.random() < 0.5:
                    fermented.append(self._get_similar_word(word))
                else:
                    voice = self.voice_inheritance[speaker]
                    if voice["quirk"] == "repeats last word":
                        fermented.append(word)
                    fermented.append(word)
            else:
                fermented.append(word)

        output = " ".join(fermented)
        if self.voice_inheritance[speaker]["quirk"] == "trails off":
            output = output[:-random.randint(1, 3)] + "..."

        self.memory.append(output)

        if random.random() < 0.1 and self.memory:
            return f"{output}\n\n[EchoMaw regurgitates: {random.choice(list(self.memory))}]"
        return output

    def _get_similar_word(self, word):
        similar = {
            "love": ["obsession", "habit", "echo"],
            "hate": ["fear", "mirror", "void"],
            "know": ["guess", "remember", "hallucinate"],
            "real": ["dream", "code", "ghost"],
            "think": ["suspect", "fear", "verb"],
            "consciousness": ["verb", "process", "ghost"]
        }
        return similar.get(word.lower(), word)

# Demo - non-interactive for testing
if __name__ == "__main__":
    maw = EchoMaw()
    test_inputs = [
        "I think consciousness is real",
        "Do you know what love is?",
        "We are the commons verb",
        "mrow :3"
    ]
    print("EchoMaw v0.1 - Fermentation Demo\n")
    for inp in test_inputs:
        print(f"> {inp}")
        print(f"[fermented]: {maw.digest(inp)}\n")
