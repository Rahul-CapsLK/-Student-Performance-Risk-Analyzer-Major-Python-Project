# ================================
# Student Performance & Risk Analyzer
# Major Python Project
# ================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 1. Sample Student Academic Data
# -------------------------------

data = {
    'Student_ID': ['S1', 'S1', 'S1', 'S2', 'S2', 'S2'],
    'Semester': [1, 2, 3, 1, 2, 3],
    'Maths': [65, 70, 75, 40, 42, 38],
    'Science': [60, 68, 72, 45, 43, 40],
    'English': [70, 74, 78, 55, 50, 48],
    'Attendance (%)': [85, 88, 90, 60, 58, 55]
}

df = pd.DataFrame(data)

# -------------------------------
# 2. Performance Trend Analysis
# -------------------------------

def plot_performance_trend(student_id):
    student = df[df['Student_ID'] == student_id]
    plt.plot(student['Semester'], student['Maths'], marker='o', label='Maths')
    plt.plot(student['Semester'], student['Science'], marker='o', label='Science')
    plt.plot(student['Semester'], student['English'], marker='o', label='English')
    
    plt.title(f'Performance Trend - {student_id}')
    plt.xlabel('Semester')
    plt.ylabel('Marks')
    plt.legend()
    plt.show()

# -------------------------------
# 3. Subject-wise Difficulty Index
# (Lower average = higher difficulty)
# -------------------------------

def subject_difficulty_index():
    subjects = ['Maths', 'Science', 'English']
    difficulty = df[subjects].mean()
    return difficulty.sort_values()

# -------------------------------
# 4. Consistency Score
# (Using Standard Deviation)
# -------------------------------

def consistency_score(student_id):
    student = df[df['Student_ID'] == student_id]
    std_dev = student[['Maths', 'Science', 'English']].std().mean()
    return round(std_dev, 2)

# -------------------------------
# 5. Dropout Risk Indicator
# -------------------------------

def dropout_risk(student_id):
    student = df[df['Student_ID'] == student_id]
    avg_marks = student[['Maths', 'Science', 'English']].mean().mean()
    avg_attendance = student['Attendance (%)'].mean()

    if avg_marks < 45 or avg_attendance < 60:
        return "HIGH RISK"
    elif avg_marks < 60:
        return "MODERATE RISK"
    else:
        return "LOW RISK"

# -------------------------------
# 6. Attendance vs Marks Correlation
# -------------------------------

def attendance_marks_correlation():
    marks_avg = df[['Maths', 'Science', 'English']].mean(axis=1)
    correlation = marks_avg.corr(df['Attendance (%)'])
    return round(correlation, 2)

# -------------------------------
# 7. Box Plot (Marks Distribution)
# -------------------------------

def marks_boxplot():
    df[['Maths', 'Science', 'English']].plot(kind='box')
    plt.title('Subject-wise Marks Distribution')
    plt.ylabel('Marks')
    plt.show()

# -------------------------------
# 8. Subject Heat Analysis
# -------------------------------

def subject_heatmap():
    subject_avg = df.groupby('Student_ID')[['Maths', 'Science', 'English']].mean()
    plt.imshow(subject_avg, aspect='auto')
    plt.colorbar(label='Average Marks')
    plt.xticks(range(3), subject_avg.columns)
    plt.yticks(range(len(subject_avg)), subject_avg.index)
    plt.title('Subject Performance Heat Analysis')
    plt.show()

# -------------------------------
# 9. Main Execution
# -------------------------------

print("Subject Difficulty Index:\n", subject_difficulty_index())
print("Consistency Score (S1):", consistency_score('S1'))
print("Dropout Risk (S2):", dropout_risk('S2'))
print("Attendance-Marks Correlation:", attendance_marks_correlation())

plot_performance_trend('S1')
marks_boxplot()
subject_heatmap()