import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv('/storage/emulated/0/exel files/employee_salary_dataset.csv')

print(df.head())
#print(df.info())

# Missing values check
#print(df.isnull().sum())

# Features and Target
X = df[['Monthly_Salary']]
y = df['Age']

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.9, random_state= 2
    )

print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))

# Model
model = DecisionTreeClassifier()

# Train
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test,predictions)
  
print("accuracy :" ,accuracy)