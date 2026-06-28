"""
Exam Result Processing
A student scored marks:

 Math = 78
 Science = 82
 English = 69
 Computer = 90

Task:

 Calculate total marks
 Calculate average
 Calculate percentage

"""
math = 78
sci = 82
eng = 69
comp = 90

no_0f_subs = 4

total_marks = math + sci + eng + comp
avg = total_marks / no_0f_subs

#considering the each subs out 100
total_mark_outof = 400

per = (total_marks / total_mark_outof) * 100

print("Total marks: ",total_marks)
print("Average mark: ",avg)
print("Percentage: ",per)
