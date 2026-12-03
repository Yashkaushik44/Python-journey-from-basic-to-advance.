import pandas as pd 

df = pd.DataFrame({"First" : ["Yash", "Ansh", "Lakshay", "Rahul"],
                   "Last"  : ["Kaushik", "Kaushik", "Garg", "Desiwal"],
                   "Email" : ["@email.com", "@gmail.com", "@yahoo.com", ""]}, index= [1,2,3,4])

#filtr = (df["Last"] == "Kaushik") #the filtr variable contains the condition for filtering

#print(df[filtr]) # this will print the data where the Last name is Kaushik

'''

We can also filter directly without storing the condition in a variable. print(df[df["Last"] == "Kaushik"])

the result will be same.

'''

#filtr = (df["Last"] == "Kaushik") | (df["First"] == "Lakshay") 

#print(df[filtr]) #this will print all the data with the last name Kaushik or first name Lakshay

#filtr = (df["Last"] == "Kaushik")

#print(df[~filtr]) #this will print all those data which doesn't fit **"the condition"**

#email = ["@gmail.com" , "@yahoo.com"]

#filtr = df["Email"].isin(email) #this will fetch all the data where the Email column contains the specifics of email variable

#print(df.loc[filtr, "Email"]) #this will only get the emails of that data

filtr = (df["Email"].str.contains("gmail", na=False)) # this will fetch all the data that contains gmail in their email column
# na=False is specified because if some content in the table does not contain any email id and is empty string, it will be considered na
# so to avoid getting an error due to those empty email columns in the data we use na=False. 
# It is not mandatory but recommended

print(df.loc[filtr])