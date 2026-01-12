import pandas as pd
import os
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import seaborn as sns  # 添加缺失的seaborn导入

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 加载数据
file_path = 'student_habits_performance.csv'
df = pd.read_csv(file_path)

# 处理缺失值
print('原始缺失值统计:')
print(df.isnull().sum())

# 填充parental_education_level缺失值（出现次数最多的值）
df['parental_education_level'] = df['parental_education_level'].fillna(df['parental_education_level'].mode()[0])
print('\n填补后的缺失值统计:')
print(df.isnull().sum())

# 检查重复值
print('\n原始重复记录数:', df.shape[0] - df.drop_duplicates().shape[0])

# 数据类型校验
print('\n数据类型统计:')
print(df.dtypes.value_counts())

# 异常值处理
# 处理极端值 - 学习时长（0-8.3已合理）
df['study_hours_per_day'] = df['study_hours_per_day'].clip(upper=8.3)

# 保存清洗后的数据
df.to_csv('cleaned_student_data.csv', index=False)

# 可视化验证清洗效果
plt.figure(figsize=(8,5))
sns.histplot(df['exam_score'], kde=True)
plt.title('学生成绩分布直方图')
plt.tight_layout()
plt.savefig('exam_score_distribution.png')
plt.close()