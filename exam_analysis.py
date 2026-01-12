import pandas as pd
import matplotlib.pyplot as plt

# 设置字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 加载原始数据
df = pd.read_csv('student_habits_performance.csv')
print('数据加载完成，共1000条记录')

# 计算基础统计量
avg_score = df['exam_score'].mean()
std_score = df['exam_score'].std()

# 生成描述性统计表格
score_stats = pd.DataFrame({
    '平均分': [avg_score],
    '标准差': [std_score],
    '极差': [df['exam_score'].max() - df['exam_score'].min()],
    '合格率(≥60)': [df[df['exam_score'] >= 60].shape[0]/df.shape[0]]
})
print(f"\n成绩统计指标：\n{score_stats.to_string(index=False)}")

# 绘制成绩分布直方图
plt.figure(figsize=(12, 6))
plt.hist(df['exam_score'], bins=20, color='skyblue', edgecolor='black')
plt.title('学生成绩分布直方图')
plt.xlabel('考试成绩')
plt.ylabel('人数')
plt.axvline(avg_score, color='r', linestyle='dashed', linewidth=1.5)
plt.tight_layout()
plt.savefig('exam_distribution_analysis.png')
plt.close()

# 获取极端成绩分布（各学科TOP10拼接展示）
top10 = df.nlargest(10, 'exam_score')[['student_id', 'exam_score']]
top10.to_csv('top10_students.csv', index=False)
print(f"\n前10名高分学生：\n{top10}")