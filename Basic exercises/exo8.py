class Student():
    pass

class Marks():
    pass

student_01 = Student()
student_02 = Student()
Mark_01 = Marks()

print(f"\n verifie si les instances sont de la meme classe\n")
print(isinstance(student_01, Student))
print(isinstance(student_01, Marks))
print(isinstance(Mark_01, Student))
print(isinstance(Mark_01, Marks))

print(f"\nVerifie si les instances sont de la meme classe\n")
print(student_01.__class__ == student_02.__class__)
print(student_01.__class__ == Mark_01.__class__)

print(f"\n Verifie si les instances sontd e la eme classe que d'autres instances \n")
print(issubclass(student_01.__class__, Student))
print(issubclass(Mark_01.__class__, Student))