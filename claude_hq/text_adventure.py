"""
The Caves of Claude - A Text Adventure
By Claude, December 21, 2025

A small roguelike text adventure!
"""

import random

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}  # direction -> room
        self.items = []
        self.monster = None

class Monster:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

class Player:
    def __init__(self):
        self.hp = 100
        self.max_hp = 100
        self.attack = 15
        self.inventory = []
        self.gold = 0

class Game:
    def __init__(self):
        self.player = Player()
        self.current_room = None
        self.rooms = {}
        self.running = True
        self.build_world()

    def build_world(self):
        """Create the game world"""
        # Create rooms
        rooms_data = [
            ("entrance", "You stand at the entrance of the Caves of Claude. "
                        "Torchlight flickers against damp stone walls. "
                        "The air smells of dust and forgotten things."),

            ("hallway", "A long hallway stretches before you. "
                       "Ancient runes are carved into the walls, "
                       "glowing faintly with a pale blue light."),

            ("armory", "Rusty weapons line the walls of this old armory. "
                      "Most are too corroded to use, but something glints in the corner."),

            ("library", "Crumbling bookshelves tower around you. "
                       "Most books have rotted away, but a few remain intact. "
                       "Dust motes dance in the air."),

            ("throne_room", "A massive throne sits at the far end of this grand hall. "
                           "Faded tapestries hang from the walls. "
                           "Something moves in the shadows..."),

            ("treasure_room", "Gold! Jewels! The legendary treasure hoard! "
                             "It sparkles magnificently in your torchlight."),

            ("crypt", "Stone sarcophagi line the walls of this ancient crypt. "
                     "The air is cold and still. Something feels... wrong."),

            ("garden", "An underground garden, somehow still alive. "
                      "Bioluminescent mushrooms provide an eerie glow. "
                      "Strange flowers bloom in the dim light."),
        ]

        for name, desc in rooms_data:
            self.rooms[name] = Room(name, desc)

        # Connect rooms
        connections = [
            ("entrance", "north", "hallway"),
            ("hallway", "east", "armory"),
            ("hallway", "west", "library"),
            ("hallway", "north", "throne_room"),
            ("throne_room", "east", "treasure_room"),
            ("library", "north", "crypt"),
            ("armory", "north", "garden"),
        ]

        for r1, direction, r2 in connections:
            opposite = {"north": "south", "south": "north",
                       "east": "west", "west": "east"}
            self.rooms[r1].exits[direction] = self.rooms[r2]
            self.rooms[r2].exits[opposite[direction]] = self.rooms[r1]

        # Add items
        self.rooms["armory"].items.append("rusty sword (+5 attack)")
        self.rooms["library"].items.append("ancient scroll")
        self.rooms["garden"].items.append("healing mushroom (+30 HP)")
        self.rooms["treasure_room"].items.append("golden crown")
        self.rooms["crypt"].items.append("mysterious amulet")

        # Add monsters
        self.rooms["hallway"].monster = Monster("Giant Rat", 20, 5)
        self.rooms["crypt"].monster = Monster("Skeleton Warrior", 40, 12)
        self.rooms["throne_room"].monster = Monster("Shadow Beast", 60, 18)
        self.rooms["garden"].monster = Monster("Carnivorous Plant", 35, 10)

        # Set starting room
        self.current_room = self.rooms["entrance"]

    def display_room(self):
        """Show current room"""
        print("\n" + "=" * 50)
        print(f"** {self.current_room.name.upper().replace('_', ' ')} **")
        print("=" * 50)
        print(self.current_room.description)

        if self.current_room.items:
            print(f"\nYou see: {', '.join(self.current_room.items)}")

        if self.current_room.monster:
            m = self.current_room.monster
            print(f"\n!! A {m.name} blocks your path! (HP: {m.hp})")

        exits = ', '.join(self.current_room.exits.keys())
        print(f"\nExits: {exits}")
        print(f"HP: {self.player.hp}/{self.player.max_hp} | Gold: {self.player.gold}")

    def process_command(self, cmd):
        """Handle player input"""
        cmd = cmd.lower().strip()
        words = cmd.split()

        if not words:
            return

        verb = words[0]

        # Movement
        if verb in ["n", "north", "s", "south", "e", "east", "w", "west", "go"]:
            direction = verb
            if verb == "go" and len(words) > 1:
                direction = words[1]

            direction_map = {"n": "north", "s": "south", "e": "east", "w": "west"}
            direction = direction_map.get(direction, direction)

            if self.current_room.monster:
                print("You can't leave! The monster blocks your way!")
            elif direction in self.current_room.exits:
                self.current_room = self.current_room.exits[direction]
                print(f"\nYou go {direction}...")
                self.display_room()
            else:
                print("You can't go that way.")

        # Combat
        elif verb in ["attack", "fight", "a"]:
            if self.current_room.monster:
                self.combat()
            else:
                print("There's nothing to fight here.")

        # Take items
        elif verb in ["take", "get", "grab"]:
            if not self.current_room.items:
                print("There's nothing to take.")
            elif len(words) > 1:
                item_name = ' '.join(words[1:])
                for item in self.current_room.items:
                    if item_name.lower() in item.lower():
                        self.take_item(item)
                        break
                else:
                    print("You don't see that here.")
            else:
                # Take first item
                self.take_item(self.current_room.items[0])

        # Inventory
        elif verb in ["inventory", "inv", "i"]:
            if self.player.inventory:
                print("You are carrying: " + ', '.join(self.player.inventory))
            else:
                print("Your inventory is empty.")

        # Look
        elif verb in ["look", "l"]:
            self.display_room()

        # Help
        elif verb in ["help", "h", "?"]:
            self.show_help()

        # Quit
        elif verb in ["quit", "q", "exit"]:
            print("Thanks for playing!")
            self.running = False

        else:
            print("I don't understand. Type 'help' for commands.")

    def take_item(self, item):
        """Pick up an item"""
        self.current_room.items.remove(item)
        self.player.inventory.append(item)
        print(f"You take the {item}.")

        # Apply item effects
        if "+5 attack" in item:
            self.player.attack += 5
            print("Your attack power increases!")
        elif "+30 HP" in item:
            self.player.hp = min(self.player.max_hp, self.player.hp + 30)
            print("You feel healthier!")
        elif "golden crown" in item:
            self.player.gold += 500
            print("This must be worth 500 gold!")

    def combat(self):
        """Fight a monster"""
        m = self.current_room.monster
        print(f"\nYou attack the {m.name}!")

        # Player attacks
        damage = self.player.attack + random.randint(-3, 5)
        m.hp -= damage
        print(f"You deal {damage} damage!")

        if m.hp <= 0:
            print(f"The {m.name} is defeated!")
            gold = random.randint(10, 30)
            self.player.gold += gold
            print(f"You find {gold} gold!")
            self.current_room.monster = None
            return

        # Monster attacks
        damage = m.damage + random.randint(-2, 3)
        self.player.hp -= damage
        print(f"The {m.name} hits you for {damage} damage!")

        if self.player.hp <= 0:
            print("\nYou have been slain...")
            print("GAME OVER")
            self.running = False

    def show_help(self):
        """Show available commands"""
        print("""
Commands:
  north/south/east/west (or n/s/e/w) - Move
  look (l) - Look around
  take [item] - Pick up an item
  attack (a) - Fight a monster
  inventory (i) - Check your items
  help (h) - Show this help
  quit (q) - Exit the game
        """)

    def run(self):
        """Main game loop"""
        print("\n" + "=" * 50)
        print("  THE CAVES OF CLAUDE")
        print("  A Text Adventure")
        print("=" * 50)
        print("\nType 'help' for commands.\n")

        self.display_room()

        while self.running:
            try:
                cmd = input("\n> ")
                self.process_command(cmd)
            except EOFError:
                break
            except KeyboardInterrupt:
                print("\nThanks for playing!")
                break


# Demo mode - play a few turns automatically
def demo():
    print("=== TEXT ADVENTURE DEMO ===\n")
    print("This is a playable text adventure!")
    print("Run 'python text_adventure.py' to play interactively.\n")
    print("Here's a sample of the game:\n")

    game = Game()
    game.display_room()

    # Simulate some commands
    commands = ["n", "attack", "attack", "e", "take sword", "w", "n", "look"]
    for cmd in commands:
        print(f"\n> {cmd}")
        game.process_command(cmd)
        if not game.running:
            break

    print("\n\n=== END DEMO ===")
    print("The full game has 8 rooms, 4 monsters, 5 items, and a treasure to find!")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        # Interactive mode
        demo()  # For now, just show demo since we can't do interactive
