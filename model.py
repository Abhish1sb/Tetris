# model.py - Tetris Model (game state, logic, helpers)
import random

CELL = 30
COLS, ROWS = 10, 20
SIDE = 6
WIDTH = CELL * (COLS + SIDE)
HEIGHT = CELL * ROWS
FPS = 60

BG = (0, 0, 0)
GRID = (255, 255, 255)

COLORS = {
    'I': (0, 255, 255),
    'J': (0, 0, 255),
    'L': (255, 165, 0),
    'O': (255, 255, 0),
    'S': (0, 255, 0),
    'T': (160, 32, 240),
    'Z': (255, 0, 0),
}

SHAPES = {
    'I': [
        [(0,1),(1,1),(2,1),(3,1)],
        [(2,0),(2,1),(2,2),(2,3)],
        [(0,2),(1,2),(2,2),(3,2)],
        [(1,0),(1,1),(1,2),(1,3)],
    ],
    'J': [
        [(0,0),(0,1),(1,1),(2,1)],
        [(1,0),(2,0),(1,1),(1,2)],
        [(0,1),(1,1),(2,1),(2,2)],
        [(1,0),(1,1),(0,2),(1,2)],
    ],
    'L': [
        [(2,0),(0,1),(1,1),(2,1)],
        [(1,0),(1,1),(1,2),(2,2)],
        [(0,1),(1,1),(2,1),(0,2)],
        [(0,0),(1,0),(1,1),(1,2)],
    ],
    'O': [
        [(1,0),(2,0),(1,1),(2,1)],
        [(1,0),(2,0),(1,1),(2,1)],
        [(1,0),(2,0),(1,1),(2,1)],
        [(1,0),(2,0),(1,1),(2,1)],
    ],
    'S': [
        [(1,0),(2,0),(0,1),(1,1)],
        [(1,0),(1,1),(2,1),(2,2)],
        [(1,1),(2,1),(0,2),(1,2)],
        [(0,0),(0,1),(1,1),(1,2)],
    ],
    'T': [
        [(1,0),(0,1),(1,1),(2,1)],
        [(1,0),(1,1),(2,1),(1,2)],
        [(0,1),(1,1),(2,1),(1,2)],
        [(1,0),(0,1),(1,1),(1,2)],
    ],
    'Z': [
        [(0,0),(1,0),(1,1),(2,1)],
        [(2,0),(1,1),(2,1),(1,2)],
        [(0,1),(1,1),(1,2),(2,2)],
        [(1,0),(0,1),(1,1),(0,2)],
    ],
}

def new_grid():
    return [[None for _ in range(COLS)] for _ in range(ROWS)]

class Piece:
    def __init__(self, kind, grid):
        self.kind = kind
        self.rot = 0
        self.shape = SHAPES[kind]
        self.color = COLORS[kind]
        self.x = 3 if kind != 'I' else 2
        self.y = -2
        self.grid = grid

    def tiles(self, rot=None, x=None, y=None):
        r = self.rot if rot is None else rot
        ox = self.x if x is None else x
        oy = self.y if y is None else y
        return [(ox + dx, oy + dy) for dx, dy in self.shape[r]]

    def valid(self, rot=None, x=None, y=None):
        for tx, ty in self.tiles(rot, x, y):
            if tx < 0 or tx >= COLS or ty >= ROWS:
                return False
            if ty >= 0 and self.grid[ty][tx] is not None:
                return False
        return True

    def move(self, dx, dy):
        if self.valid(x=self.x+dx, y=self.y+dy):
            self.x += dx; self.y += dy
            return True
        return False

    def rotate(self, dir=1):
        new_rot = (self.rot + dir) % 4
        kicks = [(0,0),(1,0),(-1,0),(0,-1),(2,0),(-2,0)]
        for kx, ky in kicks:
            if self.valid(rot=new_rot, x=self.x+kx, y=self.y+ky):
                self.rot = new_rot
                self.x += kx; self.y += ky
                return True
        return False

    def lock(self):
        for tx, ty in self.tiles():
            if 0 <= ty < ROWS:
                self.grid[ty][tx] = self.color

def clear_lines(grid):
    full = [i for i,row in enumerate(grid) if all(cell is not None for cell in row)]
    for i in full:
        del grid[i]
        grid.insert(0, [None]*COLS)
    return len(full)

def bag_generator():
    kinds = list(SHAPES.keys())
    while True:
        random.shuffle(kinds)
        for k in kinds:
            yield k
