
# vehicle [name,brand,price,fuel_type, start(),accelerate(),stop()]

class Vehicle:
    name:str
    brand:str
    price:int
    fuel_type:str

    def start(self):
        print("Starting...")
    
    def accelerate(self):
        print("Accelerating...")

    def stop(self):
        print("Stopped...")


