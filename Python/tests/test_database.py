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
            with closing(sqlite3.connect(test_db)) as conn:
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

        with tempfile.TemporaryDirectory() as temp_dir:
            test_db = os.path.join(temp_dir, "test.db")

            # Run the function we are testing 
            with patch.object(database, "DB_NAME", test_db):
                database.initialize_database()
      
            # Verifys that the database file exists
            self.assertTrue(os.path.exists(test_db))

            # Verify that the applications table exists
            with closing(sqlite3.connect(test_db)) as conn:
                result = conn.execute("""
                    SELECT name 
                    FROM sqlite_master
                    WHERE type = 'table'
                    AND name = 'applications'
                """).fetchone()
            self.assertEqual(result, ("applications",))
        
    
    def test_initialize_database_twice(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            test_db = os.path.join(temp_dir, "test.db")

            # Run the function we are testing
            with patch.object(database, "DB_NAME", test_db):

                # Step 1: Initialize database and add data
                database.initialize_database()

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
            
            with closing(sqlite3.connect(test_db)) as conn:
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

    
    def test_remove_application(self):
        # In SQLite, deleting rows by a non-unique column instead of the primary key
        # will remove all rows that match the condition

        with tempfile.TemporaryDirectory() as temp_dir:
            test_db = os.path.join(temp_dir, "test.db")

            # Insert test data
            with patch.object(database, "DB_NAME", test_db):
                database.initialize_database()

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

                database.remove_application("Google", "Software Engineer Intern")
            
            with closing(sqlite3.connect(test_db)) as conn:
                result1 = conn.execute(
                    """
                    SELECT company, position
                    FROM applications
                    WHERE
                    """
                )

            

            

















#         # REMOVE APPLICATION BY COMPANY AND POSITION
# def remove_application(com, pos):
#     with closing(sqlite3.connect(DB_NAME)) as conn:
#         with conn:
#             cursor = conn.execute("""
#                 DELETE FROM applications
#                 WHERE company = ? AND position = ?
#             """, (com, pos))

#             return cursor.rowcount
        

                    









                 

            


            



if __name__ == "__main__":
   unittest.main()