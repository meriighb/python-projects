class Teacher:
    def __init__(self, name, age, subject, year):
        self.name = name
        self.age = age
        self.subject = subject
        self.year = year
        
    def teacher(self):
        print(f"hello student! ako nga pala si {self.name}, a {self.age} years old, ang guro nyo sa {self.subject}, sa taong {self.year}")
        
#main program

teacher1 = Teacher("shami", "18", "math", "2025")
teacher1.teacher()