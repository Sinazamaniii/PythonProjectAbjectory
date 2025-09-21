class House:
    def __init__(self, city, accommodation, price):
        self.name = city
        self.accommodation = accommodation
        self.price = price


    def save(self):
        print("save", self.city, self.accommodation, self.price)

