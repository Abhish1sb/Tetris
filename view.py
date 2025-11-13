# view.py - Tetris View (drawing and rendering)
import pygame
from model import CELL, COLS, ROWS, WIDTH, HEIGHT, BG, GRID

def draw_cell(surf, x, y, color):
    px, py = x * CELL, y * CELL
    rect = pygame.Rect(px, py, CELL, CELL)
    pygame.draw.rect(surf, color, rect)
    edge = tuple(max(0, int(c * 0.7)) for c in color)
    pygame.draw.rect(surf, edge, rect, 1)

def draw_grid_lines(surf):
    for c in range(COLS+1):
        x = c*CELL
        pygame.draw.line(surf, GRID, (x,0), (x,HEIGHT), 1)
    for r in range(ROWS+1):
        y = r*CELL
        pygame.draw.line(surf, GRID, (0,y), (COLS*CELL,y), 1)

def draw_playfield(screen, grid, current, ghost_tiles):
    play_surf = pygame.Surface((COLS*CELL, ROWS*CELL))
    play_surf.fill(BG)
    for y in range(ROWS):
        for x in range(COLS):
            if grid[y][x]:
                draw_cell(play_surf, x, y, grid[y][x])
    for tx, ty in ghost_tiles:
        if ty >= 0:
            px, py = tx*CELL, ty*CELL
            pygame.draw.rect(play_surf, GRID, (px, py, CELL, CELL), 1)
    for tx, ty in current.tiles():
        if ty >= 0:
            draw_cell(play_surf, tx, ty, current.color)
    screen.blit(play_surf, (0,0))
