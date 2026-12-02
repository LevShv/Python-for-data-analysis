import pandas as pd

data = {
    'id': list(range(0, 10)),
    'name': [
        'Ivan Petrov', 'Anna Smirnova', 'Pavel Ivanov', 'Maria Sokolova',
        'Sergey Volkov', 'Elena Petrova', 'Dmitry Smirnov', 'Olga Kuznetsova',
        'Igor Fedorov', 'Natalia Morozova'
    ],
    'age': [43, 54, 32, 65, 23, 26, 33, 50, 33, 18],
    'salary': [
        145000.0, 95000.0, 110000.0, 75000.0,
        180000.0, 88000.0, 125000.0, 102000.0,
        90000.0, 130000.0
    ],
    'department': [
        'IT', 'Marketing', 'Sales', 'HR',
        'IT', 'HR', 'Sales', 'Marketing',
        'Support', 'IT'
    ],
    'hiredate': pd.to_datetime([
        '2021-03-15', '2022-07-01', '2019-11-20', '2023-05-10',
        '2018-01-12', '2023-09-04', '2020-04-18', '2021-12-01',
        '2022-02-14', '2020-08-25'
    ]),
    'is_active': [
        True, True, False, True,
        True, True, False, True,
        True, False
    ]
}

df = pd.DataFrame(data)
print(df)
df.to_csv('employees_idx.csv')
df.to_csv('employees.csv', index=False)
