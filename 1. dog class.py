class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age 
        self.breed = breed
        
    def dog(self):
        print(f"arf i am {self.name}, a {self.age} year old, {self.breed}.")

#main program
dog1 = Dog("casper","2","aspin")

dog1.dog()