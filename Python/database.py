import sqlite3

conn = sqlite3.connect('application.db')

DB_NAME = "application.db"

c = conn.cursor()

# c.execute("""CREATE TABLE IF NOT EXISTS applications (

#.            id INTEGER KEY AUTOINCREMENT,
#             company TEXT NOT NULL,
#             position TEXT NOT NULL,
#             date TEXT NOT NULL,
#             status TEXT NOT NULL
              
#           )""")



def get_companies():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.excute("""
            SELECT DISTINCT company
            FROM applications
            ORDER BY company
        """)

        return [row[0] for row in cursor.fetchall()]




# ALLOWS USERS TO INSERT A APPLICATION INTO THE DATA BASE
def insert_application(com, pos, dat, sta):
    with conn:
        c.execute(
            """
            INSERT INTO applications (company, position, date, status)
            VALUES (:company, :position, :date, :status)
            
            """,
             {
                 'company': com,
                  'position': pos,
                  'date': dat, 
                  'status': sta
                  
              }
        )



def get_all_applications():
    c.execute("SELECT * FROM applications;")

    applications = c.fetchall()

    for app in applications:
        print(f"Company: {app[0]}\n"
              f"Position: {app[1]}\n"
              f"Date: {app[2]}\n"
              f"Status: {app[3]}\n")
        print("#############################")


def search_for_applications(company):
    c.execute(
        "SELECT * FROM applications WHERE company = ?",
        (company,)
    )

    return c.fetchall()


def remove_application(com, pos):
    with conn:
        c.execute(
            "DELETE from applications where company = :company AND position = :position",

            {
                'company': com,
                'position': pos
            }

        )




    


        

# c.execute("SELECT * FROM applications")

# print(c.fetchall())





