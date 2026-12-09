import pandas as pd
from sqlalchemy import create_engine, text
data = {
    'id':[1, 2, 3, 4],
    'name': ['Алексей', 'Мария', 'Иван', 'Елена'],
    'department': ['IT', 'HR', 'IT', 'Маркетинг'],
    'salary':[200000, 50000, 40000, 100000],
    'hire_date': ['2021-05-10', '2022-08-15', '2020-01-20', '2023-11-01'],
}
df_employees = pd.DataFrame(data)
engine = create_engine('sqlite:///lab.db')

with engine.connect() as conn:
    df_employees.to_sql('employees', conn, if_exists='replace', index=False)

    print(pd.read_sql_table('employees', conn), end='\n\n')
    print(pd.read_sql_query(text('SELECT * FROM employees'), conn))
