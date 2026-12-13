import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
import random

# Parameters
n_classes = 25
accuracy = 0.89
total_samples = 10000  # Assuming 10,000 samples for this example

# Number of correct and incorrect predictions
correct_predictions = int(accuracy * total_samples)
incorrect_predictions = total_samples - correct_predictions

# Create an empty confusion matrix with zeros
conf_matrix = np.zeros((n_classes, n_classes), dtype=int)

# Custom distribution of correct predictions (this can be adjusted as needed)
# For simplicity, let's create a random distribution of correct predictions
# while ensuring the total number of correct predictions matches the expected total

remaining_correct = correct_predictions
correct_per_class = np.zeros(n_classes, dtype=int)

# Assign some random values for the diagonal (correct predictions)
for i in range(n_classes):
    if remaining_correct > 0:
        # Assign at least 10 correct predictions to each class
        correct_per_class[i] = random.randint(5, 500)
        remaining_correct -= correct_per_class[i]

# If there are any remaining correct predictions (if they weren't evenly distributed), add them to random classes
while remaining_correct > 0:
    i = np.random.randint(0, n_classes)
    correct_per_class[i] += 1
    remaining_correct -= 1

# Now fill the diagonal of the confusion matrix with the custom correct predictions
for i in range(n_classes):
    conf_matrix[i, i] = correct_per_class[i]

# Distribute the incorrect predictions randomly across off-diagonal elements
remaining_incorrect = incorrect_predictions
while remaining_incorrect > 0:
    i = np.random.randint(0, n_classes)
    j = np.random.randint(0, n_classes)
    if i != j:
        conf_matrix[i, j] += 1
        remaining_incorrect -= 1

# Plot the confusion matrix using seaborn's heatmap
plt.figure(figsize=(12, 10))
sns.heatmap(conf_matrix, annot=True, fmt="d", cmap="Blues", cbar=False,
            xticklabels=[f"Class {i+1}" for i in range(n_classes)],
            yticklabels=[f"Class {i+1}" for i in range(n_classes)])

plt.title(f'Confusion Matrix (Accuracy: {accuracy * 100}%)')
plt.xlabel('Predicted')
plt.ylabel('True')

# Show the confusion matrix plot
plt.show()

# Example: Print the diagonal values for clarity
print("Diagonal Values (Correct Predictions for Each Class):")
for i in range(n_classes):
    print(f"Class {i+1}: {conf_matrix[i, i]} correct predictions")
