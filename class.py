# Assignment 1: Design Your Own Class

# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Child Class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # calling parent constructor
        self.os = os
        self.storage = storage
    
    def make_call(self, number):
        return f"Calling {number} using {self.brand} {self.model}..."
    
    def install_app(self, app_name):
        return f"Installing {app_name} on {self.brand} {self.model}."
    
    def phone_info(self):
        return f"{self.device_info()} runs on {self.os} with {self.storage}GB storage."


# Testing Smartphone Class
phone1 = Smartphone("Samsung", "Galaxy S24", "Android", 256)
phone2 = Smartphone("Apple", "iPhone 15", "iOS", 512)

print(phone1.phone_info())
print(phone1.make_call("0722000000"))
print(phone2.install_app("WhatsApp"))


# ----------------------------------------------------------
# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass   # abstract idea of moving


class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing 🚤"


# Testing Polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
