from datetime import *
from house import House
from lesson import Lesson
from person import Person
from product import Product
from validator import family_validator

#human = Person(name = "Alo", family= "alipour", birthday_date = "1990-01-01")
#print(human.__dict__)

house = House(city="tehran", accommodation="parking", price=500)
print(house.__dict__)

lesson = Lesson(book="lord of the rings", chapter=1, page=5)
print(lesson.__dict__)

product = Product(name="mobile", price=100, date_time=datetime.today())
print(product.__dict__)








