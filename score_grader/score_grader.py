for student in range(4):
    print(f'Student {student+1}')
    score=int(input(f'Enter the score for student {student+1}: '))
    if score>100 or score<0:
        print(f'Enter a valid range of 100, try again')
        continue
    elif score>=90:
        grade="A"
    elif score>=80:
        grade="B"
    elif score>=70:
        grade="C"
    elif score>=50:
        grade="D"
    else:
        grade="F"
    if score>=50:
        print(f'Student {student+1} scored {score} and received a grade of {grade} (Passed)')
    else:
        print(f'Student {student+1} scored {score} and received a grade of {grade} (Failed)')