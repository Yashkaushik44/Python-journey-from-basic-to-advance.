class Employee:

    raise_amt = 1.03

    def __init__(self, first_name, last_name, pay): #method

        self.first = first_name #instance attribute
        self.last = last_name
        self.pay = pay
        self.email = self.first + self.last + "@email.com"

    @property
    def apply_raise(self):

        self.pay = self.pay * self.raise_amt

        return self.pay

class Developer(Employee): #this is a subclass which inherit all the methods and functions of the Employee class

    raise_amt = 8

    def __init__(self, first_name, last_name, pay, program_language):

        super().__init__(first_name, last_name, pay) #super() takes all the specifed objects from the parent class
        self.language = program_language

dev1 = Developer("Yash", "Kaushik", 200000, "Python")
dev2 = Developer("User", "Name", 10000, "C++")

print(dev1.email)
print(dev2.pay)
dev2.apply_raise
print(dev2.pay)
