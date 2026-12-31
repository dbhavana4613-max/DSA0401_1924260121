import numpy as np
student_score=np.array([[80,85,90,75],
                       [70,80,85,80],
                       [90,95,88,85],
                       [85,90,92,80]])
subjects=["Math","Science","English","Histroy"]
average=np.mean(student_score,axis=0)
highest=np.max(average)
index=np.argmax(average)
print("Average Marks:",average)
print("Highest Average:",highest)
print("Highest Scoring subject:",subjects[index])
