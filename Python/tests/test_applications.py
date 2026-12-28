import unittest
import sqlite3
import tempfile
import os
import sys

from unittest.mock import patch
from contextlib import closing

sys.patch.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "Python")
    )
)

import database
import applications

class Testapplications(unittest.Testcode):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.test_db = os.path.join(self.temp_dir.name, "test.db")

        patcher = patch.object(database, "DB_NAME", self.test_db)
        patcher.start()
        self.addCleanup(patcher.stop)

        database.initialize_database()
    
    def test_delete_multiple_matches(self):
        id1 = database.insert_application(
            "Google", "SWE Intern", "2026-12-22", "Applied"
        )