import sqlite3
import timeit
import numpy as np
import pandas as pd
from sqlalchemy import create_engine

N = 200_000
df = pd.DataFrame({
    'id': range(1, N + 1),
    'name': [f'Сотрудник_{i}' for i in range(1, N + 1)],
    'department': np.random.choice(
        ['IT', 'HR', 'Маркетинг', 'Продажи', 'Финансы'], size=N
    ),
    'salary': np.random.randint(40_000, 250_000, size=N),
})

engine = create_engine(f'sqlite:///4/db_6task')

def insert_default(mode='replace'):
    with engine.begin() as conn:
        df.to_sql('test_default', conn, if_exists=mode, index=False)

def insert_multi(mode='replace'):
    with engine.begin() as conn:
        df.to_sql(
            'test_multi',
            conn,
            if_exists=mode,
            index=False,
            method='multi',
            chunksize=5000,
        )

def insert_executemany(mode='replace'):
    with sqlite3.connect('4/db_6task') as conn:
        cursor = conn.cursor()
        if mode == 'replace':
            cursor.execute('Drop Table If Exists test_native')
            cursor.execute('''
                Create Table test_native (
                    id Integer,
                    name Text,
                    department Text,
                    salary Integer
                )
            ''')
        records = list(zip(*[df[col] for col in df.columns]))
        cursor.executemany(
            'Insert Into test_native (id, name, department, salary) VALUES (?, ?, ?, ?)',
            records,
        )
        conn.commit()

t_default = timeit.timeit(lambda: insert_default('replace'), number=1)
t_multi = timeit.timeit(lambda: insert_multi('replace'), number=1)
t_native = timeit.timeit(lambda: insert_executemany('replace'), number=1)

print(f'По умолчанию to_sql: {t_default:.4f}')
print(f"method='multi': {t_multi:.4f}")
print(f'Нативный executemany: {t_native:.4f}\n')


t_replace = timeit.timeit(lambda: insert_default('replace'), number=1)
t_append = timeit.timeit(lambda: insert_default('append'), number=1)

print(f"if_exists='replace': {t_replace:.4f}")
print(f"if_exists='append':  {t_append:.4f}")
