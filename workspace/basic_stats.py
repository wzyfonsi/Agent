import pandas as pd

df = pd.read_csv('/home/user/wyf/workspace/cleaned_data.csv')

# 数值型字段统计
print('数值型字段统计:')
print(df.describe(include='number').to_string())

# 分类字段频数统计
print('\n分类字段频数统计:')
for col in df.select_dtypes(include='category').columns:
    print(f'\n{col} 频数:')
    print(df[col].value_counts())