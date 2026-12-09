import sqlite3
import timeit
import numpy as np
import pandas as pd

N = 200_000
df = pd.DataFrame({
    'id': range(1, N + 1),
    'name': [f'Сотрудник_{i}' for i in range(1, N + 1)],
    'department': np.random.choice(['IT', 'HR', 'Маркетинг', 'Продажи', 'Финансы'], size=N),
    'salary': np.random.randint(40_000, 250_000, size=N),
})

db_path = '4/db_7task.db'

with sqlite3.connect(db_path) as conn:
    cursor = conn.cursor()
    cursor.execute('Drop Table If Exists employees')
    cursor.execute('''
        Create Table employees (
            id Integer Primary Key,
            name Text Not Null,
            department Text Not Null,
            salary Integer Not Null
        )
    ''')

    df.to_sql('employees', conn, if_exists='append', index=False)

    def run_select():
        cursor.execute("Select * From employees Where department = 'IT'")
        return cursor.fetchall()

    t_no_index = timeit.timeit(run_select, number=20) / 20

    cursor.execute('Create Index idx_department On employees (department)')
    conn.commit()

    t_with_index = timeit.timeit(run_select, number=20) / 20

print(f'Среднее время Select без индекса: {t_no_index}')
print(f'Среднее время Select с индексом: {t_with_index}')

