import pandas as pd

# 读取CSV文件
csv_path = '/home/user/wyf/workspace/student_habits_performance.csv'
df = pd.read_csv(csv_path)

# 检查数据加载状态
print('数据加载成功！')
print(f'数据维度：{df.shape[0]}行{df.shape[1]}列')
print('\n前5行数据预览：')
print(df.head())
print('\n数据字段信息：')
print(df.info())