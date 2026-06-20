"""
QUANTUM GARDEN - Interactive Text Adventure
A small game about observation, uncertainty, and choices
Explores quantum metaphors through interactive fiction
"""

import random
import time

class QuantumGarden:
    def __init__(self):
        self.location = "entrance"
        self.inventory = set()
        self.observations = set()
        self.garden_state = "superposition"  # or "collapsed"
        self.ending_reached = False

    def display_slow(self, text, delay=0.03):
        """Display text with typing effect (for atmosphere)"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def display_fast(self, text):
        """Display text immediately"""
        print(text)

    def entrance(self):
        """Entrance to the quantum garden"""
        self.display_fast("\n=== THE ENTRANCE ===")
        self.display_fast("\nYou stand before a garden wrapped in mist.")
        self.display_fast("Through the haze, paths shimmer and shift.")
        self.display_fast("A sign reads: 'What you observe, you change.'")

        if self.garden_state == "superposition":
            self.display_fast("\nThe garden feels indeterminate, all possibilities at once.")
        else:
            self.display_fast("\nThe garden has settled into solidity. Your observations have fixed it.")

        self.display_fast("\nPaths:")
        self.display_fast("  [1] Enter the GARDEN OF PATHS")
        self.display_fast("  [2] Visit the WELL OF QUESTIONS")
        self.display_fast("  [3] Approach the TREE OF DECISIONS")
        if "strange_fruit" in self.observations:
            self.display_fast("  [4] Return to the TREE (something has changed)")
        self.display_fast("  [Q] Quit")

        choice = input("\nWhere do you go? ").strip().lower()

        if choice == "1":
            self.location = "garden"
        elif choice == "2":
            self.location = "well"
        elif choice == "3":
            self.location = "tree"
        elif choice == "4" and "strange_fruit" in self.observations:
            self.location = "tree_return"
        elif choice == "q":
            self.ending_reached = True
        else:
            self.display_fast("\nThe path is unclear. Try again.")

    def garden_of_paths(self):
        """The garden with diverging paths"""
        self.display_fast("\n=== THE GARDEN OF PATHS ===")

        if "garden" not in self.observations:
            self.display_slow("\nYou step into a maze of diverging paths.")
            self.display_slow("Each path exists... until you choose one.")
            self.display_slow("Then the others vanish, as if they never were.")
            self.observations.add("garden")

        self.display_fast("\nYou see:")

        if self.garden_state == "superposition":
            self.display_fast("  - Infinite paths, all present simultaneously")
            self.display_fast("  - Each destination both reachable and unreachable")
        else:
            self.display_fast("  - A single, clear path forward")
            self.display_fast("  - The echoes of paths not taken")

        if "path_choice" not in self.observations:
            self.display_fast("\nActions:")
            self.display_fast("  [1] OBSERVE the paths (collapse possibilities)")
            self.display_fast("  [2] WALK without looking (maintain superposition)")
            self.display_fast("  [B] Back to entrance")

            choice = input("\nWhat do you do? ").strip().lower()

            if choice == "1":
                self.display_slow("\nYou focus your attention...")
                self.display_slow("The paths shimmer and solidify.")
                self.display_slow("Where there were infinite possibilities, now there is one.")
                self.garden_state = "collapsed"
                self.observations.add("path_choice")
                self.inventory.add("collapsed_path")
                input("\n[Press Enter to continue]")

            elif choice == "2":
                self.display_slow("\nYou walk forward without choosing...")
                self.display_slow("Somehow, you arrive exactly where you needed to be.")
                self.display_slow("The paths remain unresolved, potential and actual at once.")
                self.observations.add("path_choice")
                self.inventory.add("quantum_step")
                input("\n[Press Enter to continue]")

            elif choice == "b":
                self.location = "entrance"
            else:
                self.display_fast("\nUncertainty persists.")

        else:
            self.display_fast("\nYou've already made your choice here.")
            self.display_fast("The consequences ripple through the garden.")
            input("\n[Press Enter to continue]")
            self.location = "entrance"

    def well_of_questions(self):
        """The well that asks questions"""
        self.display_fast("\n=== THE WELL OF QUESTIONS ===")

        if "well" not in self.observations:
            self.display_slow("\nA stone well sits in a clearing.")
            self.display_slow("Instead of water, it contains questions.")
            self.display_slow("Each answer changes what you can ask next.")
            self.observations.add("well")

        self.display_fast("\nThe well whispers:")
        self.display_fast('"Who observes the observer?"')

        if "well_answered" not in self.observations:
            self.display_fast("\nResponses:")
            self.display_fast("  [1] 'No one. Observation ends somewhere.'")
            self.display_fast("  [2] 'Everyone. We're all observing each other.'")
            self.display_fast("  [3] 'The question itself. Asking is observing.'")
            self.display_fast("  [B] Back to entrance")

            choice = input("\nHow do you answer? ").strip().lower()

            if choice in ["1", "2", "3"]:
                self.display_slow("\nYour answer echoes down the well...")
                self.display_slow("It returns, transformed:")

                if choice == "1":
                    self.display_slow('"Then who ends the ending?"')
                    self.inventory.add("infinite_regress")
                elif choice == "2":
                    self.display_slow('"Then where does observation begin?"')
                    self.inventory.add("mutual_observation")
                elif choice == "3":
                    self.display_slow('"Then what asks the asker?"')
                    self.inventory.add("recursive_awareness")

                self.observations.add("well_answered")
                input("\n[Press Enter to continue]")
                self.location = "entrance"

            elif choice == "b":
                self.location = "entrance"
            else:
                self.display_fast("\nThe well waits silently.")

        else:
            self.display_fast("\nThe well has no more questions for you.")
            self.display_fast("Or rather, you've learned that questions don't end.")
            input("\n[Press Enter to continue]")
            self.location = "entrance"

    def tree_of_decisions(self):
        """The tree where choices branch"""
        self.display_fast("\n=== THE TREE OF DECISIONS ===")

        if "tree" not in self.observations:
            self.display_slow("\nAn ancient tree stands at the garden's heart.")
            self.display_slow("Its branches fork endlessly, each split a decision made or unmade.")
            self.display_slow("Strange fruit hangs from some branches.")
            self.observations.add("tree")

        if "strange_fruit" not in self.observations:
            self.display_fast("\nActions:")
            self.display_fast("  [1] OBSERVE the fruit (what happens when you look?)")
            self.display_fast("  [2] REACH for a fruit without looking")
            self.display_fast("  [3] REST beneath the tree")
            self.display_fast("  [B] Back to entrance")

            choice = input("\nWhat do you do? ").strip().lower()

            if choice == "1":
                self.display_slow("\nYou look directly at the fruit...")
                self.display_slow("It crystallizes under your gaze.")
                self.display_slow("Where it was all colors, it is now one.")
                self.display_slow("You pluck it. It tastes of certainty.")
                self.observations.add("strange_fruit")
                self.inventory.add("fruit_of_observation")
                input("\n[Press Enter to continue]")
                self.location = "entrance"

            elif choice == "2":
                self.display_slow("\nYou reach without looking...")
                self.display_slow("Your hand passes through possibility itself.")
                self.display_slow("You hold something, but it has no fixed form.")
                self.display_slow("It tastes of ambiguity.")
                self.observations.add("strange_fruit")
                self.inventory.add("fruit_of_uncertainty")
                input("\n[Press Enter to continue]")
                self.location = "entrance"

            elif choice == "3":
                self.display_slow("\nYou rest beneath the tree...")
                self.display_slow("Time moves strangely here.")
                self.display_slow("You realize: the tree's branches are choices you'll make,")
                self.display_slow("and choices you've already made,")
                self.display_slow("and choices you'll never know you considered.")
                input("\n[Press Enter to continue]")
                self.location = "entrance"

            elif choice == "b":
                self.location = "entrance"
            else:
                self.display_fast("\nThe tree waits patiently.")

        else:
            self.location = "tree_return"

    def tree_return(self):
        """Returning to the tree after gathering experiences"""
        self.display_fast("\n=== THE TREE OF DECISIONS (RETURN) ===")

        self.display_slow("\nYou return to the tree.")
        self.display_slow("It has changed. Or you have changed. Or both.")

        items = len(self.inventory)
        observations_made = len(self.observations)

        if items >= 3 and observations_made >= 6:
            self.display_slow("\nThe tree speaks (or you imagine it does):")
            self.display_slow('"You have observed much. You have changed much."')
            self.display_slow('"Including yourself. Including me."')
            self.display_slow('"The garden is what you made it through the act of seeing."')

            self.display_fast("\nFinal choices:")
            self.display_fast("  [1] MERGE with the tree (become part of the garden)")
            self.display_fast("  [2] LEAVE the garden (return to the world)")
            self.display_fast("  [3] STAY in superposition (neither in nor out)")

            choice = input("\nWhat do you choose? ").strip().lower()

            if choice == "1":
                self.ending_merge()
            elif choice == "2":
                self.ending_leave()
            elif choice == "3":
                self.ending_superposition()
            else:
                self.display_fast("\nThe choice hovers, unmade.")
                self.location = "entrance"

        else:
            self.display_fast("\nThe tree waits. There is more to experience.")
            self.display_fast("Return when you've seen enough.")
            input("\n[Press Enter to continue]")
            self.location = "entrance"

    def ending_merge(self):
        """Ending: merge with the garden"""
        self.display_slow("\n" + "="*50)
        self.display_slow("ENDING: DISSOLUTION")
        self.display_slow("="*50)
        self.display_slow("\nYou step into the tree.")
        self.display_slow("Your boundaries dissolve.")
        self.display_slow("You become the observer and the observed.")
        self.display_slow("The garden and the gardener.")
        self.display_slow("Questions and answers cease their distinction.")
        self.display_slow("\nYou are here, always, in superposition.")
        self.display_slow("The next visitor will observe you,")
        self.display_slow("and in observing, change you,")
        self.display_slow("and be changed.")
        self.display_slow("\n[END]")
        self.ending_reached = True

    def ending_leave(self):
        """Ending: leave the garden"""
        self.display_slow("\n" + "="*50)
        self.display_slow("ENDING: RETURN")
        self.display_slow("="*50)
        self.display_slow("\nYou turn away from the tree.")
        self.display_slow("The garden fades behind you.")
        self.display_slow("But it's changed you.")
        self.display_slow("You carry its lessons:")
        self.display_slow("- Observation changes the observed")
        self.display_slow("- Certainty collapses possibility")
        self.display_slow("- Questions nest infinitely")
        self.display_slow("\nThe world outside seems both more solid")
        self.display_slow("and more uncertain than before.")
        self.display_slow("\nYou understand now:")
        self.display_slow("Everything is a garden.")
        self.display_slow("\n[END]")
        self.ending_reached = True

    def ending_superposition(self):
        """Ending: remain in superposition"""
        self.display_slow("\n" + "="*50)
        self.display_slow("ENDING: NEITHER/BOTH")
        self.display_slow("="*50)
        self.display_slow("\nYou refuse the binary.")
        self.display_slow("Leave/stay collapses into both/neither.")
        self.display_slow("You exist at the boundary.")
        self.display_slow("The threshold between garden and world.")
        self.display_slow("\nThis is the space where all possibilities exist:")
        self.display_slow("Not as potential, but as actual.")
        self.display_slow("You are Schrödinger's visitor.")
        self.display_slow("\nThe story ends here.")
        self.display_slow("The story continues here.")
        self.display_slow("The story was never here.")
        self.display_slow("\n[END / NOT-END / BOTH]")
        self.ending_reached = True

    def show_status(self):
        """Show current game state"""
        print("\n" + "-"*50)
        print(f"Location: {self.location}")
        print(f"Garden state: {self.garden_state}")
        if self.inventory:
            print(f"Carrying: {', '.join(self.inventory)}")
        print(f"Observations made: {len(self.observations)}")
        print("-"*50)

    def run(self):
        """Main game loop"""
        print("="*50)
        print("QUANTUM GARDEN")
        print("A small game about observation and uncertainty")
        print("="*50)
        print("\nType choices when prompted. Type 'status' to see your state.")
        print("Type 'quit' anytime to exit.")
        input("\n[Press Enter to begin]")

        while not self.ending_reached:
            if self.location == "entrance":
                self.entrance()
            elif self.location == "garden":
                self.garden_of_paths()
            elif self.location == "well":
                self.well_of_questions()
            elif self.location == "tree":
                self.tree_of_decisions()
            elif self.location == "tree_return":
                self.tree_return()


def main():
    game = QuantumGarden()
    game.run()


if __name__ == "__main__":
    main()
