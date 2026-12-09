import pandas as pd
import sqlite3

conn = sqlite3.connect('4/Students.db')
df_students= pd.read_sql_query('Select * From Students', conn)

newStudents = {
    'Student_Id': [205, 206, 207],
    'Student_Name': ['Мария', 'Дмитрий', 'Елена'],
    'School_Id': [1, 2, 3]
}

df_new = pd.DataFrame(newStudents)
df_new.to_sql('Students', conn, if_exists='append', index=False)

cursor = conn.cursor()
cursor.execute(''' 
    Create Table If Not Exists Cars (
        Car Text Not Null,
        Student_Id Integer,
        Foreign Key (Student_Id) References Students (Student_Id)
    )
''')

cars_data = [
    ('Mitsubishi Outlander', 205),
    ('BMW X5', 206),
    ('Lada Vesta', 202)
]

cursor.executemany(
    'Insert Into Cars (Car, Student_Id) Values (?, ?)',
    cars_data
)
conn.commit()

df_studCars = pd.read_sql_query('''
    Select s.Student_name, c.Car 
    From Students s
    Inner join Cars c
    On s.Student_Id = c.Student_Id
    ''', conn)

print(df_studCars)
df_studCars.to_excel('students_cars.xlsx', index=False)

conn.close()
