class Student():
    student_id= "0077777776"
    student_name = "angelo"
    student_class = "from 4"
    
    @classmethod
    def Display(cls):
        return(f"number {Student.student_id} has as name {Student.student_name}  on do {Student.student_class}")
    
print(Student.__dict__)