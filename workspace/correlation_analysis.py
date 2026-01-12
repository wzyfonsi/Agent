import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 读取清理后的数据
df = pd.read_csv('cleaned_data.csv')

# 计算相关性矩阵
corr_matrix = df.corr(numeric_only=True)
print('数值型字段相关性矩阵：')
print(corr_matrix['exam_score'].sort_values(ascending=False))

# 可视化相关性热力图
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', annot_kws={'size': 8})
plt.title('学生特征与考试成绩相关性热力图')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')

# 学习时长与成绩散点图
plt.figure(figsize=(8, 6))
plt.scatter(df['study_hours_per_day'], df['exam_score'], alpha=0.6)
plt.title('每日学习时长与考试成绩关系')
plt.xlabel('学习时长（小时/天）')
plt.ylabel('考试成绩')
plt.grid(True)
plt.tight_layout()
plt.savefig('study_hours_vs_exam_score.png')

# 保存相关性分析结果
corr_matrix.to_csv('correlation_matrix.csv')
print('\n相关性分析已完成，图表已保存为correlation_heatmap.png和study_hours_vs_exam_score.png')