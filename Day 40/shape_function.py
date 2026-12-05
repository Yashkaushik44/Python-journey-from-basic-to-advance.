import pandas as pd

df = pd.read_csv("studentsPerformance.csv")

print(df.shape)

# the shape function shows the rows and columns present in the file in the format of (rows,columns)

#output
#(1000, 8)
