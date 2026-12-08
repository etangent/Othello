import pygame
from Model import Model

WIDTH, HEIGHT = 600, 600
BG_COLOR = (0, 128, 0)
LINE_COLOR = (0, 0, 0)
W_COLOR = (255, 255, 255)
B_COLOR = (0, 0, 0)
OPTION_COLOR = (100, 100, 100)
HIGHLIGHT_COLOR = (255, 255, 0)

class View:
    def draw_board(screen, model: Model, last_move=None):
        screen.fill(BG_COLOR)
        CELL_SIZE = WIDTH // model.size
        for i in range(1, model.size):
            pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), 2)
            pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), 2)


        options = model.get_legal_moves(model.current_player)
        for r in range(model.size):
            for c in range(model.size):
                mark = model.board[r][c]
                center_x = c * CELL_SIZE + CELL_SIZE // 2
                center_y = r * CELL_SIZE + CELL_SIZE // 2


                if mark == 'W':
                    pygame.draw.circle(screen, W_COLOR, (center_x, center_y), CELL_SIZE // 2 - 5)
                elif mark == 'B':
                    pygame.draw.circle(screen, B_COLOR, (center_x, center_y), CELL_SIZE // 2 - 5)
                elif (r, c) in options:
                    pygame.draw.circle(screen, OPTION_COLOR, (center_x, center_y), CELL_SIZE // 2 - 5, 4)

                if last_move and (r, c) == last_move:
                    pygame.draw.circle(screen, HIGHLIGHT_COLOR, (center_x, center_y), CELL_SIZE // 2 - 2, 3)