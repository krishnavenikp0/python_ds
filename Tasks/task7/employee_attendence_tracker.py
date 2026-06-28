
"""
Employee Attendance Tracker
   - Enter attendance status for 30 days.
   - Count total present and absent days.

"""
present = 0
absent = 0

for i in range(1,31):

    attendance = input("Mark your attendance: ")

    if attendance == "p":
        present += 1

    elif attendance == "a":
        absent += 1

print("Total present = ",present)
print("Total absent = ",absent)
