"""
Algorithms module
"""

from __future__ import annotations
from math import ceil, inf
from random import randint
from typing import TYPE_CHECKING, Literal

from constants import COMPUTER, USER


if TYPE_CHECKING:
    from board import Board
    from game import Game


def minimax(
    board: Board,
    max_depth: int,
    *,
    depth: int = 0,
    alpha: float = -inf,
    beta: float = inf,
    is_maximizing: bool = False,
    maximizing_player: Literal['X', 'O'] = COMPUTER,
    minimizing_player: Literal['X', 'O'] = USER
) -> int:
    """Minimax algorithm to select the best move, given the max search depth"""

    if board.get_winner() == maximizing_player:
        return 100 - depth

    if board.get_winner() == minimizing_player:
        return -100 + depth

    if len(board.possible_moves()) == 0:
        return 0

    if depth >= max_depth:
        return randint(-10, 10)

    moves = board.select_moves()

    if is_maximizing:
        best_score = -inf

        for move in moves:
            board_copy = board.clone()

            board_copy[move] = maximizing_player

            score = minimax(
                board_copy,
                max_depth,
                depth=depth + 1,
                alpha=alpha,
                beta=beta,
                is_maximizing=False,
                maximizing_player=maximizing_player,
                minimizing_player=minimizing_player
            )

            best_score = max(score, best_score)

            alpha = max(alpha, score)

            if alpha >= beta:
                break

        return best_score
    else:
        best_score = inf

        for move in moves:
            board_copy = board.clone()

            board_copy[move] = minimizing_player

            score = minimax(
                board_copy,
                max_depth,
                depth=depth + 1,
                alpha=alpha,
                beta=beta,
                is_maximizing=True,
                maximizing_player=maximizing_player,
                minimizing_player=minimizing_player
            )

            best_score = min(score, best_score)

            beta = min(beta, score)

            if alpha >= beta:
                break

        return best_score


def get_move(game: Game) -> int:
    """Get the best move for the computer given the board and mode"""
    max_depth = 0

    match game.mode:
        case 'easy':
            max_depth = 2
        case 'medium':
            max_depth = ceil(len(game.board.possible_moves()) / game.size)
        case 'hard':
            max_depth = ceil(len(game.board.possible_moves()) / game.size) + 1
        case 'impossible':
            max_depth = inf

    best_score = -inf

    # Prevent "Possibly using variable 'best_move' before assignment" typing error
    best_move = None

    moves = game.board.select_moves()


    for move in moves:
        board_copy = game.board.clone()
        board_copy[move] = COMPUTER

        score = minimax(board_copy, max_depth)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


def hint(game: Game) -> int:
    """The full minimax algorithm to determine the best move for the user to make"""

    best_score = -inf

    # Prevent "Possibly using variable 'best_move' before assignment" typing error
    best_move = None

    moves = game.board.select_moves()

    for move in moves:
        board_copy = game.board.clone()

        board_copy[move] = USER

        score = minimax(
            board_copy,
            inf,
            maximizing_player=USER,
            minimizing_player=COMPUTER
        )

        if score > best_score:
            best_score = score
            best_move = move

    return best_move
