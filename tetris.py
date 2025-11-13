


import pygame
import sys

from model import WIDTH, HEIGHT, FPS, GRID, COLS, CELL
from controller import TetrisController
from view import draw_playfield

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Tetris (Python/Pygame)")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)
    big = pygame.font.Font(None, 56)
    controller = TetrisController()

    while True:
        dt = clock.tick(FPS)
        now = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if controller.game_over:
                    if event.key == pygame.K_r:
                        controller.__init__()  # reset
                    continue
                if event.key == pygame.K_p:
                    controller.paused = not controller.paused
                if controller.paused: continue
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    controller.current.move(-1,0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    controller.current.move(1,0)
                elif event.key in (pygame.K_UP, pygame.K_w, pygame.K_x):
                    controller.current.rotate(1)
                elif event.key == pygame.K_z:
                    controller.current.rotate(-1)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    controller.soft_drop = True
                elif event.key in (pygame.K_SPACE,):
                    controller.hard_drop()
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    controller.soft_drop = False

        if not controller.paused and not controller.game_over:
            controller.fall_time += now - controller.last_tick
            step = 30 if controller.soft_drop else controller.fall_interval
            while controller.fall_time >= step:
                controller.fall_time -= step
                if not controller.current.move(0,1):
                    controller.lock_and_spawn()

        controller.last_tick = now

        # Draw
        screen.fill((0,0,0))
        ghost_tiles = controller.get_ghost_tiles()
        draw_playfield(screen, controller.grid, controller.current, ghost_tiles)

        # Side panel
        panel_x = COLS*CELL + 10
        def text(line, y, size=28):
            f = font if size==28 else big
            img = f.render(line, True, GRID)
            screen.blit(img, (panel_x, y))

        text("TETRIS", 10, size=56)
        text(f"Score: {controller.score}", 90)
        text(f"Lines: {controller.lines}", 120)
        text(f"Level: {controller.level}", 150)
        text("Next:", 190)

        # draw next piece preview
        nx = panel_x
        ny = 220
        tiles = controller.next_piece.tiles(x=0, y=0)
        minx = min(t[0] for t in tiles)
        maxx = max(t[0] for t in tiles)
        miny = min(t[1] for t in tiles)
        pygame.draw.rect(screen, GRID, (panel_x-4, ny-4, CELL*4+8, CELL*4+8), 2)
        for dx, dy in tiles:
            px = nx + (dx - minx)*CELL
            py = ny + (dy - miny)*CELL
            pygame.draw.rect(screen, controller.next_piece.color, (px, py, CELL, CELL))
            pygame.draw.rect(screen, GRID, (px, py, CELL, CELL), 1)

        # controls
        text("←/→ : Move", 380)
        text("↑ / X : Rotate", 410)
        text("Z : Rot CCW", 440)
        text("↓ : Soft drop", 470)
        text("Space : Hard drop", 500)
        text("P : Pause   R : Restart", 530)
        text("Esc : Quit", 560)

        if controller.paused:
            overlay = pygame.Surface((COLS*CELL, controller.grid.__len__()*CELL), pygame.SRCALPHA)
            overlay.fill((0,0,0,160))
            screen.blit(overlay, (0,0))
            ptxt = big.render("PAUSED", True, GRID)
            screen.blit(ptxt, (COLS*CELL//2 - ptxt.get_width()//2, HEIGHT//2 - 40))

        if controller.game_over:
            overlay = pygame.Surface((COLS*CELL, controller.grid.__len__()*CELL), pygame.SRCALPHA)
            overlay.fill((0,0,0,190))
            screen.blit(overlay, (0,0))
            g1 = big.render("GAME OVER", True, GRID)
            g2 = font.render("Press R to restart or Esc to quit", True, GRID)
            screen.blit(g1, (COLS*CELL//2 - g1.get_width()//2, HEIGHT//2 - 50))
            screen.blit(g2, (COLS*CELL//2 - g2.get_width()//2, HEIGHT//2 + 10))

        pygame.display.flip()

