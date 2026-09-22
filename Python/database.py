import sqlite3

conn = sqlite3.connect('application.db')

c = conn.cursor()

# c.execute("""CREATE TABLE applications (
             
#             company text,
#             position text,
#             date text,
#             status text
              
#           )""")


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
        

c.execute("SELECT * FROM applications")

print(c.fetchall())





