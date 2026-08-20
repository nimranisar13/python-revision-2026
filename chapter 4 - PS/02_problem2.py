#Write a program to accept marks :  of 6 students and display them in a sorted manner.


# first method when you provide the list
# student_marks = [20, 30, 65, 44, 22.3, 43, 433.1]
# student_marks.sort()
# print(student_marks)

#2nd method when user provide the numbers of student

student_marks =[]

student_mark_1 = int(input("enter your marks : "))
student_marks.append(student_mark_1) 

student_marks_2 = int(input("enter your marks : "))
student_marks.append(student_marks_2)

student_mark_3 = int(input("enter your marks : "))
student_marks.append(student_mark_3) 

student_marks_4 = int(input("enter your marks : "))
student_marks.append(student_marks_4)

student_mark_5 = int(input("enter your marks : "))
student_marks.append(student_mark_5) 

student_marks_6 = int(input("enter your marks : "))
student_marks.append(student_marks_6)

student_marks.sort()
print(student_marks)
