import unittest
import sqlite3
import tempfile
import os
import sys
from unittest.mock import patch
from contextlib import closing


# Allow the test to import database.py 
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "Python")

    )
)

import database 

class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.test_db = os.path.join(self.temp_dir.name, "test.db")

        patcher = patch.object(database, "DB_NAME", self.test_db)
        patcher.start()
        self.addCleanup(patcher.stop)

        database.initialize_database()



    def test_insert_application(self):
        # temporary database

        new_id = database.insert_application(
                "Ibotta",
                "Software Engineer Intern",
                "2026-09-13",
                "Interview"
        )

        # retrieve the saved application
        with closing(sqlite3.connect(self.test_db)) as conn:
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

    

    def test_initialize_database(self):

        # Verifys that the database file exists
        self.assertTrue(os.path.exists(self.test_db))

        # Verify that the applications table exists
        with closing(sqlite3.connect(self.test_db)) as conn:
            result = conn.execute("""
                SELECT name 
                FROM sqlite_master
                WHERE type = 'table'
                AND name = 'applications'
            """).fetchone()
        self.assertEqual(result, ("applications",))
        
    
    def test_initialize_database_twice(self):
        
        new_id = database.insert_application(
            "Google",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        # Step 2: Initialize database again and add more data
        database.initialize_database()

        newer_id = database.insert_application(
            "Netflix",
            "Software Engineer Intern",
            "2026-12-22",
            "Applied"
        )
    
        with closing(sqlite3.connect(self.test_db)) as conn:
                result1 = conn.execute(
                    """
                    SELECT company, position, date, status
                    FROM applications
                    WHERE id = ?
                    """,
                    (new_id,)
                ).fetchone()

                result2 = conn.execute(
                    """
                    SELECT company, position, date, status
                    FROM applications
                    WHERE id = ?
                    """,
                    (newer_id,)
            ).fetchone()

                self.assertIsNotNone(result1)
                self.assertEqual(
                    result1,
                    (
                    "Google",
                    "Software Engineer Intern",
                    "2026-12-22",
                    "Interview"

                    )
                

                )

                self.assertIsNotNone(result2)
                self.assertEqual(
                    result2,        
                    (
                    "Netflix",
                    "Software Engineer Intern",
                    "2026-12-22",
                    "Applied"
                    )
                

                )

    
    def test_remove_application_twice(self):
        # In SQLite, deleting rows by a non-unique column instead of the primary key
        # will remove all rows that match the condition

        new_id = database.insert_application(
            "Google",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        newer_id = database.insert_application(
            "Google",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        database.remove_application(new_id)
        
        with closing(sqlite3.connect(self.test_db)) as conn:

            result1 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (new_id,)
            ).fetchone()

            result2 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (newer_id,)
            ).fetchone()

            self.assertIsNone(result1)
            self.assertIsNotNone(result2)
        
    
    def test_get_companies(self):

        id1 = database.insert_application(
            "Google",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        # Only needs to return Google once
        id2 = database.insert_application(
            "Google",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        id3 = database.insert_application(
            "Meta",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        id4 = database.insert_application(
            "Ibotta",
            "Software Engineer Intern",
            "2026-12-22",
            "Interview"
        )

        result = database.get_companies()

        self.assertEqual(
            result,
            [
                "Google",
                "Ibotta",
                "Meta"

            ]
        )

    def test_search_for_applications(self):

        id1 = database.insert_application(
            "Google", "SWE Intern", "2026-12-30", "Applied"
        )

        id2 = database.insert_application(
            "Google", "SWE Intern", "2026-12-30", "Applied"
        )


        search = database.search_for_applications("Google")

        self.assertEqual(
            search,
            [
                (
                    id1,
                    "Google",
                    "SWE Intern",
                    "2026-12-30",
                    "Applied",
                )
                ,
                (
                    id2,
                    "Google",
                    "SWE Intern",
                    "2026-12-30",
                    "Applied"
                )
            ]

        )





    


            
# python3 -m unittest discover -s tests -v


if __name__ == "__main__":
   unittest.main()