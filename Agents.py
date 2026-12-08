from Model import Model
import random, math, time

class RandomBot:
    def __init__(self, name: str = "RandomBot"):
        self.name = name
        self.nodes_visited = 1

    def choose_move(self, game: Model) -> tuple[int, int] | None:
        options = game.get_legal_moves(game.current_player)
        time.sleep(0)
        if not options:
            return None
        return random.choice(game.get_legal_moves(game.current_player))

class MinimaxBot:
    def __init__(self, depth=4, name: str = "MinimaxBot"):
        self.name = name
        self.nodes_visited = 0
        self.depth = depth

    def choose_move(self, game: Model) -> tuple[int, int]:
        self.nodes_visited = 0
        bot_symbol = game.current_player
        best_score = -math.inf
        best_move = None

        for move in game.get_legal_moves(bot_symbol):
            game.make_move(*move)
            score = self._minimax(self.depth, -math.inf, math.inf, game, is_maximizing=False, bot_symbol=bot_symbol)
            game.undo_move(*move)
            if score > best_score:
                best_score = score
                best_move = move
        # there were no legal moves and you must pass
        if best_move is None:
            return None

        return best_move

    def _minimax(self, depth, alpha, beta, game: Model, is_maximizing: bool, bot_symbol: str) -> float:
        depth -= 1
        self.nodes_visited += 1
        result = game.check_winner()

        if result is None:
            pass
        elif result == 'Draw':
            return 0
        elif result == bot_symbol:
            return 6767676767
        else:
            return -6767676767

        if depth == 0:
            return self._heuristic(game, bot_symbol)

        # AI step
        if is_maximizing:
            best_score = -math.inf
            for move in game.get_legal_moves(bot_symbol):
                game.make_move(*move)
                score = self._minimax(depth, alpha, beta, game, False, bot_symbol)
                game.undo_move(*move)
                best_score = max(best_score, score)
                if best_score >= beta:
                    break
                alpha = max(alpha, best_score)
            if best_score == -math.inf:
                game.skip()
                best_score = self._minimax(depth+1, alpha, beta, game, False, bot_symbol)
                game.undo_move(-1, -1)
                alpha = max(alpha, best_score)
            return best_score

        # Opponent step
        else:
            best_score = math.inf
            for move in game.get_legal_moves('B' if bot_symbol == 'W' else 'W'):
                game.make_move(*move)
                score = self._minimax(depth, alpha, beta, game, True, bot_symbol)
                game.undo_move(*move)
                best_score = min(best_score, score)
                if best_score <= alpha:
                    break
                beta = min(beta, best_score)
            if best_score == math.inf:
                game.skip()
                best_score = self._minimax(depth+1, alpha, beta, game, True, bot_symbol)
                game.undo_move(-1, -1)
                beta = min(beta, best_score)
            return best_score

    def _heuristic(self, game: Model, bot_symbol):
        WEIGHT_MATRIX = [
            [ 100, -20,  10,   5,   5,  10, -20,  100],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [ 100, -20,  10,   5,   5,  10, -20,  100],
        ]
        moves_left = 0
        for row in game.board:
            for thing in row:
                if thing == ' ':
                    moves_left += 1

        if moves_left < 7:
            WEIGHT_MATRIX = [[1] * 8 for _ in range(8)]
            WEIGHT_MATRIX[0][0] = 4
            WEIGHT_MATRIX[7][0] = 4
            WEIGHT_MATRIX[0][7] = 4
            WEIGHT_MATRIX[7][7] = 4

        score = 0
        for i in range(len(game.board)):
            for j in range(len(game.board[i])):
                s = game.board[i][j]
                weight = WEIGHT_MATRIX[i][j]
                if s == ' ':
                    continue
                if s == bot_symbol:
                    score += weight
                else:
                    score -= weight

        # Too expensive
        # score += 5 * (
        #     len(game.get_legal_moves(bot_symbol))
        #     - len(game.get_legal_moves('B' if bot_symbol == 'W' else 'W'))
        # )

        return score