import datetime

class BankAccount:

    def __init__(self, owner, balance = 0):
    
        self.owner_name = owner
        self.balance = balance

    def deposit(self, amount):

        if amount <= 0:

            return "Negative amount or zero amount cannot be deposited"

        else:

            self.balance += amount

            return f"Rs.{amount} has been deposited and the current balance is {self.balance}"

    
    def withdraw(self, amount):

        if amount > self.balance:

            return f"Insufficnt balance!\nThe current balance is {self.balance}"

        else:

            self.balance -= amount

            return f"Rs. {amount} has been deducted from the account of Mr./Mrs/Ms. {self.owner_name}.\nCurrent balance is {self.balance}"

    def __str__(self):

        return f"Account info:\n{self.owner_name} : {self.balance}"

    def __repr__(self):

        return f"BankAccount('{self.owner_name}', '{self.balance}')"

class Employee:

    raise_amount = 1.04
    company_name = "NexusCorp"
    tax_rate = 0.10

    def __init__(self, first, last, pay, emp_id = None):

        self.first_name = first
        self.last_name = last
        self._pay = pay
        self.emp_id = emp_id
        self.account = BankAccount(self.full_name, 0)

        self.department = None
        self.manager = None

    @property
    def pay(self):

        return self._pay

    @pay.setter
    def pay(self, value):

        if value < 0:

            print("Pay cannot be negative!")
            
            return

        self._pay = value

    @property
    def tax(self):
        
        return int(self.pay * self.tax_rate)

    @property
    def net_pay(self):

        return self.pay - self.tax

    @property
    def full_name(self):

        return f"{self.first_name} {self.last_name}"

    @full_name.setter
    def full_name(self, name):

        parts = name.split(" ")

        if len(parts) < 2:

            print("Need a first name and last name seperated with a backspace")

            return

        self.first_name = parts[0]
        self.last_name = parts[1]

        return f"{self.first_name} {self.last_name}"

    @property
    def email(self):

        return f"{self.first_name.lower()}.{self.last_name.lower()}@{self.company_name.lower()}.com"

    def apply_raise(self):

        self.pay = int(self.pay * self.raise_amount)

        return self.pay

    def credit_salary(self):

        self.account.deposit(self.net_pay)

        return self.account.balance

    @classmethod
    def set_raise_amount(cls, amount):

        cls.raise_amount = amount

    @classmethod
    def from_dict(cls, data): 
        #data is in the format of {"first": , "last": , "pay": , "emp_id": }
        return cls(data["first"], data["last"], data["pay"], data.get("emp_id"))

    @staticmethod
    def is_workday(day):

        return day.weekday() < 5

    @staticmethod
    def calculate_tax(amount, rate = 0.10):

        return int(amount * rate)

    def __str__(self):

        return f"[{self.emp_id}], {self.full_name}, Role : {self.__class__.__name__} ,Pay : Rs.{self.pay}, Net Pay : Rs.{self.net_pay}, email : {self.email}"

    def __repr__(self):

        return f"Employee('{self.first_name}', '{self.last_name}', {self.pay})"

    def __eq__(self, other):

        if not isinstance(other, Employee):

            return False

        return self.emp_id == other.emp_id

class Developer(Employee):

    raise_amount = 1.10

    def __init__(self, first, last, pay, language, emp_id=None):
        
        super().__init__(first, last, pay, emp_id)
        self.language = language

    def __str__(self):

        return super().__str__() + f", Language : {self.language}"

    def __repr__(self):
        
        return f"Developer('{self.first_name}', '{self.last_name}', {self.pay}, '{self.language}')"

class Manager(Employee):

    raise_amount = 1.07
    
    def __init__(self, first, last, pay, emp_id=None):
        
        super().__init__(first, last, pay, emp_id)
        self.team = {}

    def add_to_team(self, employee):

        if employee.emp_id in self.team:

            print("Already in the team")

            return

        self.team[employee.emp_id] = employee

        employee.manager = self

    def remove_from_team(self, emp_id):

        removed = self.team.pop(emp_id, None) #None is used to avoid KeyError when there is no emp_id found

        if removed:

            removed.manager = None

            return f"Employee {removed} is removed."

    def team_payroll(self):

        total = 0

        for emp in self.team.values():

            total += emp.net_pay

        return total

    def __str__(self):
        
        return super().__str__() + f"Team size: {len(self.team)}"

    def __repr__(self):
        return super().__repr__().replace("Employee", "Manager")

class Intern(Employee):

    raise_amount = 1.0 # No raise
    tax_rate = 0 # Interns will not pay tax

    def __init__(self, first, last, stipend, mentor = None, emp_id=None):
        
        super().__init__(first, last, stipend, emp_id)
        self.mentor = mentor

    def __str__(self):

        mentor_name = self.mentor.full_name if self.mentor else "None"
        
        return super().__str__() + f", Mentor {mentor_name}"

class Department:

    def __init__(self, name):

        self.name = name
        self.employees = {}

    def add_employee(self, employee):

        self.employees[employee.emp_id] = employee
        employee.department = self

    def remove_employee(self, emp_id):

        return self.employees.pop(emp_id, None)

    def apply_department_raise(self):

        for emp in self.employees.values():

            emp.apply_raise()

    def total_payroll(self):

        return sum(emp.net_pay for emp in self.employees.values())

    def get_by_type(self, emp_type):

        result = {}

        for e_id, emp in self.employees.items():

            if isinstance(emp, emp_type):

                result[e_id] = emp
                
        return result

    def __str__(self):

        return f"Department : {self.name}, Employees : {len(self.employees)}, Pay : Rs.{self.total_payroll()}"

class Company:

    def __init__(self, name):

        self.name = name
        self.departments = {}
        Employee.company_name = name

    def create_department(self, name):

        if name in self.departments:

            print("Department already exists!")

            return

        new_department = Department(name)

        self.departments[name] = new_department #new_department will hold the object for the department like name and employees

        return new_department

    def add_employee_to_department(self, dept_name, employee):

        if dept_name not in self.departments:

            print("Department not found.")

            return

        self.departments[dept_name].add_employee(employee)

    def bulk_add_from_dicts(self, dept_name, data_list):

        for data in data_list:

            if data.get("type") == "Developer":

                emp = Developer.from_dict(data)

                emp.language = data.get("language", "Unknown") #If language is not found in emp data then it will write it up as Unknown

            elif data.get("type") == "Manager":

                emp = Manager.from_dict(data)

            elif data.get("type") == "Intern":

                emp = Intern.from_dict(data)

            else:

                emp = Employee.from_dict(data)

            self.add_employee_to_department(dept_name, emp)

    def company_wide_raise(self, new_amount = None):

        if new_amount:

            Employee.set_raise_amount(new_amount)
            Developer.set_raise_amount(new_amount)
            Manager.set_raise_amount(new_amount)

        for dept in self.departments.values():

            dept.apply_department_raise()

    def credit_all_salaries(self):

        total_credited_amount = 0
        
        for dept in self.departments.values():
            for emp in dept.employees.values():

                emp.credit_salary()
                total_credited_amount += emp.net_pay

        return total_credited_amount

    def full_report(self):

        print("=" * 70)
        print(f"{self.name.upper()} FULL REPORT")
        print("=" * 70)

        grand_total = 0

        for dept_name, dept in self.departments.items():

            print(dept)

            for e_id, emp in dept.employees.items():

                print("  ", emp)

                if isinstance(emp, Manager) and emp.team:

                    print("    Teams:")

                    for t_id, member in emp.team.items():

                        print(f"      ->{member.full_name}")

            grand_total += dept.total_payroll()

            print() # for extra new line

        print(f"Grand total payroll: Rs.{grand_total}")
        
        print("=" * 70)

    def find_employees(self, emp_id):

        for dept in self.departments.values():

            if emp_id in dept.employees:

                return dept.employees[emp_id]

        return None

    def transfer_employee(self, emp_id, new_dept_name):

        emp = self.find_employees(emp_id)

        if not emp or new_dept_name not in self.departments:

            print("Transfer failed!")

            return

        #Remove from old department
        if emp.department:

            emp.department.remove_employee(emp_id)

        #Adding to new department
        self.departments[new_dept_name].add_employee(emp)
        print(f"Employee {emp.full_name} with employee ID {emp.emp_id} is transferred to {new_dept_name}")