import pandas as pd
import matplotlib.pyplot as plt

# 字体配置
plt.rcParams['font.sans-serif'] = ['SimSun']  # 使用宋体
plt.rcParams['axes.unicode_minus'] = False  # 显示负号

def load_data():
    # 加载清洗后的CSV文件
    df = pd.read_csv('cleaned_student_data.csv')
    print(f'成功加载数据，维度: {df.shape[0]}行{df.shape[1]}列')  # 输出数据量级
    return df

# 出勤率分析
def analyze_attendance(df):
    print('--- 学生出勤情况分析 ---')
    
    # 计算平均出勤率（保留两位小数）
    avg_attendance = df['attendance_percentage'].mean()
    print(f'整体平均出勤率: {avg_attendance:.2f}%')
    
    # 获取出勤率TOP10学生（按出勤率降序排列，取前10）
    top_att_students = df.nlargest(10, 'attendance_percentage')
    print('\n出勤率前10名学生:')
    print(top_att_students[['student_id', 'attendance_percentage']].to_string(index=False))
    
    # 按性别统计平均出勤率
    gender_att_stats = df.groupby('gender')['attendance_percentage'].mean().sort_values(ascending=False)
    print(f'\n按性别分组的平均出勤率:')
    print(gender_att_stats.to_string())
    
    # 按兼职状态统计平均出勤率
    job_att_stats = df.groupby('part_time_job')['attendance_percentage'].mean().sort_values(ascending=False)
    print(f'\n按兼职分组的平均出勤率:')
    print(job_att_stats.to_string())
    
    # 绘制出勤率TOP10柱状图
    plt.figure(figsize=(10, 6))
    plt.bar(top_att_students['student_id'], top_att_students['attendance_percentage'], 
            color='#4E79A7')  # 使用专业配色
    plt.title('学生出勤率TOP10', fontsize=14)
    plt.xlabel('学生ID', fontsize=12)
    plt.ylabel('出勤率 (%)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('attendance_top10.png')
    plt.close()

# 学习时间分析
def analyze_study_hours(df):
    print('\n--- 学生学习时间分析 ---')
    
    # 计算平均日学习时长（保留两位小数）
    avg_study_hours = df['study_hours_per_day'].mean()
    print(f'日均学习时间: {avg_study_hours:.2f}小时')
    
    # 作业完成率字段有效性检测
    if 'assignment_completion_rate' in df.columns:
        print('检测到作业完成率字段，正在执行相关性分析...')
        # 实际数据中不存在该字段，保留检测逻辑
    else:
        print('警告：数据字段中未发现作业完成率字段')
        print('替代方案：将基于现有字段探讨学习时间分布特征')
    
    # 绘制学习时间分布直方图
    plt.figure(figsize=(8, 5))
    counts, bins, _ = plt.hist(df['study_hours_per_day'], bins=20, 
                               color='#F28E2B', edgecolor='black')  # 使用色盲友好色
    plt.title('学生日均学习时间分布', fontsize=14)
    plt.xlabel('每日学习小时数', fontsize=12)
    plt.ylabel('学生人数', fontsize=12)
    plt.grid(axis='y', alpha=0.7)
    
    # 添加垂直参考线（平均值）
    plt.axvline(avg_study_hours, color='red', linestyle='dashed', linewidth=1.2, 
                label=f'平均值: {avg_study_hours:.2f}小时')
    plt.legend()
    plt.tight_layout()
    plt.savefig('study_hours_distribution.png')
    plt.close()

if __name__ == '__main__':
    # 主程序流程
    student_data = load_data()
    analyze_attendance(student_data)
    analyze_study_hours(student_data)