
# if student_scores['Harry'] >= 91 and student_scores['Harry'] <= 100:
#     print(f"Harry's scores is {student_scores['Harry']}")
# elif student_scores['Ron'] >= 91 and student_scores['Ron'] <= 
# This is the scoring criteria: 

# - Scores 91 - 100: Grade = "Outstanding" 

# - Scores 81 - 90: Grade = "Exceeds Expectations" 

# - Scores 71 - 80: Grade = "Acceptable" 

# - Scores 70 or lower: Grade = "Fail" 
'''Grading Program
You have access to a database of student_scores in the format of a dictionary. The keys in student_scores are the names of the students and the values are their exam scores. 



Write a program that converts their scores to grades.



By the end of your program, you should have a new dictionary called student_grades that should contain student names as keys and their assessed grades for values. 

'''
student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
student_grades = {
    'Harry' : "Exceeds Expectations",
    'Ron' : "Accepatable",
    'Hermione' : "Outstanding",
    'Draco' : "Acceptable",
    'Neville' : "Fail"
}
print(student_grades)
for student in student_grades:
    print(f"{student} : {student_grades[student]}")
    
    
