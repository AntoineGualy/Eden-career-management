import unittest
import sqlite3
import tempfile
import os
import sys
from unittest.mock import patch


# Allow the test to import database.py 
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "Python")

    )
)

import database 

class TestDatabase(unittest.TestCase):

    def test_insert_application(self):
        # temporary database
        with tempfile.TemporaryDirectory() as temp_dir:
            test_db = os.path.join(temp_dir, "test.db")


            with sqlite3.connect(test_db) as conn:
                conn.execute(
                    """
                    CREATE TABLE applications (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        company TEXT NOT NULL,
                        position TEXT NOT NULL,
                        date TEXT NOT NULL,
                        status TEXT NOT NULL
                    )
                """
                )
            
            # Run insert_application on test database
            with patch.object(database, "DB_NAME", test_db):
                new_id = database.insert_application(
                    "Ibotta",
                    "Software Engineer Intern",
                    "2026-09-13",
                    "Interview"
                )

            # retrieve the saved application
            with sqlite3.connect(test_db) as conn:
                result = conn.execute(
                    """ 
                    SELECT company, position, date, status
                    FROM applications
                    WHERE id = ?
                    """,
                    (new_id,)
                ).fetchone()
            
            # Verify the results
            self.assertIsNotNone(result)
            self.assertEqual(
                result,
                (
                    "Ibotta",
                    "Software Engineer Intern",
                    "2026-09-13",
                    "Interview"
                )
            )

            
    
    if __name__ == "__main__":
        unittest.amin()