import pandas as pd

df = pd.read_csv("studentsPerformance.csv")

print(df.head()) #it will print the first 5 elements of the file
#you can also specify the amount of elements you want to access,
#example :- df.head(10) will give the first 10 elements of the file. 
#The default value is 5

'''
#output

   gender race/ethnicity parental level of education         lunch test preparation course  math score  reading score  writing score
0  female        group B           bachelor's degree      standard                    none          72             72             74
1  female        group C                some college      standard               completed          69             90             88
2  female        group B             master's degree      standard                    none          90             95             93
3    male        group A          associate's degree  free/reduced                    none          47             57             44
4    male        group C                some college      standard                    none          76             78             75

'''
