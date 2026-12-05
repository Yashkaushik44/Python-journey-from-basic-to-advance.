import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name" : np.array(["Yash","Rohit","Sakshi"]),
    "Gender" : np.array(["Male","Male","Female"]),
    "Age" : np.array([18,19,20])
    }, index=["1","2","3"])

print(df)

'''
This method is the most cleanest and organized (in my opinion)

#output

     Name  Gender  Age
1    Yash    Male   18
2   Rohit    Male   19
3  Sakshi  Female   20

'''
