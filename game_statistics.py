"""
Statistics module
"""

from typing import Literal

from db import get_database_connection

LOSS, TIE, WIN = 0, 1, 2


def create_table():
    """Create the statistics table if it doesn't exist yet"""

    # # Create connection and cursor
    db = get_database_connection()

    # Set everything up
    db.execute('''
        CREATE TABLE IF NOT EXISTS statistics (
            mode text,
            result integer
        )
    ''')

    db.close()


def _push(mode: str, result: Literal[0, 1, 2]):
    "Adds a game to the statistics"

    db = get_database_connection()

    db.execute(f'INSERT INTO statistics VALUES ("{mode}", {result})')

    db.close()


def add_loss(mode: str):
    """Insert a lost game to the statistics"""

    _push(mode, LOSS)


def add_tie(mode: str):
    """Insert a tied game to the statistics"""

    _push(mode, TIE)


def add_win(mode: str):
    """Insert a won game to the statistics"""

    _push(mode, WIN)


def _query(result: int, mode: str) -> int:
    db = get_database_connection()

    db.execute(f'''
        SELECT COUNT(*) FROM statistics
        WHERE result = {result} AND (mode = "{mode}" OR {mode == 'all'})
    ''')

    count = db.fetchone()[0]

    db.close()

    return count

def get_losses(mode: str):
    """Total amount of lost games"""

    return _query(LOSS, mode)


def get_ties(mode: str):
    """Total amount of tied games"""

    return _query(TIE, mode)


def get_wins(mode: str):
    """Total amount of won games"""

    return _query(WIN, mode)
