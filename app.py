"""
Application module
"""

from tkinter import NSEW, Tk, messagebox
from tkinter.ttk import Frame, Style

from frames import AppFrame, GamePage, HomePage, all_frames
from game import Game
from game_config import GameConfig
import game_statistics
from menubar import Menubar


def create_style(root: 'App'):
    """Configure style for the application"""

    style = Style(root)

    style.theme_use('vista')

    style.configure('TCheckbutton', background='white')
    style.configure('TFrame', background='white')
    style.configure('TLabel', background='white')
    style.configure('TMenubutton', background='white', font=('Helvetica', 15))
    style.configure('TRadiobutton', background='white')

    style.configure('Home.TButton', font=('Helvetica', 18))

    style.configure('Game.TButton', width=5, font=('Helvetica', 20))
    style.map(
        'Game.TButton',
        foreground=[('disabled', 'black'), ('active', 'grey'), ('focus', 'grey')]
    )

    return style


def create_frames(root: 'App'):
    """Initialize all frames for the application"""

    frames: dict[str, AppFrame] = {}

    for F in all_frames:
        frame = frames[F.__name__] = F(root)

        frame.grid(row=0, column=0, sticky=NSEW)

    return frames

class App(Tk):
    """Main application class"""

    def __init__(self):
        super().__init__()

        # Initialize game config and statistics
        self.game_config = GameConfig(self)

        # Ensure statistics table exists
        game_statistics.create_table()

        # Initialize game logic
        self.game = Game(self)

        # Create styles for all ttk widgets
        self.style = create_style(self)

        # Configure main windows properties
        self.title('Tic Tac Toe')
        self.config(menu=Menubar(self))
        self.resizable(False, False) # add this back later
        self.protocol('WM_DELETE_WINDOW', self.before_exit)

        # Create a container to store all frames
        self.container = Frame(self)
        self.container.grid(row=0, column=0)

        # Configure container grid
        self.container.grid_propagate(False)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.top_frame = ''
        self.frames = create_frames(self)

        if self.game_config.remember_selection:
            self.game.start()
        else:
            self.home_page.show()

    def before_exit(self):
        """Ask for user confirmation before closing the window if a game is still in progress"""

        # If the user is not playing, close the window normally
        if not self.game.playing:
            self.destroy()
            return

        # Ask the user if they want to exit
        response = messagebox.askyesno(
            'Tic Tac Toe',
            'You still have a game in progress. Do you want to exit?'
        )

        # If the user confirmed, close the window. Otherwise, do nothing.
        if response:
            self.destroy()

    @property
    def home_page(self) -> HomePage:
        """Home page frame"""

        return self.frames['HomePage']

    @property
    def game_page(self) -> GamePage:
        """Game page frame"""

        return self.frames['GamePage']
