import pandas as pd

df = pd.read_csv("studentsPerformance.csv")

#print(df) #print the summary of the table

#print(df.shape) #print the count of rows and columns in form of tuple

#df.info() #give the info of all the table

pd.set_option("display.max_columns", 8) #this display all the columns in the table. We need actuall columns no. to use this.
pd.set_option("display.max_rows", 1000) #this display all the rows in the table. We need actuall rows no. to use this.