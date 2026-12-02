import pandas as pd
import os

data = {
    'id': list(range(1, 5)),
    'name': ['Ivan Petrov', 'Anna Smirnova', 'Pavel Ivanov', 'Maria Sokolova'],
    'department': ['IT', 'Marketing', 'Sales', 'HR'],
    'skills': [
        ['Python', 'SQL', 'Pandas'],
        ['SEO', 'SMM', 'Analytics'],
        ['CRM', 'Negotiation'],
        ['Recruiting', 'Onboarding', 'Excel']
    ]
}

df = pd.DataFrame(data)
print(df)

variants = ['records', 'columns', 'index', 'split']

for v in variants:
    df.to_json(f'employees_{v}.json', orient=v, indent=2, force_ascii=False)

for v in variants:
    filename = f'employees_{v}.json'
    size = os.path.getsize(filename)
    print(f"{filename} pазмер: {size}")
    with open(filename, 'r', encoding='utf-8') as f:
        print(f.read())
    print()

df1 = pd.read_json('employees_records.json', orient='records')

df3 = pd.json_normalize(
    df1.to_dict(orient='records'),
    record_path=['skills'],
    meta=['id', 'name', 'department']
).rename(columns={0: 'skill'})

print(df3)