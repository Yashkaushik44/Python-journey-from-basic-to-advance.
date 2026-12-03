import pandas as pd

df = pd.DataFrame({"Name" : ["Yash", "Ansh", "Lakshay"],
                   "Age" : [18, 19, 18],
                   "Email" : ["@email.com", "@gmail.com", "@yahoo.com"]}, index= [1,2,3])

#print(df.iloc[0]) #uses row number to print a specific row
# you can use df.iloc[0,1] to get only the second element of the first row

#print(df.loc[[1,2], 'Age']) #We use the column name we want to access instead of the giving the index value

print(df.loc[1:2, "Name":"Email"]) #this is slicing method, It will only print out the. In this slicing method, the ending is inclusive