#                                                            Python package management, virtual environments and .env file 
---

# pip and PyPI

We use `pip` (pip installs packages) to install third-party packages in python.

PyPI stands for Python Package Index. It is a repository from which pip by default gets the packages to install. It is not necessary for a python package to be available on PyPI as pip can also install packages from other sources.

We don't need to install standard library modules like `os` using pip but we need to install third-party packages like `requests` if they are not already installed in our environment.

```bash
python -m pip --version #to check the version of pip

python -m pip install requests #to install the requests package

python -m pip install requests==2.32.5 #to install a specific version of the package

python -m pip install --upgrade requests #to update the package

python -m pip list #to get the list of installed packages

python -m pip show requests #to get the information of the installed package

python -m pip uninstall requests #to uninstall the package
```

If a package needs other packages to work then those packages are called its dependencies. pip also installs the required dependencies if their versions can be resolved but uninstalling the package doesn't necessarily uninstall its dependencies.

**Note:-** We use `python -m pip` so that the pip of the python interpreter we are using is executed. Using `pip` directly can install the package for a different python interpreter.

Some python installations don't have pip and some operating systems don't allow us to install packages in the system python environment using pip. For installing packages for our project we can use a virtual environment.

After installing a package we still need to import it in our python program.

example:-

```python
import requests #we need to install requests before importing it
```

It is not necessary for the name used to install a package and the name used to import it to be the same.

---

# Virtual environments

We use virtual environments to install packages for a particular project without affecting the packages installed for our other projects.

This is useful when one project needs a different version of a package than the other project.

For creating a virtual environment in python we use the `venv` module which is a part of the standard library of python.

```bash
python -m venv .venv #this creates a virtual environment in the .venv directory

source .venv/bin/activate #this activates the virtual environment in linux

python -m pip install requests #this installs requests in our virtual environment

python -m pip list #to get the list of packages installed in our virtual environment

deactivate #to deactivate the virtual environment
```

When we create a virtual environment it has its own package installation directory and uses the python version with which we created it. It usually has pip installed in it as well.

When we activate the virtual environment the terminal uses the python and pip of that virtual environment instead of the ones we were using before activating it.

**Note:-** It is not necessary to activate the virtual environment to use it, we can also use `.venv/bin/python` directly. Deactivating the virtual environment doesn't delete the environment or the packages installed in it.

A virtual environment only provides isolation for our python environment and not for the whole operating system.

---

# Pipenv

We use Pipenv to manage the virtual environment and the dependencies of our python project.

Pipenv is not a part of the standard library of python and we can install it using `pipx` (a tool to install python command line applications in their own virtual environments).

```bash
pipx install pipenv #pipx should already be installed for this command to work
```

```bash
pipenv install requests #this installs requests in the environment managed by pipenv

pipenv install --dev pytest #to install a package needed for development of the project

pipenv shell #to enter the shell of the virtual environment
```

We can also run our python file in the virtual environment without using `pipenv shell`.

```bash
pipenv run python main.py
```

When we install a package using Pipenv it creates a virtual environment if needed and manages the dependencies using 2 files:-

- Pipfile
- Pipfile.lock

`Pipfile` is a file used to store the packages and the versions of the packages required by our project. It uses TOML syntax.

example:-

`Pipfile`

```toml
[[source]]
url = "https://pypi.org/simple"
verify_ssl = true
name = "pypi"

[packages]
requests = "*"

[dev-packages]
pytest = "*"
```

In `[packages]` we store the dependencies required by our project and in `[dev-packages]` we store the dependencies required for development of our project. We can also specify the python version required by our project in `[requires]`.

Here `*` means that we are not specifying a particular version of the package.

`Pipfile.lock` is a JSON file in which Pipenv stores the exact resolved versions of the packages and their dependencies along with their hashes where applicable. Hashes are used to check if the package files being installed match the expected files.

A direct dependency is a package required by our project whereas a transitive dependency is a package required through another dependency of our project. Both can be stored in `Pipfile.lock`.

```bash
pipenv lock #to resolve the dependencies and create or update the Pipfile.lock file

pipenv sync #to install packages according to the existing Pipfile.lock file

pipenv sync --dev #to also install the development dependencies

pipenv uninstall requests #to uninstall requests and update the dependency files
```

We use `pipenv install` to install the dependencies of the project and update the lock file if needed but `pipenv sync` installs the locked dependencies without resolving them again.

---

# requirements.txt and version pinning

We use a `requirements.txt` file to store the package installation requirements of our python project so that we can install them using pip in another environment.

We can write the name of the package directly in the file or specify the version of the package we need to install. Specifying an exact version of a package is called version pinning.

example:-

`requirements.txt`

```text
requests==2.32.5
python-dotenv>=1.0.0,<2.0.0
```

Here `==` is used to specify an exact version of the package and `>=` and `<` are used to specify the range of versions of the package that can be installed. Both the conditions separated by the comma need to be satisfied.

We can also use `>`, `<=` and `!=` to specify the versions and `~=1.2.3` to allow versions from 1.2.3 up to but not including 1.3.0.

It is not necessary to write the names and versions of all the installed packages ourselves in the file. For this we can use `pip freeze`.

```bash
python -m pip freeze > requirements.txt #this stores the installed package requirements in the requirements.txt file

python -m pip install -r requirements.txt #this installs the packages according to the requirements.txt file
```

**Note:-** `pip freeze` gets the packages installed in the environment we are using and not just the packages being used in our python program. The above command will overwrite the requirements.txt file if it already exists.

For recreating the environment of our project we can create a new virtual environment using the same python version and install the packages from the `requirements.txt` file in it.

If we haven't specified the exact versions of all the dependencies then the versions installed in the new environment can be different. Even with the same package versions the environment can differ due to the python version or the operating system we are using.

---

# Environment variables, .env files and secret management

Environment variables are named values stored in the environment of a process. We use them to provide values to our python program without specifying those values directly in our code.

For setting an environment variable from the terminal in linux we use `export`.

```bash
export PORT="8000"
```

For getting the value of an environment variable in python we use the `os` module.

example:-

```python
import os

port = os.environ["PORT"] #to get the value of the PORT environment variable

print(port)

port = int(os.getenv("PORT", "5000")) #we are converting the string value into integer data type

print(port + 1)
```

If the environment variable doesn't exist then `os.environ["PORT"]` will give a KeyError but `os.getenv("PORT")` will return None. We can also pass a default value in `os.getenv()` which will be returned if the environment variable doesn't exist.

We can set an environment variable in our python program using `os.environ["PORT"] = "8000"`. This changes the environment of our python process and doesn't permanently set the variable for other processes.

We use a `.env` file to store the names and values of the environment variables we need for our project. Python doesn't load the values from this file on its own.

For this we can use the `python-dotenv` package.

```bash
python -m pip install python-dotenv
```

example:-

`.env`

```text
PORT=8000
API_KEY=your_api_key_here
```

```python
import os
from dotenv import load_dotenv

load_dotenv() #this loads the values from the .env file into the environment

port = os.getenv("PORT")
api_key = os.getenv("API_KEY")

print(port)
```

**Note:-** By default `load_dotenv()` doesn't replace the values of the environment variables that already exist. For replacing them we can use `load_dotenv(override=True)`.

We can store values like API keys, access tokens and passwords in our `.env` file instead of writing them directly in our python code. But we should not share the `.env` file containing these values as the values are stored as plain text and are not encrypted.

For this we can add the file in our `.gitignore` file so that git ignores the untracked `.env` file.

`.gitignore`

```text
.env
```

We can also create a `.env.example` file to tell the user which variables are needed for running the program without giving them the actual secret values.

`.env.example`

```text
PORT=8000
API_KEY=your_api_key_here
```

**Note:-** Adding the `.env` file in `.gitignore` doesn't remove the file if it is already tracked by git or remove the secrets from previous commits. If a secret has been exposed we need to revoke or replace it.
