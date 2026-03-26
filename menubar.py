"""
Menubar module
"""

from __future__ import annotations
from tkinter import DISABLED, NORMAL, Menu, messagebox
from typing import TYPE_CHECKING

import game_statistics
from popups import OptionsPopup, StatisticsPopup
from structures import Base


if TYPE_CHECKING:
    from app import App


class Menubar(Base, Menu):
    def __init__(self, root: App):
        Base.__init__(self, root)
        Menu.__init__(self, root, tearoff=0, postcommand=self.__sync)

        game_menu = self.game_menu = Menu(self, tearoff=0)

        def new_game():
            if not root.game_page.visible:
                return

            if root.game.playing and root.game_config.popups:
                quit_game = messagebox.askyesnocancel(
                    'Tic Tac Toe',
                    'Do you want to quit the current game and start a new one? This will count as a loss in your statistics.'
                )

                if not quit_game:
                    return

                game_statistics.add_loss(root.game.mode)

            root.game.reset()

            if not root.game_config.remember_selection:
                root.home_page.show()

        game_menu.add_command(
            label='New Game',
            accelerator='F2',
            command=new_game
        )
        root.bind_all('<F2>', lambda _: new_game())

        game_menu.add_separator()

        game_menu.add_command(
            label='Undo',
            accelerator='Ctrl+Z',
            command=root.game.undo
        )
        root.bind_all('<Control-z>', lambda _: root.game.undo())

        def hint():
            if not root.game_page.visible or root.game.game_over or root.game.size > 3:
                return

            root.game.hint()

        game_menu.add_command(
            label='Hint',
            accelerator='H',
            command=hint
        )
        root.bind_all('<h>', lambda _: hint())

        game_menu.add_separator()

        def statistics():
            StatisticsPopup(root).mainloop()

        game_menu.add_command(
            label='Statistics',
            accelerator='F4',
            command=statistics
        )
        root.bind_all('<F4>', lambda _: statistics())

        def options():
            OptionsPopup(root).mainloop()

        game_menu.add_command(
            label='Options',
            accelerator='F5',
            command=options
        )
        root.bind_all('<F5>', lambda _: options())

        game_menu.add_separator()

        game_menu.add_command(
            label='Exit',
            command=root.before_exit
        )

        self.add_cascade(label='Game', menu=game_menu)

    def __sync(self):
        game = self.game
        game_page = self.root.game_page

        # a new game can be started only while the gamepage is visible
        new_game_state = NORMAL if game_page.visible else DISABLED

        # moves can only be undone while playing and if there is more than one move made
        undo_state = NORMAL if game.playing and len(
            game.history) > 0 else DISABLED

        # a hint can only be shown while the gamepage is visible and the game is not over
        # for now, until further optimalization, hints can only be used on 3x3 boards
        hint_state = NORMAL if game_page.visible and not game.game_over and game.size == 3 else DISABLED

        # configure all menu entries
        self.game_menu.entryconfigure(0, state=new_game_state)
        self.game_menu.entryconfigure(2, state=undo_state)
        self.game_menu.entryconfigure(3, state=hint_state)
