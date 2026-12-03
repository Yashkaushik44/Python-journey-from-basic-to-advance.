import pandas as pd 

df = pd.DataFrame({"First" : ["Yash", "Ansh", "Lakshay", "Rahul"],
                   "Last"  : ["Kaushik", "Kaushik", "Garg", "Desiwal"],
                   "Email" : ["@email.com", "@gmail.com", "@yahoo.com", "@hotmail.com"]}, index= [1,2,3,4])

#print(df.columns) #prints all the columns of the table

#print(df["Last"]) #Gets all the rows of the column named Last

#print(df["Email"].value_counts()) #this counts all the occureance of all the values in the column

#df.loc[4] = ["Dhairya", "Sharma", "@gmail.com"] #this replaces the data of every column with the given data for the index no. 4 

#print(df)

#df.loc[4, ["First", "Last"]] = ["Rahul", "Desiwal"] #this changes only the First and Last column of the data

#print(df)

#df.loc[2, "Email"] = "@yahoo.com" #this changes only the Email column of the data

#print(df)

#df["First"] = df["First"].str.lower() #this converts the data in the First column of 2nd index into lower case

#print(df)

df["First"] = df["First"].str.title()

print(df)