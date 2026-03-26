"""
Contains base classes for app frames and pop-up windows
"""

from __future__ import annotations
from tkinter import ACTIVE, DISABLED, NORMAL, Toplevel
from tkinter.ttk import Button, Frame, Label
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app import App
    from coordinates import Coordinate
    from tkinter import StringVar


class Base:
    """Base class for AppFrame and Popup with easy access to frequently used attributes"""

    def __init__(self, root: App):
        self.root = root

    @property
    def game(self):
        """Current game instance"""

        return self.root.game

    @property
    def game_buttons(self):
        """List of game buttons"""

        return self.root.game_page.buttons

    @property
    def game_config(self):
        """Current game configuration"""
        return self.root.game_config


class AppFrame(Base, Frame):
    """Base class for app frames"""

    def __init__(self, root: App, **kwargs):
        Base.__init__(self, root)
        Frame.__init__(self, root.container, **kwargs)

    def show(self):
        """Make this frame visible"""

        self.tkraise()

        self.root.top_frame = self.__class__.__name__

    @property
    def visible(self):
        """Whether this frame is visible"""

        return self.root.top_frame == self.__class__.__name__


class Popup(Base, Toplevel):
    """Base class for pop-up windows"""

    def __init__(self, root: App):
        Base.__init__(self, root)
        Toplevel.__init__(self, root)

        self.resizable(False, False)
        self.grab_set()

    def title_label(self, *, text: str):
        """Create a title label for the popup"""

        return Label(self, font=('Helvetica', 16), text=text)

    def label(self, *, text: str = None, var: StringVar = None):
        """Create a standard label for the popup"""

        label = Label(self, font=('Helvetica', 12))

        if text:
            label.config(text=text)

        if var:
            label.config(textvariable=var)

        return label


class GameButton(Button):
    def __init__(self, controller: AppFrame, *, coordinate: Coordinate, on_click: callable):
        super().__init__(
            controller,
            style='Game.TButton',
            command=lambda: on_click(self)
        )

        self.coordinate = coordinate

        self.grid(
            row=coordinate.y,
            column=coordinate.x,
            ipadx=10,
            ipady=30
        )

    def set_active(self, active: bool):
        "Sets the button to active state"

        if self['state'] == DISABLED:
            return

        self['state'] = ACTIVE if active else NORMAL

    def set_disabled(self, disabled: bool):
        "Sets the button to disabled state"

        self['state'] = DISABLED if disabled else NORMAL
