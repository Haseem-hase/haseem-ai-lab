
import math
import matplotlib.pyplot as plt

weight = 1.08271624
intercept = -3.1630244

study_hours = list(range(0, 11))
pass_probabilities = []

for hours in study_hours:
    z = weight * hours + intercept

    probability = 1 / (1 + math.exp(-z))

    pass_probabilities.append(probability)

plt.plot(study_hours, pass_probabilities, marker="o")

plt.xlabel("Study Hours")
plt.ylabel("Probability of Pass")
plt.title("Haseem AI Lab - Logistic Regression")

plt.axhline(y=0.5, linestyle="--")

plt.show()
