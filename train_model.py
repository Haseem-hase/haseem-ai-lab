from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Our dataset
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

y = [
    "Fail", "Fail", "Fail", "Pass", "Pass",
    "Pass", "Pass", "Pass", "Pass", "Pass"
]

# 1. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 2. Create the model
model = LogisticRegression()

# 3. Train the model
model.fit(X_train, y_train)

print("Learned weight:", model.coef_)
print("Learned intercept:", model.intercept_)

# 4. Predict the testing data
predictions = model.predict(X_test)

probabilities = model.predict_proba(X_test)

print("Prediction probabilities:", probabilities)
print("Model classes:", model.classes_)

# 5. Compare actual results with predictions
print("Testing features:", X_test)
print("Actual results:", y_test)
print("Predicted results:", predictions)

# 6. Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model accuracy:", accuracy * 100, "%")