student_name="sameer"
student_marks=[85,90,78,88,95]
print("student_name:",student_name)
print("student_marks:",student_marks)
print("first_subject_marks:",student_marks[0])
print("last_subject_marks:",student_marks[4])
total_marks=0
for marks in student_marks:
    total_marks=total_marks+marks
print("total_marks:",total_marks)
total_subjects=len(student_marks)
maximum_marks=total_subjects*100
percentage=(total_marks/maximum_marks)*100
print("percentage:",percentage)
if all(marks>=35 for marks in student_marks):
    result="pass"
else:
    result="fail"
print("student_result:",result)
if percentage >=90:
    grade="A+"
elif percentage>=85:
    grade="A"
elif percentage>=80:
    grade="B"
elif percentage>=75:
    grade="C"
else:
    grade="F"
print("student_grade:",grade)
print("student_name:",student_name)
print("total_marks:",total_marks)
print("maximum_marks:",maximum_marks)
print("percentage:",percentage,"%")
print("result:",result)
print("grade:",grade)
print('###############################################################################')