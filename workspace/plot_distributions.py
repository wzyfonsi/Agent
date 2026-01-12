import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 创建图表目录
os.makedirs('plots', exist_ok=True)

df = pd.read_csv('cleaned_data.csv')

# 获取分类变量列表
categorical_cols = df.select_dtypes(include=['category']).columns.tolist()
print(f'分类变量列表: {categorical_cols}')

for col in categorical_cols:
    # 计算TOP10分类（按频数降序）
    top10 = df[col].value_counts().nlargest(10)
    print(f'\n{col} 分布统计:')
    print(top10)
    
    # 绘制柱状图
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top10.values, y=top10.index, palette='viridis')
    plt.title(f'{col} 分布')
    plt.xlabel('人数')
    plt.ylabel(col)
    plt.tight_layout()
    plt.savefig(f'plots/{col}_distribution.png')
    plt.close()
    
    # 绘制饼图
    plt.figure(figsize=(8, 8))
    plt.pie(top10.values, labels=top10.index, autopct='%1.1f%%', startangle=90)
    plt.title(f'{col} 比例分布')
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig(f'plots/{col}_pie.png')
    plt.close()

print('\n所有图表已生成，保存在plots目录下')