import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 设置字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 读取清理后的数据
df = pd.read_csv('/home/user/wyf/workspace/student_habits_performance.csv')

# 筛选数值型字段
numeric_cols = df.select_dtypes(include=[np.number]).columns
print('数值型字段清单：', list(numeric_cols))

# 生成统计信息
stats = df[numeric_cols].describe()
print('\n基础统计信息：')
print(stats)

# 保存统计结果
with open('statistics_report.txt', 'w') as f:
    f.write('数据统计分析报告\n')
    f.write('生成时间：' + pd.Timestamp.now().strftime('%Y-%m-%d %H:%M') + '\n\n')
    f.write('数值型字段统计：\n')
    f.write(stats.to_string())

# 绘制统计图表
fig, axes = plt.subplots(3, 3, figsize=(20, 15))
for i, col in enumerate(numeric_cols):
    row = i // 3
    col_idx = i % 3
    df[col].plot(kind='hist', ax=axes[row, col_idx], title=f'{col} 分布')
plt.tight_layout()
plt.savefig('numeric_distributions.png')
print('\n统计图表已生成：numeric_distributions.png')
for i, col in enumerate(numeric_cols):
    df[col].plot(kind='hist', ax=axes[i//4, i%4], title=f'{col} 分布')
plt.tight_layout()
plt.savefig('numeric_distributions.png')
print('\n统计图表已生成：numeric_distributions.png')