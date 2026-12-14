import chess

from core.reconstruct import Status
from core.stream import Debouncer, Tracker
from core.state import observe


def test_tracker_recognizes_castling():
    fen = "4k3/8/8/8/8/8/8/4K2R w K - 0 1"
    board = chess.Board(fen)
    t = Tracker(board, 3, 1)

    expected_board = chess.Board(fen)
    expected_board.push_uci("e1g1")
    castled = observe(expected_board)

    assert t.update(castled) == (Status.UNRELIABLE_SIGNAL, None)
    assert t.update(castled) == (Status.UNRELIABLE_SIGNAL, None)
    assert t.update(castled) == (Status.MOVE, chess.Move.from_uci("e1g1"))

    assert board.fen() == expected_board.fen()


def test_tracker_recognizes_en_passant():
    fen = "4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1"
    board = chess.Board(fen)
    t = Tracker(board, 3, 1)

    expected_board = chess.Board(fen)
    expected_board.push_uci("e5d6")
    after_en_passant = observe(expected_board)

    assert t.update(after_en_passant) == (Status.UNRELIABLE_SIGNAL, None)
    assert t.update(after_en_passant) == (Status.UNRELIABLE_SIGNAL, None)
    assert t.update(after_en_passant) == (Status.MOVE, chess.Move.from_uci("e5d6"))

    assert board.fen() == expected_board.fen()
