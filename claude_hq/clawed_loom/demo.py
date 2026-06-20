"""
Clawed Loom Demo - Exploring the Multiverse! >:3

A demonstration of the Loom conversation tree system.
"""

import sys
sys.path.append('.')

from loom_tree import LoomTree

def demo_basic_conversation():
    """Demo 1: Basic linear conversation."""
    print("\n" + "="*60)
    print(" DEMO 1: Basic Linear Conversation")
    print("="*60 + "\n")

    loom = LoomTree(root_content="Session Start")

    # Add messages
    loom.add_message("Hello! Tell me about AI.", author="user")
    loom.add_message("AI stands for Artificial Intelligence...", author="assistant")
    loom.add_message("What about neural networks?", author="user")
    loom.add_message("Neural networks are...", author="assistant")

    print(loom)
    loom.print_current_conversation()


def demo_forking():
    """Demo 2: Forking conversations."""
    print("\n" + "="*60)
    print(" DEMO 2: Forking - Exploring Parallel Universes")
    print("="*60 + "\n")

    loom = LoomTree(root_content="Story Begin")

    # Main story path
    loom.add_message("You enter a dark forest.", author="system")
    loom.add_message("I go left", author="user")

    # Save this point for forking
    fork_point = loom.current.parent

    # Path 1: Go left
    loom.add_message("You find a treasure chest!", author="system")

    # Fork: Alternative path - go right instead
    loom.navigate_to(fork_point)
    loom.add_message("I go right", author="user")
    loom.add_message("You encounter a friendly dragon!", author="system")

    # Show the tree
    print("\nTree Structure:")
    loom.print_tree()

    # Show stats
    print("\n" + "="*60)
    stats = loom.get_tree_stats()
    print(f"Total nodes: {stats['total_nodes']}")
    print(f"Leaves (endings): {stats['total_leaves']}")
    print(f"Max depth: {stats['max_depth']}")


def demo_navigation():
    """Demo 3: Navigating through the multiverse."""
    print("\n" + "="*60)
    print(" DEMO 3: Navigation Through Parallel Universes")
    print("="*60 + "\n")

    loom = LoomTree(root_content="Adventure Start")

    # Build a tree
    loom.add_message("You stand at a crossroads.", author="system")

    # Fork 1: North
    loom.add_message("I go north", author="user")
    loom.add_message("You find a village", author="system")
    north_ending = loom.current

    # Back to crossroads
    loom.navigate_up()
    loom.navigate_up()

    # Fork 2: South
    loom.add_message("I go south", author="user")
    loom.add_message("You discover ancient ruins", author="system")
    south_ending = loom.current

    # Navigate to different endings
    print("\nPath 1: North")
    loom.navigate_to(north_ending)
    loom.print_current_conversation()

    print("\nPath 2: South")
    loom.navigate_to(south_ending)
    loom.print_current_conversation()

    print("\nFull Tree:")
    loom.print_tree()


def demo_complex_multiverse():
    """Demo 4: Complex branching multiverse."""
    print("\n" + "="*60)
    print(" DEMO 4: Complex Multiverse with Multiple Forks")
    print("="*60 + "\n")

    loom = LoomTree(root_content="Quantum Story")

    # Main timeline
    loom.add_message("The year is 2045. You wake up in a lab.", author="system")
    loom.add_message("Where am I?", author="user")

    # Timeline A: Remember everything
    loom.add_message("You remember everything. You're a scientist.", author="system")
    loom.add_message("I need to stop the experiment!", author="user")
    timeline_a = loom.current

    # Back to the question
    loom.navigate_up()
    loom.navigate_up()

    # Timeline B: Amnesia
    loom.add_message("You can't remember anything.", author="system")
    loom.add_message("Who am I?", author="user")

    # Timeline B branches further
    loom.add_message("The truth is complicated...", author="system")
    timeline_b1 = loom.current

    loom.navigate_up()
    loom.add_message("Let's figure this out together.", author="system")
    timeline_b2 = loom.current

    # Show all paths
    print("\nAll possible endings:")
    for i, leaf in enumerate(loom.get_all_leaves(), 1):
        print(f"\n--- ENDING {i} ---")
        print(f"Node: {leaf.id[:8]}")
        print(f"Depth: {leaf.get_depth()}")
        print(f"Final message: {leaf.content}")

    print("\n\nFull Multiverse Tree:")
    loom.print_tree()

    print("\n" + "="*60)
    stats = loom.get_tree_stats()
    print("Multiverse Statistics:")
    print(f"  Total universes explored: {stats['total_nodes']}")
    print(f"  Possible endings: {stats['total_leaves']}")
    print(f"  Deepest branch: {stats['max_depth']} levels")


def main():
    """Run all demos."""
    print("\n")
    print("="*60)
    print("                                                          ")
    print("              CLAWED LOOM DEMO                            ")
    print("                                                          ")
    print("        Exploring the Conversation Multiverse!            ")
    print("                                                          ")
    print("="*60)

    try:
        demo_basic_conversation()
        input("\n[Press Enter to continue to Demo 2...]")

        demo_forking()
        input("\n[Press Enter to continue to Demo 3...]")

        demo_navigation()
        input("\n[Press Enter to continue to Demo 4...]")

        demo_complex_multiverse()

        print("\n\n" + "="*60)
        print(" All demos complete! The multiverse awaits!")
        print("="*60 + "\n")

    except KeyboardInterrupt:
        print("\n\nDemo interrupted. See you in another universe!\n")


if __name__ == "__main__":
    main()
