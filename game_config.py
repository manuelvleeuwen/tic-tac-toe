"""
Game config module
"""

from __future__ import annotations
from tkinter import BooleanVar, StringVar
from typing import TYPE_CHECKING

from db import get_database_connection
from structures import Base

if TYPE_CHECKING:
    from app import App


class GameConfig(Base):
    def __init__(self, root: App):
        super().__init__(root)

        self.remember_selection_var = BooleanVar()
        self.popups_var = BooleanVar()
        self.size_var = StringVar()
        self.mode_var = StringVar()

        db = get_database_connection()

        db.execute('''
            CREATE TABLE IF NOT EXISTS config (
                remember_selection integer,
                popups integer,
                size integer,
                mode text
            )
        ''')

        db.execute('SELECT COUNT(*) FROM config')

        count = db.fetchone()[0]

        if count == 0:
            db.execute('INSERT INTO config VALUES (FALSE, TRUE, 3, "random")')

        db.close()

        # Load all config into the variables
        self.load()

    def load(self):
        """Load game config from the database into the config variables"""

        db = get_database_connection()

        db.execute('SELECT remember_selection, popups, size, mode FROM config WHERE oid = 1')

        self.remember_selection, self.popups, self.size, self.mode = db.fetchone()

        db.close()

    def save(self):
        """Save the current config variables to the database"""

        db = get_database_connection()

        db.execute(f'''
            UPDATE config SET
            remember_selection = {self.remember_selection},
            popups = {self.popups},
            size = {self.size},
            mode = "{self.mode}"
            WHERE oid = 1
        ''')

        db.close()

    @property
    def remember_selection(self):
        """Whether the user wants to always remember their game config selection"""

        return self.remember_selection_var.get()

    @remember_selection.setter
    def remember_selection(self, value: int):
        self.remember_selection_var.set(value)

    @property
    def popups(self):
        """Whether the user wants to see a popup after each game"""

        return self.popups_var.get()

    @popups.setter
    def popups(self, value: int):
        self.popups_var.set(value)

    @property
    def size(self):
        """The size of the game board"""

        return int(self.size_var.get()[0])

    @size.setter
    def size(self, value: int):
        self.size_var.set(f'{value}x{value}')

    @property
    def mode(self):
        """The difficulty mode of the computer player"""

        return self.mode_var.get()

    @mode.setter
    def mode(self, value: str):
        self.mode_var.set(value)
