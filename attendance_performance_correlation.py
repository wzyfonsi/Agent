import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties

# 加载清洗后的数据
file_path = 'cleaned_student_data.csv'
data = pd.read_csv(file_path)

# 提取相关字段
attendance = data['attendance_percentage']
scores = data['exam_score']

# 计算皮尔逊相关系数
correlation = np.corrcoef(attendance, scores)[0, 1]
print(f'出勤率与考试成绩相关系数: {correlation:.2f}')

# 设置中文字体
font_path = 'SimSun.ttf'
font = FontProperties(fname=font_path, size=12)

# 创建图表
plt.figure(figsize=(10, 6))
plt.scatter(attendance, scores, alpha=0.6, label='数据点')

# 添加最佳拟合线
m, b = np.polyfit(attendance, scores, 1)
plt.plot(np.sort(attendance), np.sort(attendance)*m + b, color='red', label='趋势线')

plt.xlabel('出勤率(%)', fontproperties=font)
plt.ylabel('考试成绩', fontproperties=font)
plt.title(f'学生出勤率与考试成绩关系分析 (r={correlation:.2f})', fontproperties=font)
plt.legend(prop=font)
plt.grid(True)

# 保存图表
plt.savefig('attendance_vs_exam_score.png')
plt.close()
print('图表已成功保存为attendance_vs_exam_score.png')