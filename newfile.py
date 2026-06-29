import pandas as pd

df = pd.read_csv("/storage/emulated/0/exel files/employee_salary_dataset.csv")

print(df.head())



import matplotlib.pyplot as plt
'''plt.scatter(df["Experience_Years"], df["Monthly_Salary"])
plt.title("Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.show()'''

'''import seaborn as sns
import matplotlib.pyplot as plt

sns.histplot(df["Monthly_Salary"], kde=True)
plt.show()'''

'''print(df["Monthly_Salary"].describe())'''
'''import seaborn as sns
import matplotlib.pyplot as plt

sns.histplot(df["Monthly_Salary"], kde=True)
plt.show()'''

'''City_salary = df. groupby("City")["Monthly_Salary"].mean()

City_salary.plot(kind="line")
plt.title("Average Salary by City")
plt.xlabel("City")
plt.ylabel("Average Salary")
plt.show()'''


'''Edu_salary = df. groupby("City")["Monthly_Salary"].mean()

Edu_salary.plot(kind="area")
plt.title("Average Salary by Education_Level")
plt.xlabel("Education_Level")
plt.ylabel("Average Salary")
plt.show()'''