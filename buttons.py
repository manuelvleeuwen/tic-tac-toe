"""
Buttons module
"""

from __future__ import annotations

from tkinter.ttk import Button, Checkbutton
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from structures import AppFrame, Popup

def popups(master: Popup):
    """
    "Show popups" checkbox
    """

    game_config = master.game_config

    return Checkbutton(
        master,
        text='Show popups',
        variable=game_config.popups_var,
        state=['selected' if game_config.popups else '!selected']
    )

def remember_selection(master: AppFrame | Popup):
    """
    "Always remember my selection" checkbox
    """

    game_config = master.game_config

    return Checkbutton(
        master,
        text='Always remember my selection',
        variable=game_config.remember_selection_var,
        state=['selected' if game_config.remember_selection else '!selected']
    )

def ok(master: Popup, command: callable):
    """OK button for popups"""

    return Button(
        master,
        text='OK',
        command=command
    )

def cancel(master: Popup, command: callable):
    """Cancel button for popups"""

    return Button(
        master,
        text='Cancel',
        command=command
    )

def start_game(master: AppFrame):
    """
    "Start Game" button for home page
    """

    return Button(
        master,
        text='Start Game',
        style='Home.TButton',
        command=lambda: (master.game_config.save(), master.game.start())
    )
