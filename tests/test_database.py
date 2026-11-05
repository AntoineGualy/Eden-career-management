import unittest
import sqlite3

class TestDatabase(unittest.TestCase):

    def test_insert_application(self):
        conn = sqlite3.connect(":memory")

        conn.execute("""
            CREATE TABLE applications (
                     id INTEGER PRIMARY KEY AUTOINCREMENT,
                     company TEXT NOT NULL,
                     position TEXT NOT NULL,
                     date TEXT NOT NULL,
                     status TEXT NOT NULL
                     )

        """)