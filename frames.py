"""
Frames module
"""

from __future__ import annotations
from math import sqrt
from tkinter import DISABLED, NORMAL
from tkinter.ttk import Label, OptionMenu
from typing import TYPE_CHECKING

import buttons
from constants import USER, modes, size_options
from coordinates import Coordinate
from structures import AppFrame, GameButton


if TYPE_CHECKING:
    from app import App
    from tkinter import Menu, StringVar


def create_game_buttons(controller: AppFrame, size: int, on_click: callable):
    """Create a list of game buttons, each mapped to a coordinate on the board"""

    game_buttons: list[GameButton] = []

    for i in range(size ** 2):
        coord = Coordinate(limit=size, index=i)

        game_buttons.append(
            GameButton(controller, coordinate=coord, on_click=on_click)
        )

    return game_buttons


class HomePage(AppFrame):
    """Home page frame"""

    def __init__(self, root: App):
        super().__init__(root, width=315, height=306, style='Home.TFrame')

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        game_config = self.game_config

        self.__label(text='Tic Tac Toe', font_size=20).grid(pady=(10, 20))

        # Board Size label
        self.__label(text='Board Size').grid()

        # Size option menu
        self.__option_menu(game_config.size_var, size_options).grid(pady=(0, 20))

        # Mode label
        self.__label(text='Mode').grid()

        # Mode option menu
        self.mode_menu = self.__option_menu(game_config.mode_var, modes)
        self.mode_menu.grid(pady=(0, 20))

        # Start Game button. Will save the game configuration and start the game
        buttons.start_game(self).grid(pady=(10, 0))

        # Remember selection checkbox
        remember_selection_button = buttons.remember_selection(self)
        remember_selection_button.grid(pady=(10, 0))

        # Sync all option menus
        self.__sync()

    def __label(self, text, *, font_size = 16):
        """Create a label with the given text and font size"""

        return Label(self, font=('Helvetica', font_size), text=text, anchor='center') # anchor?

    def __option_menu(self, variable: StringVar, values: tuple[str]):
        """Create an option menu with the given variable and options"""

        return OptionMenu(
            self,
            variable,
            variable.get(),
            *values,
            command=lambda _: self.__sync()
        )

    def __sync(self):
        game_config = self.game_config
        size = game_config.size

        menu = self.mode_menu['menu']

        # Workaround to not let type checking infer this as OptionMenu
        if TYPE_CHECKING:
            menu = Menu()

        for index, mode in enumerate(modes):
            # 3x3 board can handle all different modes
            if size == 3:
                menu.entryconfigure(index, state=NORMAL)
            # 4x4 board can handle modes up to medium
            elif size == 4:
                if mode in ('random', 'easy', 'medium'):
                    menu.entryconfigure(index, state=NORMAL)
                else:
                    menu.entryconfigure(index, state=DISABLED)

                    # If an unsupported mode is selected, select random mode
                    if game_config.mode == mode:
                        game_config.mode = 'random'
            # 5x5 board can only handle random and easy mode
            elif size == 5:
                if mode in ('random', 'easy'):
                    menu.entryconfigure(index, state=NORMAL)
                else:
                    menu.entryconfigure(index, state=DISABLED)

                    # If an unsupported mode is selected, select random mode
                    if game_config.mode == mode:
                        game_config.mode = 'random'

    def show(self):
        self.root.container.configure(width=315, height=306)

        super().show()


class GamePage(AppFrame):
    """Game page frame"""

    def __init__(self, root: App):
        super().__init__(root)

        self.buttons: list[GameButton] = []

    def show(self):
        def on_click(button: GameButton):
            self.game.make_move(button.coordinate.index, USER)

        self.buttons = create_game_buttons(self, self.game.size, on_click)

        self.root.container.configure(
            width=self.game.size * 105,
            height=self.game.size * 102
        )

        super().show()

    def clear_buttons(self):
        "Destroys all buttons currently in the gamepage"

        for button in self.buttons:
            button.destroy()

        self.buttons.clear()

    @property
    def size(self):
        # Return the square root of the amount of buttons in the gamepage
        return int(sqrt(len(self.buttons)))


all_frames = (HomePage, GamePage)
