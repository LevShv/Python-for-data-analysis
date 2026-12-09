from datetime import datetime
import sqlite3
import random

conn = sqlite3.connect('4/test.db')
cursor = conn.cursor()

cursor.execute(
    'Select Teacher_Id, Joining_Date From Teacher', 
)
rows = cursor.fetchall()

for row in rows:
    joinTime = datetime.strptime(row[1], '%Y-%m-%d')
    now = datetime.now()
    exp = now.year - joinTime.year - ((now.month, now.day) < (joinTime.month, joinTime.day))
    id = row[0]
    cursor.execute(
        'Update Teacher set experience = ? where Teacher_Id = ?',
        (exp, id) 
    )

conn.commit()
conn.close()
