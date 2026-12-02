#                                                                           DataFrames and Basic Data Operations in Pandas
---

# DataFrames in Pandas

Pandas is a third party library in python which is used to work with data. We import pandas using `import pandas as pd` where pd is the name we are giving to the imported library.

A DataFrame is a 2 dimensional data structure in pandas which stores the data in the form of rows and columns. Each row has an index label and each column has a column name. Different columns can have different data types.

For creating a DataFrame we use `pd.DataFrame()` .

```python
#this is the syntax for creating a DataFrame. We are using <> for getting your input in it and it is not a syntax

<variable_name> = pd.DataFrame(<data>)
```

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Age": [18, 20, 19], "Marks": [60, 80, 90]}

df = pd.DataFrame(data) #the keys of the dictionary become the column names and the values become the data of the respective columns.

print(df)
```

output:-

```
   Name  Age  Marks
0  John   18     60
1   Sam   20     80
2  Alex   19     90
```

By default when we create a DataFrame from a dictionary of lists without giving any row indexes, pandas gives the indexes to the rows starting from 0. The lists in the dictionary should have the same number of elements.

We can also give our own row indexes using the `index` argument and give column names using the `columns` argument when creating a DataFrame from a list of lists.

example:-

```python
import pandas as pd

data = [["John", 18, 60], ["Sam", 20, 80], ["Alex", 19, 90]]

df = pd.DataFrame(data, index = [1, 2, 3], columns = ["Name", "Age", "Marks"])

print(df)

print(df["Marks"]) #this gives us the Marks column in the form of a Series.

print(df[["Name", "Marks"]]) #this gives us the Name and Marks columns in the form of a DataFrame.
```

output:-

```
   Name  Age  Marks
1  John   18     60
2   Sam   20     80
3  Alex   19     90
1    60
2    80
3    90
Name: Marks, dtype: int64
   Name  Marks
1  John     60
2   Sam     80
3  Alex     90
```

A Series is a 1 dimensional data structure in pandas which also has index labels. When we access a single column having a unique name in a DataFrame we get a Series but when we pass a list of column names we get a DataFrame.

---

# apply() function in Pandas

We use `apply()` in pandas to apply a function on the data of a Series or on the rows or columns of a DataFrame.

```python
#this is the syntax for using apply() on a column. We are using <> for getting your input in it and it is not a syntax.

<dataframe>[<column_name>].apply(<function_name>)
```

We only pass the name of the function without using `()` after it. When we use apply() on a column, the function gets the values of that column one by one and uses the returned values of the function to create the result.

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Marks": [60, 80, 90]}

df = pd.DataFrame(data)

def add_marks(marks):
    return marks + 5

df["New Marks"] = df["Marks"].apply(add_marks) #the returned values are stored in a new column named New Marks.

print(df)
```

output:-

```
   Name  Marks  New Marks
0  John     60         65
1   Sam     80         85
2  Alex     90         95
```

When using apply() directly on a DataFrame we use the `axis` argument to specify if we want to apply the function on the rows or the columns.

- axis = 0 :- passes each column as a Series to the function. This is the default value of axis.
- axis = 1 :- passes each row as a Series to the function.

example:-

```python
import pandas as pd

data = {"Maths": [60, 80, 90], "English": [70, 60, 80]}

df = pd.DataFrame(data)

def total(marks):
    return marks.sum()

print(df.apply(total, axis = 0)) #this gives us the total marks in each subject.

print(df.apply(total, axis = 1)) #this gives us the total marks of each student.
```

output:-

```
Maths      230
English    210
dtype: int64
0    130
1    140
2    170
dtype: int64
```

**Note:-** Using apply() doesn't normally change the original data. We can store its returned result in a variable or assign it to a column. The type of result that we get depends on the values returned by the function and how we are using apply().

---

# .shape and .info() in Pandas

We use `.shape` to get the number of rows and columns in a DataFrame. It returns a tuple where the first element is the number of rows and the second element is the number of columns.

We use `.info()` to get the information about the DataFrame like the row indexes, column names, number of non-null values in each column, data types of the columns and the memory usage of the DataFrame.

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Age": [18, 20, 19], "Marks": [60, 80, 90]}

df = pd.DataFrame(data)

print(df.shape)

print(df.shape[0]) #this gives us the number of rows.

print(df.shape[1]) #this gives us the number of columns.

df.info()
```

output:-

```
(3, 3)
3
3
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 3 entries, 0 to 2
Data columns (total 3 columns):
 #   Column  Non-Null Count  Dtype 
---  ------  --------------  ----- 
 0   Name    3 non-null      object
 1   Age     3 non-null      int64 
 2   Marks   3 non-null      int64 
dtypes: int64(2), object(1)
memory usage: 204.0+ bytes
```

Non-null count is the number of values in a column which are not considered as missing values by pandas. The data types and memory usage shown by info() can differ depending on the version of pandas and the system being used.

**Note:-** `.shape` is an attribute so we don't use `()` after it. `.info()` is a method which prints the information and returns None, so we don't need to use print() for it.

---

# .loc and .iloc in Pandas

We use `.loc` to access the rows and columns of a DataFrame using their labels and `.iloc` to access them using their integer positions which start from 0.

```python
#this is the syntax for using .loc and .iloc. We are using <> for getting your input in it and it is not a syntax.

<dataframe>.loc[<row_label>, <column_label>]

<dataframe>.iloc[<row_position>, <column_position>]
```

If we only pass a single row label or position then we get that row as a Series (when the row label is unique in the case of .loc). We can also pass a list of labels or positions to access multiple rows or columns. We use `:` if we want to access all the rows or columns.

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Age": [18, 20, 19], "Marks": [60, 80, 90]}

df = pd.DataFrame(data, index = [1, 2, 3])

print(df.loc[1, "Name"]) #this gives us the Name of the row having the index label 1.

print(df.iloc[1, 0]) #this gives us the value at the second row and first column.

print(df.loc[[1, 3], ["Name", "Marks"]])

print(df.iloc[[0, 2], [0, 2]]) #this gives us the same rows and columns as the above line of code.

print(df.loc[1:2, :])

print(df.iloc[0:1, :])
```

output:-

```
John
Sam
   Name  Marks
1  John     60
3  Alex     90
   Name  Marks
1  John     60
3  Alex     90
   Name  Age  Marks
1  John   18     60
2   Sam   20     80
   Name  Age  Marks
1  John   18     60
```

The difference between `.loc` and `.iloc` is that even if we give an integer value to .loc it will search for the row having that integer as its label and not as its position. When using slicing, .loc includes the ending label in the given range whereas .iloc doesn't include the ending position.

We can also use negative positions in `.iloc`, example:- `df.iloc[-1]` gives us the last row of the DataFrame.

---

# Basic filtering in Pandas

We use filtering in pandas when we only need the rows of a DataFrame which satisfy a certain condition.

When we apply a condition on a column like `df["Age"] > 18` we get a Series having the boolean value of the condition for each row. We use this Series (boolean mask) to get the rows for which the condition is True.

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Age": [18, 20, 19], "Marks": [60, 80, 90]}

df = pd.DataFrame(data)

print(df["Age"] > 18)

print(df[df["Age"] > 18]) #this gives us the rows having Age greater than 18.

print(df[df["Name"] == "John"]) #this gives us the rows having Name equals to John.
```

output:-

```
0    False
1     True
2     True
Name: Age, dtype: bool
   Name  Age  Marks
1   Sam   20     80
2  Alex   19     90
   Name  Age  Marks
0  John   18     60
```

For using multiple conditions or reversing a condition in pandas we use `&`, `|` and `~` instead of `and`, `or` and `not` as we are working with a Series of boolean values and not a single boolean value.

```python
#this is the syntax for combining or reversing conditions. We are using <> for getting your input in it and it is not a syntax.

<dataframe>[(<condition>) & (<condition>)] # Strictly only gives us the rows for which both conditions are True.

<dataframe>[(<condition>) | (<condition>)] # gives us the rows for which even one of the conditions is True.

<dataframe>[~(<condition>)] #this reverses the boolean values of the condition.
```

We use `()` around each condition when combining conditions so that the conditions are evaluated before the operators used to combine them.

example:-

```python
import pandas as pd

data = {"Name": ["John", "Sam", "Alex"], "Age": [18, 20, 19], "Marks": [60, 80, 90]}

df = pd.DataFrame(data)

print(df[(df["Age"] > 18) & (df["Marks"] > 80)])

print(df[(df["Age"] > 18) | (df["Marks"] == 60)])

print(df[~(df["Age"] > 18)])

result = df.loc[df["Age"] > 18, ["Name", "Marks"]] #we can also use .loc to get certain columns of the rows satisfying the condition.

print(result)
```

output:-

```
   Name  Age  Marks
2  Alex   19     90
   Name  Age  Marks
0  John   18     60
1   Sam   20     80
2  Alex   19     90
   Name  Age  Marks
0  John   18     60
   Name  Marks
1   Sam     80
2  Alex     90
```

**Note:-** Filtering the rows doesn't change the original DataFrame by itself and the filtered rows retain their original index labels.

---
