
course = [
    {'code': 'cos2015', 'title': 'programming', 'credit': 5, 'grade': 'A'},
    {'code': 'cos2016', 'title': 'database', 'credit': 5, 'grade': 'B'}
]
for c in course:
    print(f"Code: {c['code']}, Title: {c['title']}, Credit: {c['credit']}, Grade: {c['grade']}")
    print(f"First course code: {course[0]['code']}")


 
course = [
    {'code': 'cos2015', 'title': 'programming', 'credit': 5, 'grade': 'A'},
    {'code': 'cos2016', 'title': 'database', 'credit': 5, 'grade': 'B'}
]

total_points = 0
total_credits = 0

for c in course:
    print(f"Code: {c['code']}, Title: {c['title']}, Credit: {c['credit']}, Grade: {c['grade']}")
    
    grade = c['grade']
    credit = c['credit']
    
    if grade == 'A':
        point = 4
    elif grade == 'B':
        point = 3
    elif grade == 'C':
        point = 2
    elif grade == 'D':
        point = 1
    else:
        point = 0

    total_points += point * credit
    total_credits += credit


gpa = total_points / total_credits

print(f"\nTotal Grade Points: {total_points}")
print(f"Total Credits: {total_credits}")

