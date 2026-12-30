import unittest
import sqlite3
import tempfile
import os
import sys

from unittest.mock import patch
from contextlib import closing

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "Python")
    )
)

import database
import applications

class Testapplications(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.test_db = os.path.join(self.temp_dir.name, "test.db")

        patcher = patch.object(database, "DB_NAME", self.test_db)
        patcher.start()
        self.addCleanup(patcher.stop)

        database.initialize_database()
    
    def test_delete_multiple_matches(self):

        # Test data
        id1 = database.insert_application(
            "Google", "SWE Intern", "2026-12-22", "Applied"
        )
        
        # Test data // id2 retrives the unique ID 
        id2 = database.insert_application(
            "Google", "SWE Intern", "2026-12-23", "Applied"
        )

        # Simulate user interaction "" = Enter
        with patch("builtins.input", side_effect=[
            "Google",
            "SWE Intern",
            str(id1),
            "yes",
            ""
        ]):
            applications.delete_application()

        
        # Verify database records
        with closing(sqlite3.connect(self.test_db)) as conn:
            result1 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id1,)
            ).fetchone()

            result2 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id2,)
            ).fetchone()

        
        self.assertIsNone(result1)
        self.assertIsNotNone(result2)
    
    def test_delete_single_match(self):

        # Test Data
        id = database.insert_application(
            "Google", "SWE Intern", "2026-12-28", "Applied"
        )

        # Simulate user interaction
        with patch("builtins.input", side_effect=[
            "Google",
            "SWE Intern",
            "yes",
            ""
        ]):
            applications.delete_application()
        

        with closing(sqlite3.connect(self.test_db)) as conn:
            result = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id,)
            ).fetchone()
        
        self.assertIsNone(result)
    
    def test_non_existing_application(self):

        # test data
        id = database.insert_application(
            "Ibotta", "SWE Intern", "2026-12-28", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "Google",
            "SWE Intern",
            ""
        ]):
            # records every call to print
            with patch("builtins.print") as mock_print:
                applications.delete_application()
        
        with closing(sqlite3.connect(self.test_db)) as conn:
            result = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id,)
            ).fetchone()

        self.assertIsNotNone(result)

        mock_print.assert_any_call("No company found")
    
    def test_invalid_id(self):

        id1 = database.insert_application(
            "Ibotta", "SWE Intern", "2026-12-28", "Applied"
        )

        id2 = database.insert_application(
            "Ibotta", "SWE Intern", "2026-12-28", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "Ibotta",
            "SWE Intern",
            "one",
            ""
        ]):
            with patch("builtins.print") as mock_print:
                applications.delete_application()
        

        with closing(sqlite3.connect(self.test_db)) as conn:
            result1 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id1,)
            ).fetchone()

            result2 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id2,)
            ).fetchone()

        self.assertIsNotNone(result1)
        self.assertIsNotNone(result2)
        mock_print.assert_any_call("Wrong ID")

    
    def test_id_belonging_to_unrelated_application(self):

        id1 = database.insert_application(
            "Google", "SWE Intern", "2026-12-28", "Applied"
        )

        id2 = database.insert_application(
            "Google", "SWE Intern", "2026-12-29", "Applied"
        )

        falseid = database.insert_application(
            "Youtube", "SWE", "2026-12-29", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "Google",
            "SWE Intern",
            str(falseid),
            ""
        ]):
            with patch("builtins.print") as mock_print:
                applications.delete_application()

        
        with closing(sqlite3.connect(self.test_db)) as conn:
            result1 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id1,)
            ).fetchone()

            result2 = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id2,)
            ).fetchone()

            falseresult = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (falseid,)
            ).fetchone()
        

        self.assertIsNotNone(result1)
        self.assertIsNotNone(result2)
        self.assertIsNotNone(falseresult)

        mock_print.assert_any_call("Wrong ID")

    
    def test_cancelling_deletion(self):

        id = database.insert_application(
            "Google", "SWE Intern", "2026-12-29", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "Google",
            "SWE Intern",
            "no",
            ""
        ]):
            with patch("builtins.print") as mock_print:
                applications.delete_application()

        with closing(sqlite3.connect(self.test_db)) as conn:
            result = conn.execute(
                "SELECT * FROM applications WHERE id = ?",
                (id,)
            ).fetchone()
        
        self.assertIsNotNone(result)
        mock_print.assert_any_call("Deletion cancelled")
    
    def test_upadte_application_two_app(self):

        id1 = database.insert_application(
            "Google", "SWE Intern", "2026-12-29", "Applied"
        )

        id2 = database.insert_application(
            "Google", "SWE Intern", "2026-12-29", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "1",
            "1",
            "4",
            "rejected",
            ""
        ]):
            with patch("builtins.print") as mock_print:
                applications.update_application()
        
        with closing(sqlite3.connect(self.test_db)) as conn:
            result1 = conn.execute(
                """
                SELECT company, position, date, status
                FROM applications
                WHERE id = ?
                """,
                (id1,)
            ).fetchone()

            result2 = conn.execute(
                """
                SELECT company, position, date, status
                FROM applications
                WHERE id = ?
                """,
                (id2,)
            ).fetchone()

            self.assertEqual(
                result1,
                (
                    "Google",
                    "SWE Intern",
                    "2026-12-29",
                    "rejected"
                )
            )

            self.assertIsNotNone(result2)
            mock_print("Application updated successfully!")

    def test_update_applications_one_app(self):

        id = database.insert_application(
            "Meta", "SWE Intern", "2026-12-29", "Applied"
        )

        with patch("builtins.input", side_effect=[
            "1",
            "4",
            "offer",
            ""
            
        ]):
            with patch("builtins.print") as mock_print:
                applications.update_application()

        with closing(sqlite3.connect(self.test_db)) as conn:
            result = conn.execute(
                """
                SELECT company, position, date, status
                FROM applications
                WHERE id = ?
                """,
                (id,)
            ).fetchone()

        self.assertEqual(
            result,
            (
                "Meta",
                "SWE Intern",
                "2026-12-29",
                "offer"
            )
        )
        mock_print("Application updated successfully!")

    
    

         



        







        
