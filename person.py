from validator import *


class Person:
    def __init__(self, name, family, birthday_date):
        self.name = name
        self.family = family
        self.birthday_date = birthday_date


    def save(self):
        print("save", self._name, self.family, self._birthday_date)


    def get_name(self):
        print("Getter")
        return self._name

    def set_name(self, name):
        print("Setter")
        name_validator(name)
        self._name = name

    def get_birthday_date(self):
        return self._birthday_date

    def set_birthday_date(self, birthday_date):
        date_validator(birthday_date)
        self._birthday_date = birthday_date

    name = property(get_name, set_name)
    birthday_date = property(get_birthday_date, set_birthday_date)







