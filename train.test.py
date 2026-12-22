from sklearn.model_selection import train_test_split

# Dataset: study hours
X = [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]

# Labels: Exam results
y = [
    "Fail", "Fail", "Fail", "Pass", "Pass",
    "Pass", "Pass", "Pass", "Pass", "Pass"
]

# Divide the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training features:", X_train)
print("Testing features:", X_test)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))