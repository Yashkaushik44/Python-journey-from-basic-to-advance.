import pandas as pd 

data = [[1,4],[2,5],[3,6]]

df = pd.DataFrame(data, index=["row1","row2","row3"],
                  columns=["col1","col2"])

print(df)


'''

The output of this code will be the same as numpy arrays method.
This is not a good practice because in large codebases the data will become messy and unorganized, it will also become slow because the data frame intial construction is slightly slower in lists in comparision to numpy arrays.

      col1  col2
row1     1     4
row2     2     5
row3     3     6

'''
