import pandas as pd
import os

df1 = pd.read_csv('employees_idx.csv')
df2 = pd.read_csv('employees.csv')

print("Типы данных файла с индексами:")
print(df1.dtypes)
print("Типы данных файла без индексов:")
print(df2.dtypes)

print("Размер с индексами", os.path.getsize('employees_idx.csv'))
print("Размер без индексов", os.path.getsize('employees.csv'))

types = {
    'id': 'int32',
    'name': 'string',
    'age': 'int8',
    'salary': 'float32',
    'department': 'category',
    'is_active': 'bool'
}

df3 = pd.read_csv(
    'employees.csv',
    usecols=['id', 'name', 'age', 'salary', 'department', 'hiredate', 'is_active'],
    dtype=types,
    parse_dates=['hiredate']
)

print(df1)
print(df2)
print(df3)