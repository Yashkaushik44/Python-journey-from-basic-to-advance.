# NexusCorp Employee & Payroll Management System

A command-line Python project that models a company's employees, departments, and payroll using object-oriented programming. It demonstrates inheritance, properties, class/static methods, dunder methods, and composition in a single file.

## Features

- **Bank accounts**: deposit and withdraw with validation
- **Employee hierarchy**: `Employee`, `Developer`, `Manager`, `Intern`, each with its own raise percentage and tax rules
- **Payroll**: automatic tax calculation, net pay, and salary crediting to each employee's bank account
- **Departments**: add, remove, filter by employee type, and apply raises to a whole department
- **Company**: create departments, bulk-load employees from dictionaries, transfer employees, run company-wide raises, and print a full report
- **Teams**: managers can add and remove team members and compute team payroll

## Requirements

- Python 3.8 or higher
- No external dependencies (uses only the standard library)

## Project Structure

```
.
├── main.py       # All classes and logic
├── README.md
```

## Classes Overview

| Class | Description |
|---|---|
| `BankAccount` | Holds owner name and balance; supports `deposit()` and `withdraw()` |
| `Employee` | Base class with pay, tax, net pay, email, raise, and salary crediting |
| `Developer` | Employee with a programming `language`; 10% raise |
| `Manager` | Employee with a `team`; 7% raise; team payroll calculation |
| `Intern` | Employee with an optional `mentor`; no raise and no tax |
| `Department` | Stores employees by ID; payroll and raise operations |
| `Company` | Top-level container for departments and company-wide operations |

### Default Values

| Role | Raise | Tax Rate |
|---|---|---|
| Employee | 4% | 10% |
| Developer | 10% | 10% |
| Manager | 7% | 10% |
| Intern | 0% | 0% |

## Usage

Clone the repository and run or import `main.py`:

```bash
git clone <your-repo-url>
cd <your-repo-folder>
python main.py
```

### Example

```python
from main import Company, Developer, Manager, Intern

# Create company and departments
company = Company("NexusCorp")
company.create_department("Engineering")

# Create employees
dev = Developer("Aman", "Sharma", 80000, "Python", emp_id=1)
mgr = Manager("Riya", "Verma", 120000, emp_id=2)
intern = Intern("Karan", "Singh", 15000, mentor=dev, emp_id=3)

# Add to department
for emp in (dev, mgr, intern):
    company.add_employee_to_department("Engineering", emp)

# Build a team
mgr.add_to_team(dev)
mgr.add_to_team(intern)

# Payroll operations
company.company_wide_raise()
company.credit_all_salaries()

# Print report
company.full_report()
```

### Bulk Loading from Dictionaries

```python
data = [
    {"type": "Developer", "first": "Neha", "last": "Gupta", "pay": 90000, "emp_id": 4, "language": "Go"},
    {"type": "Manager",   "first": "Arjun", "last": "Mehta", "pay": 110000, "emp_id": 5},
]
company.bulk_add_from_dicts("Engineering", data)
```

### Transferring Employees

```python
company.create_department("Operations")
company.transfer_employee(4, "Operations")
```

## Key Concepts Demonstrated

- Inheritance and `super()`
- `@property` and setters for validation
- `@classmethod` (alternate constructors) and `@staticmethod`
- Class vs. instance attributes
- Dunder methods: `__str__`, `__repr__`, `__eq__`
- Composition (`Employee` has a `BankAccount`; `Company` has `Department`s)

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

## License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2026 Yash Kaushik

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
