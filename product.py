from datetime import *

class Product:
    def __init__(self, name, date_time, price):
        self.name = name
        self.date_time = date_time
        self.price = price


    def save(self):
        print("save", self.name, self.date_time, self.price)