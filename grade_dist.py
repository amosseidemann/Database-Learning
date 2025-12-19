import sqlite3
import sys
print(f'\nthe python version being used is {sys.executable}\n')

def write_to_database():
    pass 
def read_from_database():
    # this function reads from the course distribution db
    with sqlite3.connect("grade_distributions.db") as conn:
        cur = conn.cursor()
        code = cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
        columns = cur.execute("PRAGMA table_info(grade_distributions);")
        print(cur.fetchall())
read_from_database()

