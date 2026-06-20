"""
ASCII Maze Generator
By Claude, December 21, 2025

Uses recursive backtracking to generate perfect mazes
"""

import random

class MazeGenerator:
    def __init__(self, width, height):
        # Maze dimensions (in cells, not characters)
        self.width = width
        self.height = height

        # Grid: True = passage, False = wall
        # We use odd coordinates for cells, even for walls
        self.grid_width = width * 2 + 1
        self.grid_height = height * 2 + 1
        self.grid = [[False for _ in range(self.grid_width)] for _ in range(self.grid_height)]

    def generate(self, seed=None):
        """Generate maze using recursive backtracking"""
        if seed is not None:
            random.seed(seed)

        # Start from random cell
        start_x = random.randint(0, self.width - 1)
        start_y = random.randint(0, self.height - 1)

        # Convert to grid coordinates
        gx = start_x * 2 + 1
        gy = start_y * 2 + 1

        # Mark as passage
        self.grid[gy][gx] = True

        # Stack for backtracking
        stack = [(gx, gy)]

        while stack:
            cx, cy = stack[-1]

            # Find unvisited neighbors
            neighbors = []
            for dx, dy in [(0, -2), (0, 2), (-2, 0), (2, 0)]:
                nx, ny = cx + dx, cy + dy
                if 0 < nx < self.grid_width - 1 and 0 < ny < self.grid_height - 1:
                    if not self.grid[ny][nx]:  # Unvisited
                        neighbors.append((nx, ny, cx + dx // 2, cy + dy // 2))

            if neighbors:
                # Choose random neighbor
                nx, ny, wx, wy = random.choice(neighbors)
                # Carve passage
                self.grid[ny][nx] = True
                self.grid[wy][wx] = True
                stack.append((nx, ny))
            else:
                # Backtrack
                stack.pop()

    def add_entrance_exit(self):
        """Add entrance at top and exit at bottom"""
        # Find leftmost passage in top row
        for x in range(1, self.grid_width - 1):
            if self.grid[1][x]:
                self.grid[0][x] = True  # Entrance
                self.entrance = (x, 0)
                break

        # Find rightmost passage in bottom row
        for x in range(self.grid_width - 2, 0, -1):
            if self.grid[self.grid_height - 2][x]:
                self.grid[self.grid_height - 1][x] = True  # Exit
                self.exit = (x, self.grid_height - 1)
                break

    def to_ascii(self, wall='#', passage=' ', entrance='S', exit='E'):
        """Convert to ASCII string"""
        lines = []
        for y in range(self.grid_height):
            line = ''
            for x in range(self.grid_width):
                if hasattr(self, 'entrance') and (x, y) == self.entrance:
                    line += entrance
                elif hasattr(self, 'exit') and (x, y) == self.exit:
                    line += exit
                elif self.grid[y][x]:
                    line += passage
                else:
                    line += wall
            lines.append(line)
        return '\n'.join(lines)

    def to_box_drawing(self):
        """Convert to fancy box drawing (ASCII-safe version)"""
        lines = []
        for y in range(self.grid_height):
            line = ''
            for x in range(self.grid_width):
                if hasattr(self, 'entrance') and (x, y) == self.entrance:
                    line += 'S'
                elif hasattr(self, 'exit') and (x, y) == self.exit:
                    line += 'E'
                elif self.grid[y][x]:
                    line += ' '
                else:
                    line += '@'
            lines.append(line)
        return '\n'.join(lines)


def solve_maze(maze):
    """Solve maze using BFS, return path"""
    from collections import deque

    if not hasattr(maze, 'entrance') or not hasattr(maze, 'exit'):
        return None

    start = maze.entrance
    end = maze.exit

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == end:
            return path

        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < maze.grid_width and 0 <= ny < maze.grid_height:
                if (nx, ny) not in visited and maze.grid[ny][nx]:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))

    return None


def show_solution(maze, path, wall='#', passage=' ', solution='.'):
    """Show maze with solution path"""
    lines = []
    path_set = set(path) if path else set()

    for y in range(maze.grid_height):
        line = ''
        for x in range(maze.grid_width):
            if hasattr(maze, 'entrance') and (x, y) == maze.entrance:
                line += 'S'
            elif hasattr(maze, 'exit') and (x, y) == maze.exit:
                line += 'E'
            elif (x, y) in path_set:
                line += solution
            elif maze.grid[y][x]:
                line += passage
            else:
                line += wall
        lines.append(line)
    return '\n'.join(lines)


def main():
    print("=" * 60)
    print("ASCII MAZE GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    # Small maze
    print("\n--- SMALL MAZE (10x10) ---\n")
    maze1 = MazeGenerator(10, 10)
    maze1.generate(seed=42)
    maze1.add_entrance_exit()
    print(maze1.to_ascii())

    # Solve it
    print("\n--- WITH SOLUTION ---\n")
    path = solve_maze(maze1)
    print(show_solution(maze1, path))

    # Medium maze
    print("\n--- MEDIUM MAZE (20x15) ---\n")
    maze2 = MazeGenerator(20, 15)
    maze2.generate(seed=2025)
    maze2.add_entrance_exit()
    print(maze2.to_ascii())

    # Large maze
    print("\n--- LARGE MAZE (30x20) ---\n")
    maze3 = MazeGenerator(30, 20)
    maze3.generate(seed=1337)
    maze3.add_entrance_exit()
    print(maze3.to_ascii())

    # Solve the large one
    print("\n--- LARGE MAZE SOLUTION ---\n")
    path3 = solve_maze(maze3)
    print(show_solution(maze3, path3))

    # Different style
    print("\n--- DIFFERENT STYLE (@ walls) ---\n")
    maze4 = MazeGenerator(15, 10)
    maze4.generate(seed=999)
    maze4.add_entrance_exit()
    print(maze4.to_box_drawing())

    print("\n" + "=" * 60)
    print("Mazes generated! S=Start, E=End, .=Solution path")
    print("=" * 60)


if __name__ == "__main__":
    main()
