import os
import timeit
import pandas as pd

df = pd.read_csv('employees.csv')

w_csv = timeit.timeit(lambda: df.to_csv('test.csv', index=False), number=50)
r_csv = timeit.timeit(lambda: pd.read_csv('test.csv'), number=50)
s_csv = os.path.getsize('employees.csv')

w_json = timeit.timeit(lambda: df.to_json('test.json', orient='records'), number=50)
r_json = timeit.timeit(lambda: pd.read_json('test.json', orient='records'), number=50)
s_json = os.path.getsize('employees_records.json')

w_pq = timeit.timeit(lambda: df.to_parquet('test.parquet'), number=50)
r_pq = timeit.timeit(lambda: pd.read_parquet('test.parquet'), number=50)
s_pq = os.path.getsize('employees_snappy.parquet')

w_h5 = timeit.timeit(lambda: df.to_hdf('test.h5', key='data', mode='w'), number=50)
r_h5 = timeit.timeit(lambda: pd.read_hdf('test.h5', key='data'), number=50)
s_h5 = os.path.getsize('employees_table.h5')

results = pd.DataFrame({
    'format': ['CSV', 'JSON', 'Parquet', 'HDF5'],
    'size_bytes': [s_csv, s_json, s_pq, s_h5],
    'write_time': [round(w_csv, 4), round(w_json, 4), round(w_pq, 4), round(w_h5, 4)],
    'read_time': [round(r_csv, 4), round(r_json, 4), round(r_pq, 4), round(r_h5, 4)]
})

print(results)

print("Аналитика: Parquet (Бинраный формат, сжатые бинарные данные, чтение с диска только нужных столбцов)")
print("Обмен данными: JSON или CSV (Универсальность, совместимость, читаемость для человека, простотоа интеграции (api))")
print("Научные расчёты: HDF5 (Множество связанных таблиц под разными ключами, выборки по условию без загрузки всего файла)")