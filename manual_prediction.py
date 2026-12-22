import math

weight = 1.08271624
intercept = -3.1630244

hours = 3

# Step 1: Calculate the model score
z = weight * hours + intercept

# Step 2: Convert score to probability
pass_probability = 1 / (1 + math.exp(-z))

# Step 3: Convert probability to percentage
percentage = pass_probability * 100

print("Study hours:", hours)
print("Model score:", z)
print("Pass probability:", pass_probability)
print("Pass probability percentage:", percentage)