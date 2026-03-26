"""
Database module
"""

from sqlite3 import connect

def get_database_connection():
    """Connect to the SQLite database"""

    con = connect('config.db', autocommit=True)

    return con.cursor()
