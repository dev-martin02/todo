import sqlite3

con = sqlite3.connect("database.db")
cur = con.cursor()

cur.execute("CREATE TABLE goals(title TEXT, description TEXT, Deadline TEXT)")