class Student():
    student_name = "Amanda"
    Marks = 17
    
    @classmethod
    def setAttributes(cls):
        Student.student_name = "Paul renard"
        Student.Marks = 12
        return(f"my name is {Student.student_name} and i have {Student.Marks}/20 in french")

print(Student.student_name)
print(Student.Marks)
print(f"\n{Student.setAttributes()}\n")