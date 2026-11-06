import unittest
import sqlite3

class TestDatabase(unittest.TestCase):

    def test_insert_application(self):
        conn = sqlite3.connect(":memory")

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                     id INTEGER PRIMARY KEY AUTOINCREMENT,
                     company TEXT NOT NULL,
                     position TEXT NOT NULL,
                     date TEXT NOT NULL,
                     status TEXT NOT NULL
                     )

        """)


        conn.execute(
            """
            INSERT INTO applications
            (company, position, date, status)
            VALUES (?, ?, ?, ?)
        """, (
            "Ibotta",
            "Software Engineer Intern",
            "2026-09-13",
            "Interview"
        )
        )

        result = conn.execute(
            "SELECT company from applications"
        ).fetchone()

        self.assertEqual(result[0], "Ibotta")

        conn.close()
    
    if __name__ == "__main__":
        unittest.amin()