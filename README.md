# Student Marks Even and Odd Separator

## Description
This Python program separates student marks into **even** and **odd** numbers using a loop and conditional statements.

The program takes a list of student marks and checks each mark.  
If the mark is divisible by **2**, it is added to the **even marks list**; otherwise, it is added to the **odd marks list**.

## Program Logic (Algorithm)

1. Create a list of student marks.
2. Create two empty lists:
   - even_marks
   - odd_marks
3. Use a `for` loop to iterate through each mark.
4. Check if the mark is divisible by 2 using the modulus operator `%`.
5. If the mark is divisible by 2:
   - Add it to the `even_marks` list.
6. Otherwise:
   - Add it to the `odd_marks` list.
7. Print the original marks, even marks, and odd marks.

## Code

```python
student_marks = [50,80,94,75,36,89,58,65,85]
even_marks = []
odd_marks = []

for marks in student_marks:
    if marks % 2 == 0:
        even_marks.append(marks)
    else:
        odd_marks.append(marks)

print("student marks = ", student_marks)
print("even marks = ", even_marks)
print("odd marks = ", odd_marks)
```

## Output Example

```
student marks =  [50, 80, 94, 75, 36, 89, 58, 65, 85]
even marks =  [50, 80, 94, 36, 58]
odd marks =  [75, 89, 65, 85]
```

## Concepts Used
- Python Lists
- For Loop
- If-Else Condition
- Modulus Operator `%`
- List `append()` Method

## Author
Harshal Warke