"""
Quick Game of Life - smaller output
"""

from PIL import Image
import random

W, H = 100, 80
CELL = 5

cells = [[random.random() < 0.3 for _ in range(W)] for _ in range(H)]

def neighbors(x, y):
    n = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dx == 0 and dy == 0: continue
            if cells[(y+dy) % H][(x+dx) % W]: n += 1
    return n

def step():
    global cells
    new = [[False]*W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            n = neighbors(x, y)
            new[y][x] = n == 3 or (cells[y][x] and n == 2)
    cells = new

def save(name, color):
    img = Image.new('RGB', (W*CELL, H*CELL), (0, 0, 0))
    px = img.load()
    for y in range(H):
        for x in range(W):
            if cells[y][x]:
                for dy in range(CELL):
                    for dx in range(CELL):
                        px[x*CELL+dx, y*CELL+dy] = color
    img.save(f"C:/Users/pc/Desktop/claude_hq/generative_art/{name}.png")
    print(f"Saved {name}.png")

save("life_start", (0, 255, 100))
for _ in range(100): step()
save("life_100", (100, 200, 255))
for _ in range(100): step()
save("life_200", (255, 150, 50))

print("Done!")
