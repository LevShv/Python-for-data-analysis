import pandas as pd
import sqlite3
import random

def getRawData(table):
    cursor.execute(
        f'Select * From {table}'
    )
    return cursor.fetchall()

def getSchoolById(id):
    cursor.execute(
        'Select School_Name From School Where School_Id = ?',
        (id,) 
    )
    return cursor.fetchone()[0]

conn = sqlite3.connect('4/test.db')
cursor = conn.cursor()
schools = getRawData("School")
teachers = getRawData("Teacher")

print("Данные по школам:")
for row in schools:
    print("ID школы: ", row[0])
    print("Название школы: ", row[1])
    print("Количество мест: ", row[2])
    print()

print("(1.4A) Данные по учителям :")
for row in teachers:
    print("ID учителя: ", row[0])
    print("Имя учителя: ", row[1])
    print("ID школы: ", row[2])
    print("Дата начала работы:", row[3])
    print("Специализация:", row[4])
    print("Зарплата:", row[5])
    print("Опыт работы:", row[6])
    print()

print("(1.4Б) Данные по учителям :")
for row in teachers:
    print("ID учителя: ", row[0])
    print("Имя учителя: ", row[1])
    print("ID школы: ", row[2])
    print("Название школы: ", getSchoolById(row[2]))
    print("Дата начала работы:", row[3])
    print("Специализация:", row[4])
    print("Зарплата:", row[5])
    print("Опыт работы:", row[6])
    print()
    
conn.commit()
conn.close()
