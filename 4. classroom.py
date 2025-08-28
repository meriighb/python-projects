#Create a class named Classroom with attributes room_number, capacity, and section.

class Classroom:
    def __init__(self, room_number, capacity, section):
        self.room_number = room_number
        self.capacity = capacity
        self.section = section
        
    def classroom(self):
        print(f"room number: {self.room_number}, capacity: {self.capacity}, section: {self.section}")

classroom1 = Classroom("106", "35", "A")
classroom1.classroom()