class Student:
    #class-att
    amount_of_student = 0

    # Object-attribute
    def __init__(self, height=160):
        self.height = height
        Student.amount_of_student += 1

    def __str__(self):
        return f'Student height is: {self.height}'

eyluel = Student(height=175)
print(eyluel.amount_of_student)

rafael = Student(180)
print(rafael.amount_of_student)

down_syndrome = Student(142)
print(down_syndrome.amount_of_student)

print(eyluel.amount_of_student)

print(down_syndrome)


