import random
import chess

from core.reconstruct import Status
from core.stream import Tracker
from core.state import observe

def test_tracker_random_games():

    rng = random.Random(1)
    truth = chess.Board()
    board = chess.Board()
    t = Tracker(board, 3, 1)

    for _ in range(50):
        moves = [m for m in truth.legal_moves if m.promotion is None]
        if not moves:
            break
        move = rng.choice(moves)
        truth.push(move)

        seen = observe(truth)

        assert t.update(seen) == (Status.UNRELIABLE_SIGNAL, None)
        assert t.update(seen) == (Status.UNRELIABLE_SIGNAL, None)
        assert t.update(seen) == (Status.MOVE, move)

        assert board.fen() == truth.fen()