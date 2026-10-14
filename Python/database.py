
import sqlite3
from contextlib import closing

DB_NAME = "application.db"


# CREATE DATABASE TABLE
def initialize_database():
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS applications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company TEXT NOT NULL,
                    position TEXT NOT NULL,
                    date TEXT NOT NULL,
                    status TEXT NOT NULL
                )
            """)


# SHOW ALL DISTINCT COMPANIES
def get_companies():
    with closing(sqlite3.connect(DB_NAME)) as conn:
        cursor = conn.execute("""
            SELECT DISTINCT company
            FROM applications
            ORDER BY company
        """)

        return [row[0] for row in cursor.fetchall()]


# GET APPLICATIONS FOR A SPECIFIC COMPANY
def get_applications_by_company(company):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        cursor = conn.execute("""
            SELECT id, company, position, date, status
            FROM applications
            WHERE company = ?
            ORDER BY position
        """, (company,))

        return cursor.fetchall()


# UPDATE AN APPLICATION USING ITS UNIQUE ID
def update_application_db(application_id, field, new_value):
    allowed_fields = {"company", "position", "date", "status"}

    if field not in allowed_fields:
        raise ValueError("Invalid field")

    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            cursor = conn.execute(
                f"UPDATE applications SET {field} = ? WHERE id = ?",
                (new_value, application_id)
            )

            return cursor.rowcount > 0


# INSERT A NEW APPLICATION
def insert_application(com, pos, dat, sta):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            cursor = conn.execute("""
                INSERT INTO applications (company, position, date, status)
                VALUES (?, ?, ?, ?)
            """, (com, pos, dat, sta))

            return cursor.lastrowid


# GET ALL APPLICATIONS
def get_all_applications():
    with closing(sqlite3.connect(DB_NAME)) as conn:
        cursor = conn.execute("""
            SELECT id, company, position, date, status
            FROM applications
            ORDER BY company, position
        """)

        applications = cursor.fetchall()

    for app in applications:
        print(f"Company: {app[1]}\n"
              f"Position: {app[2]}\n"
              f"Date: {app[3]}\n"
              f"Status: {app[4]}\n")
        print("#############################")

    return applications


# SEARCH APPLICATIONS BY COMPANY
def search_for_applications(company):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        cursor = conn.execute("""
            SELECT id, company, position, date, status
            FROM applications
            WHERE company = ?
        """, (company,))

        return cursor.fetchall()


# REMOVE APPLICATION BY COMPANY AND POSITION
def remove_application(com, pos):
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            cursor = conn.execute("""
                DELETE FROM applications
                WHERE company = ? AND position = ?
            """, (com, pos))

            return cursor.rowcount
        


def statistics():
    with closing(sqlite3.connect(DB_NAME)) as conn:
        with conn:
            cursor = conn.execute("""
               SELECT status
               FROM applications
        """)
        
        statistics = cursor.fetchall()
    
    return statistics






# INITIALIZE DATABASE WHEN THIS MODULE IS RUN DIRECTLY
if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")

    


        

# c.execute("SELECT * FROM applications")

# print(c.fetchall())





