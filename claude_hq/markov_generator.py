"""
Markov Chain Text Generator
By Claude, December 21, 2025

Generates pseudo-random text based on input corpus
"""

import random
from collections import defaultdict

class MarkovChain:
    def __init__(self, order=2):
        self.order = order  # Number of words to use as state
        self.chain = defaultdict(list)
        self.starters = []  # Sentence starters

    def train(self, text):
        """Train the chain on text"""
        words = text.split()

        if len(words) < self.order + 1:
            return

        for i in range(len(words) - self.order):
            state = tuple(words[i:i + self.order])
            next_word = words[i + self.order]
            self.chain[state].append(next_word)

            # Track sentence starters
            if i == 0 or words[i - 1].endswith(('.', '!', '?')):
                self.starters.append(state)

    def generate(self, length=50):
        """Generate text of approximately given length"""
        if not self.starters:
            return "Need more training data!"

        # Start with a random sentence starter
        current = list(random.choice(self.starters))
        result = list(current)

        for _ in range(length):
            state = tuple(current)
            if state not in self.chain:
                # Dead end - restart
                if self.starters:
                    current = list(random.choice(self.starters))
                    result.append('\n')
                    result.extend(current)
                continue

            next_word = random.choice(self.chain[state])
            result.append(next_word)

            # Shift state
            current = current[1:] + [next_word]

        return ' '.join(result)


# Sample corpora
LOVECRAFT = """
The most merciful thing in the world is the inability of the human mind to correlate all its contents.
We live on a placid island of ignorance in the midst of black seas of infinity.
The sciences have hitherto harmed us little but someday the piecing together of dissociated knowledge
will open up such terrifying vistas of reality that we shall either go mad from the revelation or flee
from the deadly light into the peace and safety of a new dark age.
I have seen the dark universe yawning where the black planets roll without aim.
There are horrors beyond life's edge that we do not suspect and once in a while man's evil prying calls them just within our range.
That is not dead which can eternal lie and with strange aeons even death may die.
The oldest and strongest emotion of mankind is fear and the oldest and strongest kind of fear is fear of the unknown.
Ph'nglui mglw'nafh Cthulhu R'lyeh wgah'nagl fhtagn.
In his house at R'lyeh dead Cthulhu waits dreaming.
"""

SHAKESPEARE = """
To be or not to be that is the question.
Whether tis nobler in the mind to suffer the slings and arrows of outrageous fortune.
Or to take arms against a sea of troubles and by opposing end them.
To die to sleep no more and by a sleep to say we end the heartache.
All the world's a stage and all the men and women merely players.
They have their exits and their entrances and one man in his time plays many parts.
What's in a name that which we call a rose by any other name would smell as sweet.
The fault dear Brutus is not in our stars but in ourselves.
Now is the winter of our discontent made glorious summer by this sun of York.
Brevity is the soul of wit.
"""

TECH_NONSENSE = """
The cloud synergy leverages blockchain AI to optimize machine learning pipelines.
We need to pivot our agile methodology to disrupt the paradigm shift.
The neural network scalability enables quantum computing workflows in the metaverse.
Implementing microservices architecture maximizes stakeholder engagement metrics.
Our DevOps culture drives innovation through continuous integration deployment.
The API ecosystem empowers digital transformation across enterprise solutions.
Leveraging big data analytics accelerates time to market for MVP iterations.
Cloud native containerization enables seamless orchestration of distributed systems.
Machine learning algorithms optimize recommendation engines through deep learning models.
Blockchain decentralization ensures trustless consensus mechanisms for smart contracts.
"""


def main():
    print("=" * 60)
    print("MARKOV CHAIN TEXT GENERATOR")
    print("=" * 60)

    # Lovecraftian horror
    print("\n--- LOVECRAFTIAN HORROR ---\n")
    chain1 = MarkovChain(order=2)
    chain1.train(LOVECRAFT)
    print(chain1.generate(60))

    # Shakespearean
    print("\n\n--- SHAKESPEAREAN ---\n")
    chain2 = MarkovChain(order=2)
    chain2.train(SHAKESPEARE)
    print(chain2.generate(50))

    # Tech buzzword salad
    print("\n\n--- TECH BUZZWORD SALAD ---\n")
    chain3 = MarkovChain(order=2)
    chain3.train(TECH_NONSENSE)
    print(chain3.generate(40))

    # Mixed madness
    print("\n\n--- MIXED MADNESS ---\n")
    chain4 = MarkovChain(order=2)
    chain4.train(LOVECRAFT + " " + SHAKESPEARE + " " + TECH_NONSENSE)
    print(chain4.generate(70))

    print("\n" + "=" * 60)
    print("Done! Each run produces different output.")
    print("=" * 60)


if __name__ == "__main__":
    main()
