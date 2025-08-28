class Phone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        
    def phone(self):
        print(f"The phone brand is {self.brand}, and the model is {self.model}, price {self.price}")
        
#main program
phone1 = Phone("Infinix", "Infinix zero 5 g 2024", "13,000")
phone1.phone()