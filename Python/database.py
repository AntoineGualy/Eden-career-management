import sqlite3

conn = sqlite3.connect(':memory:')

c = conn.cursor()

c.execute("""CREATE TABLE applications (
             
            company text,
            position text,
            date text,
            status text
              
          )""")


def insert_application(app):
    with conn:
        c.execute("INSERT INTO application VALUES (:company," \
                                                 " :position," \
                                                 " :date," \
                                                 " :status)", {'company': app.company,
                                                                'position': app.position,
                                                                'date': app.date, 
                                                                'status': app.status})