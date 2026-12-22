from sklearn.linear_model import LogisticRegression

# 1. Training dataset
# Features: study hours
X = [[1], [2], [3], [4], [5]]

# Labels: exam results
y = ["Fail", "Fail", "Pass", "Pass", "Pass"]

# 2. Create the machine learning model
model = LogisticRegression()

# 3. Train the model
model.fit(X, y)

# 4. Give the model new information
new_student = [[4]]

# 5. Ask the model to make a prediction
prediction = model.predict(new_student)

print("Study hours:", new_student[0][0])
print("Predicted exam result:", prediction[0])