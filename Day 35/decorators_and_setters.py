'''
class PayRoll:

    def __init__(self, first_name, last_name, pay):

        self.first_name = first_name
        self.last_name = last_name
        self.pay = pay
        self.tax = pay * 10/100
        self.final_pay = self.pay - self.tax
        self.email = self.first_name + "." + self.last_name + "@email.com"
    
    def fullname(self):
        
        return f"{self.first_name} {self.last_name}"

    def payroll(self):

        return f"{self.first_name} {self.last_name} gets {self.final_pay} in hand payment at the end of month."

emp1 = PayrRoll("Yash", "Kaushik", 50000)

print(emp1.__dict__, end="\n\n")

print(emp1.payroll())
'''

#Now if we want to change the name we have to write emp1.first_name = "new_first name" but when we print the email variable it will use the previous name rather then the new name.
#to avoid that we use decorators
#if we want to use fullname() method

class PayRoll:

    def __init__(self, first_name, last_name, pay):

        self.first_name = first_name
        self.last_name = last_name
        self.pay = pay
        self.tax = pay * 10/100
        self.final_pay = self.pay - self.tax
    
    @property #this is a decorator.
    def email(self):
        
        return f"{self.first_name}.{self.last_name}@email.com"

    @property
    def fullname(self):
        
        return f"{self.first_name} {self.last_name}"
    
    @fullname.setter #this let us set a value of our choice directly
    def fullname(self, name):
        
        first, last = name.split(" ") #this will split the name from the first backspace and store the first element into first and the second element in last.

        self.first_name = first #this step is required to save the new name in the class
        self.last_name = last 
        
    @property
    def payroll(self):

        return f"{self.first_name} {self.last_name} gets {self.final_pay} in hand payment at the end of month."

emp1 = PayRoll("Yash", "Kaushik", 50000)

emp1.first_name = "Ansh"

emp1.fullname = "Lakshay Garg" #to assign this we need to use a setter

print(emp1.__dict__, end="\n\n")

print(emp1.payroll)

print(emp1.fullname)

print(emp1.email)
