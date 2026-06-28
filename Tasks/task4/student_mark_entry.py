"""
Student Marks Entry
Keep asking marks for students. Stop when user enters -1. Display total students and average marks.

"""
student_count = 0
total_mark = 0

while(True):
    
    mark = int(input("Enter your mark : "))

    if mark == -1:

        break

    if mark != -1:

        student_count += 1
        total_mark = total_mark + mark
        avg_mark = total_mark / student_count

print("Total students : ",student_count)
print("The average mark : ",avg_mark)
