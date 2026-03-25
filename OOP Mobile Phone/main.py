class Mobilephone():
    def __init__(self,percent,model):
    
        self.battery = percent
        self.model = model
    
    def use_phone(self):
        self.battery -= 5
        print(f"Model: {self.model} and you have {self.battery} percent.")

phone_info = Mobilephone(100,"IPhone 17 Pro Max")
phone_info.use_phone()
new_phone_info = Mobilephone(38,"Samsung Gakaxy S26 Ultra")
new_phone_info.use_phone()

