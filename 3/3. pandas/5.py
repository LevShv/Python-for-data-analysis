import os
import pandas as pd

df = pd.read_csv('employees.csv')
df_agg = df.groupby('department', as_index=False).agg(
    avg_salary=('salary', 'mean'),
    emp_count=('id', 'count')
)

df.to_hdf('employees_data.h5', key='employees', mode='w')
df_agg.to_hdf('employees_data.h5', key='dept_stats', mode='a')

df_stats_read = pd.read_hdf('employees_data.h5', key='dept_stats')
print(df_stats_read)

df.to_hdf('employees_fixed.h5', key='data', mode='w', format='fixed')
df.to_hdf('employees_table.h5', key='data', mode='w', format='table', data_columns=True)

size_fixed = os.path.getsize('employees_fixed.h5')
size_table = os.path.getsize('employees_table.h5')
print("Размер fixed:", size_fixed, "Размер table:", size_table)

df_filtered = pd.read_hdf(
    'employees_table.h5',
    key='data',
    where='salary > 100000'
)
print(df_filtered)

csv_size = os.path.getsize('employees.csv')
h5_size = os.path.getsize('employees_fixed.h5')
print("Размер CSV:", csv_size, " Размер HDF5:", h5_size)
