import pandas as pd

# 加载数据集
file_path = 'student_habits_performance.csv'
data = pd.read_csv(file_path)

# 输出数据维度
print(f'数据维度: {data.shape[0]}行{data.shape[1]}列')

# 输出列名及数据类型
column_info = '\n'.join([f'{col}: {dtype}' for col, dtype in data.dtypes.items()])
print(f'列名及数据类型:\n{column_info}')

# 检查缺失值
missing_values = data.isnull().sum()
missing_info = '\n'.join([f'{col}: {count}' for col, count in missing_values.items()])
print(f'缺失值统计:\n{missing_info}')

# 显示前5行数据示例
print('\n前5行数据示例:\n', data.head().to_string())