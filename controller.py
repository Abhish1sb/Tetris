# controller.py - Tetris Controller (game loop, input, coordination)
import pygame
import sys
from model import new_grid, Piece, clear_lines, bag_generator, COLS, ROWS, WIDTH, HEIGHT, BG, GRID
from view import draw_cell, draw_grid_lines, draw_playfield

class TetrisController:
    def __init__(self):
        self.grid = new_grid()
        self.gen = bag_generator()
        self.current = Piece(next(self.gen), self.grid)
        self.next_piece = Piece(next(self.gen), self.grid)
        self.fall_time = 0
        self.fall_interval = 800
        self.soft_drop = False
        self.paused = False
        self.game_over = False
        self.score = 0
        self.lines = 0
        self.level = 1
        self.last_tick = pygame.time.get_ticks()

    def hard_drop(self):
        dist = 0
        while self.current.move(0,1):
            dist += 1
        self.score += 2*dist
        self.lock_and_spawn()

    def lock_and_spawn(self):
        self.current.lock()
        cleared = clear_lines(self.grid)
        if cleared:
            add = {1:100, 2:300, 3:500, 4:800}.get(cleared, 1200)
            self.score += add * self.level
            self.lines += cleared
            self.level = 1 + self.lines // 10
            self.fall_interval = max(100, 800 - (self.level-1)*60)
        self.current = self.next_piece
        self.next_piece = Piece(next(self.gen), self.grid)
        for tx, ty in self.current.tiles():
            if ty >= 0 and self.grid[ty][tx] is not None:
                self.game_over = True
                return
            if ty < 0 and self.grid[0][tx] is not None:
                self.game_over = True
                return
        if not self.current.valid():
            self.game_over = True

    def get_ghost_tiles(self):
        ghost_y = self.current.y
        while self.current.valid(x=self.current.x, y=ghost_y+1):
            ghost_y += 1
        return [ (tx, ty) for tx, ty in self.current.tiles(y=ghost_y) if ty >= 0 ]
