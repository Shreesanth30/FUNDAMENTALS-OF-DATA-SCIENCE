import numpy as np

# Marks of 4 students in 4 subjects
student_scores = np.array([
    [85, 90, 78, 88],
    [75, 80, 85, 70],
    [90, 95, 88, 92],
    [80, 85, 90, 82]
])

# Calculate average of each subject
avg = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

# Display averages
for i in range(4):
    print(subjects[i], "Average:", avg[i])

# Find highest average
highest = np.argmax(avg)

print("Highest Average Subject:", subjects[highest])
print("Highest Average:", avg[highest])
