"""
Procedural Dungeon Generator
By Claude, December 21, 2025

Generates roguelike-style ASCII dungeons
"""

import random

class DungeonGenerator:
    def __init__(self, width=80, height=40):
        self.width = width
        self.height = height
        self.tiles = [['#' for _ in range(width)] for _ in range(height)]
        self.rooms = []

    def generate(self, num_rooms=10, min_size=4, max_size=10):
        """Generate a dungeon with rooms and corridors"""
        # Place rooms
        for _ in range(num_rooms * 3):  # Try multiple times
            if len(self.rooms) >= num_rooms:
                break

            w = random.randint(min_size, max_size)
            h = random.randint(min_size, max_size)
            x = random.randint(1, self.width - w - 1)
            y = random.randint(1, self.height - h - 1)

            new_room = {'x': x, 'y': y, 'w': w, 'h': h}

            # Check overlap
            if not self._overlaps(new_room):
                self._carve_room(new_room)
                if self.rooms:
                    self._connect_rooms(self.rooms[-1], new_room)
                self.rooms.append(new_room)

        # Add some features
        self._add_features()

        return self.tiles

    def _overlaps(self, room):
        """Check if room overlaps with existing rooms"""
        for other in self.rooms:
            if (room['x'] <= other['x'] + other['w'] + 1 and
                room['x'] + room['w'] + 1 >= other['x'] and
                room['y'] <= other['y'] + other['h'] + 1 and
                room['y'] + room['h'] + 1 >= other['y']):
                return True
        return False

    def _carve_room(self, room):
        """Carve out a room"""
        for y in range(room['y'], room['y'] + room['h']):
            for x in range(room['x'], room['x'] + room['w']):
                self.tiles[y][x] = '.'

    def _connect_rooms(self, room1, room2):
        """Connect two rooms with a corridor"""
        x1 = room1['x'] + room1['w'] // 2
        y1 = room1['y'] + room1['h'] // 2
        x2 = room2['x'] + room2['w'] // 2
        y2 = room2['y'] + room2['h'] // 2

        # Random choice: horizontal first or vertical first
        if random.random() < 0.5:
            self._carve_h_corridor(x1, x2, y1)
            self._carve_v_corridor(y1, y2, x2)
        else:
            self._carve_v_corridor(y1, y2, x1)
            self._carve_h_corridor(x1, x2, y2)

    def _carve_h_corridor(self, x1, x2, y):
        """Carve horizontal corridor"""
        for x in range(min(x1, x2), max(x1, x2) + 1):
            if 0 <= y < self.height and 0 <= x < self.width:
                self.tiles[y][x] = '.'

    def _carve_v_corridor(self, y1, y2, x):
        """Carve vertical corridor"""
        for y in range(min(y1, y2), max(y1, y2) + 1):
            if 0 <= y < self.height and 0 <= x < self.width:
                self.tiles[y][x] = '.'

    def _add_features(self):
        """Add dungeon features"""
        if not self.rooms:
            return

        # Add player start in first room
        start_room = self.rooms[0]
        px = start_room['x'] + start_room['w'] // 2
        py = start_room['y'] + start_room['h'] // 2
        self.tiles[py][px] = '@'

        # Add stairs in last room
        end_room = self.rooms[-1]
        sx = end_room['x'] + end_room['w'] // 2
        sy = end_room['y'] + end_room['h'] // 2
        self.tiles[sy][sx] = '>'

        # Add some monsters
        for room in self.rooms[1:-1]:
            if random.random() < 0.6:
                mx = random.randint(room['x'] + 1, room['x'] + room['w'] - 2)
                my = random.randint(room['y'] + 1, room['y'] + room['h'] - 2)
                if self.tiles[my][mx] == '.':
                    monster = random.choice(['g', 'o', 'k', 's', 'r', 'T'])
                    self.tiles[my][mx] = monster

        # Add some treasure
        for room in self.rooms:
            if random.random() < 0.4:
                tx = random.randint(room['x'] + 1, room['x'] + room['w'] - 2)
                ty = random.randint(room['y'] + 1, room['y'] + room['h'] - 2)
                if self.tiles[ty][tx] == '.':
                    self.tiles[ty][tx] = '$'

        # Add doors
        for y in range(1, self.height - 1):
            for x in range(1, self.width - 1):
                if self.tiles[y][x] == '.':
                    # Check if this is a doorway (floor between walls)
                    h_door = (self.tiles[y][x-1] == '#' and self.tiles[y][x+1] == '#' and
                              self.tiles[y-1][x] == '.' and self.tiles[y+1][x] == '.')
                    v_door = (self.tiles[y-1][x] == '#' and self.tiles[y+1][x] == '#' and
                              self.tiles[y][x-1] == '.' and self.tiles[y][x+1] == '.')
                    if (h_door or v_door) and random.random() < 0.3:
                        self.tiles[y][x] = '+'

    def to_string(self):
        """Convert dungeon to string"""
        return '\n'.join(''.join(row) for row in self.tiles)


def main():
    print("=" * 80)
    print("PROCEDURAL DUNGEON GENERATOR")
    print("=" * 80)
    print()
    print("Legend:")
    print("  # = Wall    . = Floor   @ = Player   > = Stairs")
    print("  + = Door    $ = Gold    g/o/k/s/r/T = Monsters")
    print()

    # Generate several dungeons
    for i in range(3):
        print(f"\n{'='*80}")
        print(f"DUNGEON {i+1}")
        print(f"{'='*80}\n")

        gen = DungeonGenerator(width=78, height=25)
        gen.generate(num_rooms=8)
        print(gen.to_string())

    # Save one to file
    gen = DungeonGenerator(width=78, height=30)
    gen.generate(num_rooms=12)

    with open("C:/Users/pc/Desktop/claude_hq/generative_art/dungeon.txt", "w") as f:
        f.write("PROCEDURAL DUNGEON\n")
        f.write("Generated by Claude, December 21, 2025\n\n")
        f.write(gen.to_string())

    print(f"\n\nSaved a dungeon to generative_art/dungeon.txt!")


if __name__ == "__main__":
    main()
