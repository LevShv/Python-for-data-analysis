import sqlite3
import numpy as np
import pandas as pd

db_path = '4/lab.db'

with sqlite3.connect(db_path) as conn:
    query = '''
        Select id, name, department, salary, hire_date
        From employees_big
        Where salary >= 50000
    '''
    df = pd.read_sql_query(query, conn)

    conditions = [
        df['salary'] < 90_000,
        df['salary'].between(90_000, 160_000),
        df['salary'] > 160_000,
    ]
    choices = ['Junior', 'Middle', 'Senior']
    
    df['salary_category'] = np.select(
        conditions, choices, default='Не указана'
    )

    hire_dt = pd.to_datetime(df['hire_date'])
    df['work_years'] = ((pd.Timestamp.now() - hire_dt).dt.days // 365)

    print('\nПример обогащённых данных:')
    print(df.head())

    df.to_sql('employees_enriched', conn, if_exists='replace', index=False)

    agg_query = '''
        Select 
            department,
            salary_category,
            Count(*) as emp_count,
            Round(Avg(salary), 2) as avg_salary,
            Round(Avg(work_years), 1) as avg_experience
        From employees_enriched
        Group By department, salary_category
        Order By department, avg_salary
    '''
    df_summ = pd.read_sql_query(agg_query, conn)
    print('\nИтоговая агрегация из новой таблицы:')
    print(df_summ)
