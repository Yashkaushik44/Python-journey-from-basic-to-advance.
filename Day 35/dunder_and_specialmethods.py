class Employee:

    def __init__(self, first_name, last_name, pay): # this double underscore on both sides of a special
                                                    #__special_method__ is called dunder

        self.first = first_name
        self.last  = last_name
        self.pay = pay
        self.email = self.first + self.last + "@email.com"

    def __repr__(self): #__repr__ is used to represent an object string for the developer,
                       #it is used to show what was used to create the object and its outcome can be used to recreate the same object.
                       #this is used for debugging

        return f"Employee ('{self.first}', '{self.last}', '{self.pay}')"

    def __str__(self): #this return a user friendly string made for users.

        return f"Name : {self.first + " " + self.last}, email ID is : {self.email}"

emp1 = Employee("Yash", "Kaushik", 300000)

print(emp1) #this will by default use the dunder str method as it is made for user
print(emp1.__repr__()) #repr is a special method made for developers to see only so it wont show until asked for it specifically
