import pandas as pd

df = pd.read_csv("studentsPerformance.csv")

print(df.tail()) #this will print the last 5 elements of the file
#you can also specify the amount of elements you want to access,
#example :- df.tail(10) will give the last 10 elements of the file. 
#The default value is 5.


'''
#output

     gender race/ethnicity parental level of education         lunch test preparation course  math score  reading score  writing score
995  female        group E             master's degree      standard               completed          88             99             95
996    male        group C                 high school  free/reduced                    none          62             55             55
997  female        group C                 high school  free/reduced               completed          59             71             65
998  female        group D                some college      standard               completed          68             78             77
999  female        group D                some college  free/reduced                    none          77             86             86

'''
