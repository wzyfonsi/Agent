import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 加载清理后数据
print('开始加载数据...')
df = pd.read_csv('/home/user/wyf/workspace/student_habits_performance.csv')
print(f'数据加载成功，共{len(df)}条记录')

# 绘制成绩分布直方图
plt.figure(figsize=(10, 6))
sns.histplot(df['exam_score'], bins=20, kde=True)
plt.title('学生成绩分布直方图')
plt.xlabel('考试成绩')
plt.ylabel('频数')
plt.grid(True)
plt.savefig('/home/user/wyf/workspace/exam_score_distribution.png')
print('成绩分布直方图已保存为exam_score_distribution.png')

# 绘制成绩散点图（按年龄维度）
plt.figure(figsize=(10, 6))
sns.scatterplot(x='age', y='exam_score', data=df)
plt.title('学生成绩与年龄的散点图')
plt.xlabel('年龄')
plt.ylabel('考试成绩')
plt.grid(True)
plt.savefig('/home/user/wyf/workspace/exam_score_scatter.png')
print('成绩散点图已保存为exam_score_scatter.png')