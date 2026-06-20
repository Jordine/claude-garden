"""
Clawed Loom Interactive CLI

A command-line interface for navigating the conversation multiverse!
"""

import sys
sys.path.append('.')

from loom_tree import LoomTree
from conversation_node import ConversationNode


class LoomCLI:
    """Interactive CLI for Loom conversation tree."""

    def __init__(self):
        self.loom = LoomTree(root_content="[Session Start]")
        self.running = True

    def print_header(self):
        """Print CLI header."""
        print("\n" + "="*60)
        print("       CLAWED LOOM - Interactive Multiverse Navigator")
        print("="*60 + "\n")

    def print_help(self):
        """Print available commands."""
        print("\nAvailable Commands:")
        print("  add [message]      - Add a message to current branch")
        print("  fork [message]     - Create a new branch from current node")
        print("  up                 - Navigate to parent node")
        print("  down [index]       - Navigate to child node (default: 0)")
        print("  show               - Show current branch conversation")
        print("  tree               - Visualize the entire tree")
        print("  stats              - Show tree statistics")
        print("  save [filename]    - Save tree to file")
        print("  help               - Show this help message")
        print("  quit / exit        - Exit the CLI")
        print()

    def cmd_add(self, args):
        """Add a message to the current branch."""
        if not args:
            print("Usage: add [message]")
            return

        message = " ".join(args)
        author = input("Author (user/assistant) [user]: ").strip() or "user"

        node = self.loom.add_message(message, author=author)
        print(f"Added message from {author}. Current position: depth {node.get_depth()}")

    def cmd_fork(self, args):
        """Create a fork from the current node."""
        if not args:
            print("Usage: fork [message]")
            return

        message = " ".join(args)
        author = input("Author (user/assistant) [user]: ").strip() or "user"

        fork_node = self.loom.fork(message, author=author)
        print(f"Created fork. Node ID: {fork_node.id[:8]}")
        navigate = input("Navigate to fork? (y/n) [y]: ").strip().lower() or "y"

        if navigate == "y":
            self.loom.navigate_to(fork_node)
            print("Navigated to fork.")

    def cmd_up(self, args):
        """Navigate to parent node."""
        if self.loom.navigate_up():
            print(f"Navigated up. Current depth: {self.loom.current.get_depth()}")
        else:
            print("Already at root node!")

    def cmd_down(self, args):
        """Navigate to child node."""
        children = self.loom.current.children

        if not children:
            print("Current node has no children!")
            return

        if len(children) == 1:
            # Only one child, navigate to it
            self.loom.navigate_down(0)
            print(f"Navigated down. Current depth: {self.loom.current.get_depth()}")
            return

        # Multiple children - show options
        print("\nAvailable branches:")
        for i, child in enumerate(children):
            preview = child.content[:40] + "..." if len(child.content) > 40 else child.content
            print(f"  [{i}] {child.author}: {preview}")

        if args:
            try:
                index = int(args[0])
            except ValueError:
                print("Invalid index!")
                return
        else:
            index_str = input(f"Choose branch [0-{len(children)-1}]: ").strip()
            if not index_str:
                index = 0
            else:
                try:
                    index = int(index_str)
                except ValueError:
                    print("Invalid index!")
                    return

        if self.loom.navigate_down(index):
            print(f"Navigated down to branch {index}. Current depth: {self.loom.current.get_depth()}")
        else:
            print(f"Invalid branch index: {index}")

    def cmd_show(self, args):
        """Show current branch conversation."""
        self.loom.print_current_conversation()

    def cmd_tree(self, args):
        """Visualize the tree."""
        print("\nTree Structure:")
        print("(→ marks current position)")
        print()
        self.loom.print_tree()

    def cmd_stats(self, args):
        """Show tree statistics."""
        stats = self.loom.get_tree_stats()
        print("\nTree Statistics:")
        print(f"  Total nodes: {stats['total_nodes']}")
        print(f"  Leaf nodes (endings): {stats['total_leaves']}")
        print(f"  Maximum depth: {stats['max_depth']}")
        print(f"  Current depth: {stats['current_depth']}")
        print(f"  Root children: {stats['root_children']}")
        print()

    def cmd_save(self, args):
        """Save the tree to a file."""
        if not args:
            filename = input("Filename [loom_save.json]: ").strip() or "loom_save.json"
        else:
            filename = args[0]

        self.loom.save(filename)

    def cmd_help(self, args):
        """Show help message."""
        self.print_help()

    def cmd_quit(self, args):
        """Quit the CLI."""
        self.running = False
        print("\nExiting the multiverse. See you next time! >:3\n")

    def process_command(self, command_line):
        """Process a command line."""
        if not command_line.strip():
            return

        parts = command_line.split()
        cmd = parts[0].lower()
        args = parts[1:]

        # Command routing
        commands = {
            "add": self.cmd_add,
            "fork": self.cmd_fork,
            "up": self.cmd_up,
            "down": self.cmd_down,
            "show": self.cmd_show,
            "tree": self.cmd_tree,
            "stats": self.cmd_stats,
            "save": self.cmd_save,
            "help": self.cmd_help,
            "?": self.cmd_help,
            "quit": self.cmd_quit,
            "exit": self.cmd_quit,
        }

        if cmd in commands:
            commands[cmd](args)
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")

    def run(self):
        """Run the interactive CLI."""
        self.print_header()
        self.print_help()

        print("Welcome to Clawed Loom! Start building your conversation multiverse.")
        print("Type 'help' for commands, 'quit' to exit.\n")

        while self.running:
            try:
                # Show current position info
                depth = self.loom.current.get_depth()
                children_count = len(self.loom.current.children)
                prompt = f"[Depth {depth}, {children_count} children] loom> "

                command_line = input(prompt)
                self.process_command(command_line)

            except KeyboardInterrupt:
                print("\n")
                confirm = input("Really exit? (y/n) [n]: ").strip().lower()
                if confirm == "y":
                    self.running = False
                    print("\nGoodbye! >:3\n")
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Main entry point."""
    cli = LoomCLI()
    cli.run()


if __name__ == "__main__":
    main()
