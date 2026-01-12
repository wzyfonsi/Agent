import pandas as pd
import numpy as np

# 读取原始数据
df = pd.read_csv('/home/user/wyf/workspace/student_habits_performance.csv')

# 检查缺失值
missing_values = df.isnull().sum()
print('缺失值统计：\n', missing_values[missing_values > 0])

# 填充缺失值
for col in df.columns:
    if df[col].isnull().sum() > 0:
        if df[col].dtype == 'object':
            df[col].fillna('Unknown', inplace=True)
        else:
            df[col].fillna(df[col].median(), inplace=True)

# 检查异常值（数值型字段超出合理范围）
numeric_cols = df.select_dtypes(include=[np.number]).columns
outliers = {}
for col in numeric_cols:
    z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
    outliers[col] = z_scores[z_scores > 3].shape[0]
print('\n异常值统计：', outliers)

# 删除严重异常数据（3倍标准差以外）
df_clean = df.copy()
for col in numeric_cols:
    z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
    df_clean = df_clean[z_scores <= 3]

# 转换分类变量为category类型
category_cols = ['gender', 'part_time_job', 'diet_quality', 'internet_quality', 'extracurricular_participation']
for col in category_cols:
    df_clean[col] = df_clean[col].astype('category')

# 保存清洗后数据
df_clean.to_csv('cleaned_data.csv', index=False)
print('\n数据处理完成，已保存为cleaned_data.csv')