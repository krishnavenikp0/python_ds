"""
Classroom Attendance Percentage
A student attended 42 classes out of 50 total classes.

Task:

 Calculate attendance percentage
 Check if the student is eligible (minimum required = 75%)

"""

classes_attended = 42
total_classes = 50

attendance_per = (42 / 50) * 100
print("Students attendence percentage:", attendance_per)

if attendance_per >= 75:
    print("The student is eligible")
else:
    print("The student is not eligible")
