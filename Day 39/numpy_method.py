import pandas as pd #this imports pandas as pd so every time we use pandas we can write pd
import numpy as np  #this imports numpy as np so every time we use numpy we can write np


data = np.array([[1,4],[2,5],[3,6]])   #output[[1 4]
                                       #       [2 5]
                                       #       [3 6]]


df = pd.DataFrame(data, index=["row1","row2","row3"],
                        columns=["col1","col2"])

#the "index=" is providing the index numbers for the table.
#columns= provides the columns for the table 

#the combination of these index, columnns and data put into a table by pandas dataframe function (pd.DataFrame) is known as a dataframe or a organized table structure for data.

#df is a variable made to store that the data frame in it.

#in 2d arrays, data in a data frame can also be defined as the intersection between index and columnns

#NumPy does not assign column names or row labels by default.

print(df) # this will print the table (data frame)  

'''

      col1  col2
row1     1     4
row2     2     5
row3     3     6

This is the output of printing (df).

'''
