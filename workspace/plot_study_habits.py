import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 设置字体路径
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 读取清理后的数据
df = pd.read_csv('cleaned_data.csv')

# 学习时长分布直方图
plt.figure(figsize=(12, 6))
sns.histplot(df['study_hours_per_day'], bins=20, kde=True)
plt.title('学生每日学习时长分布直方图')
plt.xlabel('学习时长（小时）')
plt.ylabel('人数')
plt.savefig('study_hours_distribution.png')
print('学习时长直方图已生成：study_hours_distribution.png')

# 学习时长箱线图
plt.figure(figsize=(8, 6))
sns.boxplot(y=df['study_hours_per_day'])
plt.title('学生每日学习时长箱线图')
plt.ylabel('学习时长（小时）')
plt.savefig('study_hours_boxplot.png')
print('学习时长箱线图已生成：study_hours_boxplot.png')

# 生成TOP10学习时长数据（按考试成绩排序）
top10_study = df.sort_values('exam_score', ascending=False).head(10)
print('TOP10学习时长数据已生成，按考试成绩排序')

# 保存TOP10数据
top10_study.to_csv('top10_study.csv', index=False)
print('TOP10数据已保存至top10_study.csv')