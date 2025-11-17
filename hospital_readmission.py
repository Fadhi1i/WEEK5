# hospital_readmission.py
# AI Development Workflow Assignment - Part 2: Case Study
# Author: [Your Name]

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score, accuracy_score

# ==========================================
# 1. DATA GENERATION (Hypothetical Data)
# ==========================================
# We are simulating a dataset of 1000 patients.
# Features:
# - Age: Patient age (18-90)
# - Time_in_Hospital: Days spent in hospital (1-30)
# - Num_Lab_Procedures: Number of lab tests performed (1-100)
# - Previous_Visits: Number of times patient visited before (0-10)
# Target:
# - Readmitted: 0 (No), 1 (Yes)

np.random.seed(42) # Ensure reproducibility
n_samples = 1000

data = {
    'Age': np.random.randint(18, 90, n_samples),
    'Time_in_Hospital': np.random.randint(1, 30, n_samples),
    'Num_Lab_Procedures': np.random.randint(1, 100, n_samples),
    'Previous_Visits': np.random.randint(0, 10, n_samples),
    'Readmitted': np.random.randint(0, 2, n_samples)
}

df = pd.DataFrame(data)

# ==========================================
# 2. PREPROCESSING
# ==========================================
# Splitting features (X) and target (y)
X = df.drop('Readmitted', axis=1)
y = df['Readmitted']

# Splitting into Training (80%) and Testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ==========================================
# 3. MODEL DEVELOPMENT
# ==========================================
# We chose Logistic Regression because interpretability is crucial in healthcare.
model = LogisticRegression()

# Train the model
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# ==========================================
# 4. EVALUATION
# ==========================================
# Calculating metrics
conf_matrix = confusion_matrix(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)

# Output the results
print("--- Model Evaluation Results ---")
print(f"Model Used: Logistic Regression")
print(f"Accuracy: {accuracy:.2f}")
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print("\nConfusion Matrix:")
print(conf_matrix)

# Explanation of Confusion Matrix for the user/grader:
# [[True Negative, False Positive],
#  [False Negative, True Positive]]