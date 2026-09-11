student_scores = [123,45,67,56,78,145,89,34,56,90,100]
# total_exam_score = sum(student_scores)
# sum = 0
# for score in student_scores:
#     sum += score
#     print(sum)
# Find the highest score in the list
highest_score = 0
for score in student_scores:
    if score > highest_score:
        highest_score = score
        print(f"the highest score is {highest_score}")