import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix

# Load dataset
data = pd.read_csv("titanic.csv")

# Keep required columns
data = data[['Pclass', 'Sex', 'Age', 'Fare', 'Survived']]

# Remove missing values
data = data.dropna()

# Convert text to numbers
data['Sex'] = data['Sex'].map({
    'male': 0,
    'female': 1
})

# Features and target
X = data[['Pclass', 'Sex', 'Age', 'Fare']]
y = data['Survived']

model = GaussianNB()

# -------- 90-10 --------

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.1
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("90-10 Accuracy:",
      model.score(X_test, y_test))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# -------- 70-30 --------

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\n70-30 Accuracy:",
      model.score(X_test, y_test))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))