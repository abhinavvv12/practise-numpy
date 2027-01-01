import numpy as np

marks = np.array([90,87,34,78,65,56,43,21,93,80])

print("highest marks: ", np.max(marks))
print("lowest marks: ",np.min(marks))
above_75 = marks[marks>75]
print("students scoring above 75: ", above_75 )
count = np.count_nonzero(marks<35)
print("Number of students failed: ", count)
print("Marks in ascending order: ", np.sort(marks))

