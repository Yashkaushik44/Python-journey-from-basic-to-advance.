import pandas as pd

df = pd.DataFrame({"First" : ["Yash", "Ansh", "Lakshay", "Rahul"],
                   "Last"  : ["Kaushik", "Kaushik", "Garg", "Desiwal"],
                   "Email" : ["@email.com", "@gmail.com", "@yahoo.com", "@hotmail.com"]}, index= [1,2,3,4])

#def upper_email(email):

    #return email.upper()

#df["Email"] = df["Email"].apply(upper_email) #with apply method we can apply a created function into the data

#print(df)

print(df["Email"].apply(len)) #this gives the number of character in the Email field