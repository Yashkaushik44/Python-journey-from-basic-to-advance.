class Employee:

    num_of_employess = 0

    raise_amount = 1.04

    def __init__(self, first_name, last_name, salary):

        self.first = first_name
        self.last = last_name
        self.pay = salary
        self.email = self.first + self.last + "@gmail.com"

    @property
    def fullname(self):

        return f"{self.first} {self.last}"
    
    def apply_raise(self):

        self.pay = self.pay * self.raise_amount

    @classmethod #this is a class method and it operates on the whole class
    def set_raise_amount(cls, amount): #like self, class method takes cls
        
        cls.raise_amount = amount #this sets the new value of raise_amount in the class variable

    @classmethod
    def from_string(cls, name_string):

        first, last, pay = name_string.split("-")

        return cls(first, last, pay)

    @staticmethod #this doesn't require self or cls
    def is_workday(day):

        if day.weekday() == 5  or day.weekday() == 6:
            return False
        return True


emp_str1 = "Lakshay-garg-25000"
emp_str2 = "Ansh-kaushik-40000"
emp_str3 = "Yash-kaushik-200000"

new_emp1 = Employee.from_string(emp_str1)
new_emp2 = Employee.from_string(emp_str2)
new_emp3 = Employee.from_string(emp_str3)

import datetime

my_date = datetime.date(2026,10, 28)

print(Employee.is_workday(my_date))
print(new_emp1.__dict__)
print(new_emp2.__dict__)
print(new_emp3.__dict__)
    
