"""
Game module
"""

from __future__ import annotations
from tkinter import messagebox
from typing import TYPE_CHECKING, Literal

from algorithms import get_move, hint
from board import Board
from constants import COMPUTER, USER
import game_statistics
from structures import Base


if TYPE_CHECKING:
    from app import App


class Game(Base):
    def __init__(self, root: App):
        super().__init__(root)

        self.board = Board(self.size)
        self.history: list[int] = []

        self.started = False
        self.turn = USER

    def __handle_game_over(self):
        if not self.game_over:
            return

        winner = self.board.get_winner()

        if winner == USER:
            message = f'{USER} won!'
            game_statistics.add_win(self.game_config.mode)
        elif winner == COMPUTER:
            message = f'{COMPUTER} won!'
            game_statistics.add_loss(self.game_config.mode)
        else:
            message = 'It\'s a tie!'
            game_statistics.add_tie(self.game_config.mode)

        if self.game_config.popups:
            messagebox.showinfo('Tic Tac Toe', message)

    def __switch_turns(self):
        if self.turn == USER:
            self.turn = COMPUTER
        else:
            self.turn = USER

    def __sync(self):
        for key, value in self.board.items():
            button = self.game_buttons[key]

            button['text'] = value

            if button['text'] or self.game_over:
                button.set_disabled(True)
            else:
                button.set_disabled(False)

    def hint(self):
        """Display a hint to the user"""
        move = hint(self)

        button = self.game_buttons[move]

        button['text'] = USER
        button.set_active(True)
        button.focus()

    def make_move(self, move: int, turn: Literal['X', 'O']):
        "Makes a move"

        if not self.started:
            self.started = True

        self.board[move] = turn

        self.history.append(move)

        self.__sync()

        self.__handle_game_over()

        self.__switch_turns()

        if self.turn == COMPUTER and not self.game_over:
            self.make_move(get_move(self), COMPUTER)

    def reset(self):
        """Reset the game"""

        self.board.clear()

        self.history.clear()

        # self.root.game_page.clear_buttons()

        self.__sync()

        self.started = False
        self.turn = USER

    def start(self):
        """Start the game"""

        self.root.game_page.clear_buttons()
        self.root.game_page.show()

        self.board.set_size(self.size)

        self.__sync()


    def undo(self):
        """Undo the last pair of moves (computer and user)"""

        if not self.playing or len(self.history) < 2 or self.turn == COMPUTER:
            return

        self.board[self.history.pop()] = ''
        self.board[self.history.pop()] = ''

        self.__sync()

    @property
    def size(self):
        """Current board size"""

        return self.game_config.size

    @property
    def mode(self):
        """Current game mode"""

        return self.game_config.mode

    @property
    def game_over(self):
        """Whether the game is over by win or tie"""

        return self.board.get_winner() is not None or len(self.board.possible_moves()) == 0

    @property
    def playing(self):
        """Whether the game is ongoing"""

        return self.started and not self.game_over
