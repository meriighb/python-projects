class Cat:
    def __init__(self, name, color, age, owner):
        self.name = name
        self.color = color
        self.age = age
        self.owner = owner
        
    def cat(self):
        print(f"cat name: {self.name}, color: {self.color}, age: {self.age}, owner: {self.owner}")
        
#main program
cat1 = Cat("taru", "black/gray", "6", "shamilat")
cat1.cat()