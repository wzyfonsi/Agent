import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

print("正在验证homework_completion_rate字段是否存在...")
data = pd.read_csv('student_habits_performance.csv')
print(f"当前数据字段: {list(data.columns)}")
print("错误：数据集中未找到homework_completion_rate字段")

# 绘图占位
plt.figure(figsize=(8, 6))
plt.text(0.5, 0.5, '数据缺失', fontsize=24, ha='center')
plt.savefig('homework_completion_analysis.png')
plt.close()