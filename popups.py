"""
Popup windows
"""

from __future__ import annotations
from tkinter import E, W, StringVar
from tkinter.ttk import Frame, Radiobutton
from typing import TYPE_CHECKING

import buttons
from constants import modes
import game_statistics
from structures import Popup


if TYPE_CHECKING:
    from app import App


class OptionsPopup(Popup):
    """Options popup window"""

    def __init__(self, root: App):
        super().__init__(root)

        game_config = root.game_config

        top = Frame(self)
        bottom = Frame(self)

        top.grid(row=0, column=0)
        bottom.grid(row=1, column=0, columnspan=2, sticky=E)

        # Options title
        self.title_label(text='Options').grid(in_=top, pady=10)

        # "Always remember my selection" checkbox
        buttons.remember_selection(self).grid(in_=top, sticky=W, padx=10, pady=(5, 0))

        # "Show popups" checkbox
        buttons.popups(self).grid(in_=top, sticky=W, padx=10)

        # OK and Cancel buttons
        ok = buttons.ok(self, lambda: (game_config.save(), self.destroy()))
        ok.grid(in_=bottom, row=0, column=0, padx=5, pady=10)

        cancel = buttons.cancel(self, lambda: (game_config.load(), self.destroy()))
        cancel.grid(in_=bottom, row=0, column=1, padx=(5, 20), pady=10)


class StatisticsPopup(Popup):
    """Statistics popup window"""

    def __init__(self, root: App):
        super().__init__(root)

        self.container = Frame(self)
        self.container.grid(row=0, column=0)

        top = Frame(self.container)
        left = Frame(self.container)
        right = Frame(self.container)
        bottom = Frame(self.container)

        top.grid(row=0, column=0, columnspan=2)
        left.grid(row=1, column=0)
        right.grid(row=1, column=1)
        bottom.grid(row=2, column=0, columnspan=2, sticky=E)

        wins_label_var = self.wins_label_var = StringVar()
        ties_label_var = self.ties_label_var = StringVar()
        losses_label_var = self.losses_label_var = StringVar()

        mode_var = self.mode_var = StringVar()
        mode_var.set('all')

        # Statistics title
        self.title_label(text='Statistics').grid(in_=top, pady=10)

        # Radiobuttons for all modes
        for mode in ('all', *modes):
            Radiobutton(
                self,
                text=mode,
                variable=mode_var,
                value=mode,
                command=self._sync
            ).grid(in_=left, padx=(10, 30), sticky=W)

        # Labels for wins, ties and losses
        self.label(var=wins_label_var).grid(in_=right, padx=(30, 10))
        self.label(var=ties_label_var).grid(in_=right, padx=(30, 10))
        self.label(var=losses_label_var).grid(in_=right, padx=(30, 10))

        # OK and Cancel buttons
        buttons.ok(self, self.destroy).grid(in_=bottom, row=0, column=0, padx=5, pady=10)
        buttons.cancel(self, self.destroy).grid(in_=bottom, row=0, column=1, padx=(5, 20), pady=10)

        self._sync()

    def _sync(self):
        """Sync all labels"""

        mode = self.mode_var.get()

        self.wins_label_var.set(f'Wins: {game_statistics.get_wins(mode)}')
        self.ties_label_var.set(f'Ties: {game_statistics.get_ties(mode)}')
        self.losses_label_var.set(f'Losses: {game_statistics.get_losses(mode)}')
