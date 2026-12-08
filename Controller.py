import asyncio

import pygame, sys, time
from View import *
from Agents import *
from Model import Model

class Controller:
    def __init__(self, player_w=None, player_b=None):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = Model()
        self.players = {'W': player_w, 'B': player_b}
        self.last_status = "Your Turn (W) - Press R to Reset"


    async def run(self):
        human_moved = False
        last_move = None
        player_w_wins = 0
        player_b_wins = 0
        while True:
            active_agent = self.players[self.model.current_player]

            
            if self.model.is_terminal() and self.players['W'] != None and self.players['B'] != None:
                self.model = Model()
                self.last_status = "Game Reset! Press R anytime."

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.model = Model()
                    self.last_status = "Game Reset! Press R anytime."

                if event.type == pygame.MOUSEBUTTONDOWN and active_agent == None and not self.model.is_terminal():
                    mx, my = event.pos
                    if mx < WIDTH and my < HEIGHT:
                        CELL_SIZE = WIDTH // self.model.size
                        move = (my // CELL_SIZE, mx // CELL_SIZE)
                        available = self.model.get_legal_moves(self.model.current_player)
                        if available is not None and move in available:
                            self.model.make_move(*move)
                            winner = self.model.check_winner()
                            human_moved = True
                            last_move = move
                        elif not available:
                            self.model.skip()
                            human_moved = True

            if self.model.is_terminal():
                winner = self.model.check_winner()
                result = f"Winner: {winner}!" if winner else "Draw!"
                pygame.display.set_caption(f"GAME OVER - {result} | Press R to Restart")
            elif human_moved:
                pygame.display.set_caption("Human moved")

            View.draw_board(self.screen, self.model, last_move=last_move)
            pygame.display.flip()
            self.clock.tick(60)
            await asyncio.sleep(0)

            active_agent = self.players[self.model.current_player]
            if active_agent != None and not self.model.is_terminal():
                View.draw_board(self.screen, self.model)
                pygame.display.flip()
                start_time = time.perf_counter()
                move = active_agent.choose_move(self.model)
                elapsed_ms = (time.perf_counter() - start_time) * 1000
                if move == None:
                    self.model.skip()
                else:
                    self.model.make_move(*move)
                self.last_status = f"AI played a move in {elapsed_ms} ms!"
                human_moved = False
                last_move = move

            # Update Window Caption
            if self.model.is_terminal():
                winner = self.model.check_winner()
                result = f"Winner: {winner}!" if winner else "Draw!"
                if winner == 'W':
                    player_w_wins += 1
                elif winner == "B":
                    player_b_wins += 1
                if self.players['W'] != None and self.players['B'] != None:
                    print(f"\nWhite has won {player_w_wins} times")
                    print(f"Black has won {player_b_wins} times \n")
                pygame.display.set_caption(f"GAME OVER - {result} | Press R to Restart")
            elif not human_moved:
                pygame.display.set_caption(self.last_status)


            View.draw_board(self.screen, self.model, last_move=last_move)
            pygame.display.flip()
            self.clock.tick(60)
            await asyncio.sleep(0)