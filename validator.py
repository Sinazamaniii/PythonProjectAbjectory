from datetime import datetime
import re

def date_validator(my_date):
    my_date = datetime.strptime(my_date, "%m/%d/%Y").date()


def name_validator(name):
    if not re.match(r"^[A-Za-z\s]{5-30}$", name):
        raise ValueError("invalid name!!!")


def family_validator(family):
    if not re.match(r"^[A-Za-z\s]{5-30}$", family):
        raise ValueError("invalid family!!!")

