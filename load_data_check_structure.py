#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pandas as pd
# 设置中文字体路径
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 读取CSV文件
def load_data():
    try:
        df = pd.read_csv('student_habits_performance.csv', encoding='utf-8')
        print('INFO: 数据加载成功！')
        # 输出数据维度与字段信息
        print(f'\n数据维度：{df.shape[0]}行{df.shape[1]}列')
        print('\n字段列表：')
        print(df.columns)
        
        # 检查数据类型
        print('\n数据类型统计：')
        print(df.dtypes)
        
        # 检查缺失值
        print('\n缺失值统计：')
        print(df.isnull().sum())
        
        # 检查数值型字段范围
        print('\n数值字段统计信息：')
        print(df.describe())
        
        # 检查分类变量唯一值
        categorical_vars = ['gender', 'part_time_job', 'diet_quality', 'parental_education_level']
        for col in categorical_vars:
            print(f'\n{col} 唯一值统计：')
            print(df[col].value_counts())
            
    except Exception as e:
        print(f'ERROR: 数据加载失败: {str(e)}')

# 执行加载函数
if __name__ == '__main__':
    load_data()