#!/usr/bin/env python
# coding: utf-8

# ## Activity 1: Designing a Class

# In[8]:


class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery_life = battery_life
        self.is_on = False
        self.__security_code = "1234"  

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is now OFF.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def charge_battery(self, amount):
        self.battery_life += amount
        if self.battery_life > 100:
            self.battery_life = 100
        print(f"{self.brand} {self.model} is now at {self.battery_life}% battery.")

    def show_specs(self):
        print(f"--- {self.brand} {self.model} Specs ---")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery_life}%")
        print(f"Power Status: {'ON' if self.is_on else 'OFF'}")

#Add an inheritance layer to explore polymorphism or encapsulation
    def get_security_code(self):
        return self.__security_code

    def set_security_code(self, new_code):
        if len(new_code) == 4 and new_code.isdigit():
            self.__security_code = new_code
            print("Security code updated.")
        else:
            print("Invalid code. Must be 4 digits.")


# ## Activity 2: Polymorphism Challenge

# In[9]:


class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚢")


# In[ ]:




