import pandas as pd

#data
name = ["Yash","Rohit","Sakshi"]

age = [18,19,20]

gender = ["Male","Male","Female"]

#data frame using dictionary

df = pd.DataFrame({
    "Name" : name,
    "Age" : age,
    "Gender" : gender
    }, index=[1,2,3])

print(df)

'''
#my reasoning for why I think numpy arrays are better.

This is just a small practice code but when we get to work on bigger data bases, vectorization is more easy in numpy arrays then list, although the difference is minor because both works but I prefer numpy array because they are easy and simple for arthematic calculation or when we need multi dimensional arrays.

#output

     Name  Age  Gender
1    Yash   18    Male
2   Rohit   19    Male
3  Sakshi   20  Female

'''
