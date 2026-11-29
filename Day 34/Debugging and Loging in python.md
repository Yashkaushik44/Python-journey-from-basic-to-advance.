#                                                                                     Python packaging, debugging and code quality

---

# pyproject.toml

`pyproject.toml` is a configuration file used to store information about a Python project, its dependencies, build system and configuration of tools used in the project.

The file uses TOML syntax, in which we use `[]` to define a section and `=` to assign a value to a key.

```toml
#example of pyproject.toml

[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "my-project"
version = "0.1.0"
description = "My Python project"
requires-python = ">=3.10"
dependencies = ["requests>=2.30"]
```

- `[build-system]`
	used to specify the requirements needed for building the project and the backend used to build it.

- `[project]`
	used to store the information about the project like its name, version, description, compatible Python versions and dependencies.

- `[tool]`
	used to store configuration of tools which support `pyproject.toml`. Each tool has its own section like `[tool.black]`.

`requires` in `[build-system]` specifies the packages needed to build the project whereas `dependencies` specifies the packages needed by the project itself.

We can also define optional dependencies of a project using `[project.optional-dependencies]`.

**Note:-** `pyproject.toml` does not install the dependencies or create a virtual environment by itself. Unlike `Pipfile.lock`, it does not necessarily store the exact versions of all the dependencies. We can use it along with `requirements.txt` or the Pipenv files.

---

# Python packaging

We use Python packaging to make a Python project installable and distributable.

The package which we import in our code is called an import package whereas the package which we install using `pip` is a distribution package. A distribution package can contain one or more modules or import packages and their names need not be the same.

For the above `pyproject.toml` file we can have the following project structure.

```
my-project/
    pyproject.toml
    my_package/
        __init__.py
```

`setuptools` is a build backend which we use here for building the project. We use a build frontend to call the build backend for building the project.

```bash
#run these commands from the project directory

python -m pip install . #installs the project along with its dependencies

python -m pip install -e . #installs the project in editable mode
```

In editable mode the changes made in the Python source files are generally accessible without installing the project again. Changes made in the dependencies or project metadata may require us to install it again.

```bash
python -m pip install build #installs the build frontend

python -m build #builds the project
```

By default the built files are stored in the `dist` directory. We get a source distribution (`.tar.gz`) which contains the source files and the metadata needed for building the project and a wheel (`.whl`) which is a built distribution.

**Note:-** Building a project does not install it or publish it on PyPI.

---

# Debugging and tracebacks

We use debugging to find and correct errors in our code. These errors can also be logical errors in which the code works but does not give us the desired output.

When an exception occurs and is not handled, Python generally displays a traceback. We use tracebacks to check the file, line number and the function in which the exception occurred.

```python
#example of an error in the code

def divide(a,b):

	return a/b

print(divide(10,0))
```

An example of the traceback for the above code is:-

```
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print(divide(10,0))
  File "main.py", line 5, in divide
    return a/b
ZeroDivisionError: division by zero
```

The last line of the traceback tells us the type of exception and its message. The lines above it tell us the function calls made until the exception occurred, with the most recent call being the last one.

In this case the exception occurred inside `divide()` but the cause of the exception is the value `0` which we passed to the function.

---

# Breakpoints and pdb

We use breakpoints to pause the execution of our code at a certain point so that we can check the values of variables at that point.

We use the built-in `breakpoint()` function to set a breakpoint in our code. By default it opens the `pdb` debugger when the function is called.

`pdb` is a module in Python which we use to debug our code by executing the code step by step.

```python
#example

def add(a,b):

	return a+b

num = 5

breakpoint() #pauses the execution of the code

result = add(num,10)

print(result) #output: 15, when execution is continued
```

We get a `(Pdb)` prompt in which we can enter commands to check the values of variables and continue the execution of the code.

```text
#example of commands entered at the above breakpoint (illustrative)
(Pdb) p num
5
(Pdb) n
(Pdb) p result
15
(Pdb) c
15
```

**Some of the commands used in pdb**:-

- `p`
	used to evaluate and display the value of an expression.

- `n` or `next`
	used to execute the current line and go to the next line in the current function or until the function returns, without stepping inside a called function.

- `s` or `step`
	used to execute the code step by step and can also go inside a function being called.

- `c` or `continue`
	used to continue the execution of the code until another stopping point is reached or the code ends.

- `b` or `break`
	used to set a breakpoint at a certain line or display existing breakpoints when used without an argument.

- `cl` or `clear`
	used to remove breakpoints.

- `w` or `where`
	used to check the current function call stack.

- `q` or `quit`
	used to exit the debugger and stop the debugged execution.

We can also use `pdb.set_trace()` in place of `breakpoint()` by importing the `pdb` module.

```python
import pdb

num = 5

pdb.set_trace()

print(num)
```

For starting the execution of a Python file using `pdb` we use the following command.

```bash
python -m pdb main.py
```

---

# Logging

We use logging to record information about the events occurring during the execution of our code. Unlike `print()` we can specify the level of the message and where we want to store or display it.

For logging we use the built-in `logging` module.

**There are five commonly used logging levels**:-

- `DEBUG`
	used to record information for debugging the code.

- `INFO`
	used to record information about the normal execution of the code.

- `WARNING`
	used to record a potential problem in the code.

- `ERROR`
	used to record an error which occurred during the execution of the code.

- `CRITICAL`
	used to record a serious error in the code.

By default the level of the root logger is `WARNING` due to which the `DEBUG` and `INFO` messages are not displayed in the default configuration.

```python
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

logging.debug("Debugging the code") #not displayed

logging.info("Code started") #output: INFO: Code started

logging.error("An error occurred") #output: ERROR: An error occurred
```

We use `logging.basicConfig()` to set the basic configuration of the root logger. We can use `%(asctime)s` in `format` for displaying the time and `filename` for storing the logs in a file.

```python
import logging

logging.basicConfig(filename="app.log", level=logging.INFO, format="%(asctime)s: %(message)s")

logger = logging.getLogger(__name__) #creates or gets a named logger

logger.info("Code started") #the message is stored in app.log
```

We use `logging.exception()` inside an exception handler to log an error along with its traceback.

**Note:-** Using `logging.error()` or `logging.critical()` does not raise an exception or stop the execution of the code by itself.

---

# Formatting with Black

We use code formatters to format our code without having to manually change the spacing, indentation and other formatting of our code.

Black is a third party Python code formatter which we can install using `pip`.

```bash
python -m pip install black

black main.py #formats the main.py file

black . #formats the Python files in the directory according to its file discovery rules

black --check main.py #checks if the file needs formatting without changing the file
```

```python
#example of main.py before formatting

num=[1,2,3]
print( num )
```

```python
#main.py after formatting (default formatting)

num = [1, 2, 3]
print(num)
```

We can change some of the configuration of Black in the `pyproject.toml` file.

```toml
[tool.black]
line-length = 100
```

The above configuration changes the preferred line length from the default of 88 characters to 100 characters.

**Note:-** Formatting the code does not correct logical errors in our code.

---

# Linting with Ruff

We use linting to check our code for certain issues like unused imports and violations of coding rules without executing the code.

Ruff is a third party tool which we can use for linting as well as formatting our Python code.

```bash
python -m pip install ruff

ruff check main.py #checks the main.py file

ruff check --fix main.py #fixes issues which have supported automatic fixes enabled
```

```python
#example of main.py

import math

num = 5

print(num)
```

In the above code we imported `math` but did not use it. Ruff reports this as an unused import with the rule code `F401` and can remove the unused import using `--fix`.

We can select the linting rules in the `pyproject.toml` file.

```toml
[tool.ruff.lint]
select = ["F"] #enables the Pyflakes rules
```

For formatting our code using Ruff we use `ruff format main.py`. Unlike `ruff check`, this command formats the code instead of checking it for linting issues.

---

# Static type checking

We use static type checking to check for type related errors in our code without executing the code itself.

Python is dynamically typed but we can specify the expected data types of variables, parameters and return values using type annotations.

```python
#example

num: int = 5

def add(a: int,b: int) -> int:

	return a+b

print(add(2,3)) #output: 5
```

`-> int` specifies the expected data type of the value returned by the function.

**Note:-** Type annotations do not restrict the data type of a value at runtime by themselves.

We use a third party static type checker called mypy to check for type related errors.

```bash
python -m pip install mypy

mypy main.py #checks the types in the main.py file
```

```python
#example of a type checking error

def greet(name: str) -> None:

	print(name)

greet(10) #output: 10, but gives an error when checked using mypy
```

In the above code mypy reports an incompatible argument type (`arg-type`) because we passed an `int` to a function which expects a `str`. The code itself can still execute as `print()` can display an integer value.

We can also specify the configuration of mypy in the `[tool.mypy]` section of the `pyproject.toml` file.
