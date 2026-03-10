student_marks = [50,80,94,75,36,89,58,65,85]
even_marks = []
odd_marks = []

for marks in student_marks:
    if marks%2 == 0:
        even_marks.append(marks)
    else:
        odd_marks.append(marks)

print("student marks = ",student_marks)
print("even marks = ",even_marks)
print("odd marks = ",odd_marks)