# AI Development Workflow Assignment

**Author:** FADHILI ANICETUS

---

## Part 1: Short Answer Questions

### Topic: Customer Churn Prediction

#### 1. Problem Definition

- **Problem Statement:** Predict which telecommunications customers are likely to cancel their subscription (churn) within the next billing cycle.
- **3 Objectives:**
  1.  **Early Detection:** Identify at-risk customers before they leave.
  2.  **Retention Strategy:** target high-risk customers with promotional offers.
  3.  **Insight Generation:** Understand key factors driving dissatisfaction (e.g., pricing vs. network quality).
- **2 Stakeholders:**
  1.  **Marketing Managers:** To design retention campaigns.
  2.  **Customer Success Team:** To prioritize support tickets for high-risk users.
- **1 KPI:**
  - **Churn Rate:** The percentage of customers who stop subscribing within a given month. The goal is to reduce this by 5% over 6 months.

#### 2. Data Collection & Preprocessing

- **2 Data Sources:**
  1.  **Customer Relationship Management (CRM) System:** For demographic data and support ticket history.
  2.  **Billing Database:** For payment history, plan details, and usage statistics.
- **1 Potential Bias:**
  - **Selection Bias:** The dataset might heavily feature customers who call to complain. Passive customers who leave without complaining (silent churners) might be underrepresented, causing the model to miss them.
- **3 Preprocessing Steps:**
  1.  **Imputation:** Fill missing values in "Total Usage" with the median value.
  2.  **Encoding:** Convert categorical variables like "Contract Type" (Month-to-month, One year) into numerical format using One-Hot Encoding.
  3.  **Scaling:** Normalize numerical features (e.g., "Monthly Bill") using Min-Max scaling to ensure they don't dominate the model due to large numbers.

#### 3. Model Development

- **Model Choice:**
  - **Random Forest Classifier:** Chosen because it handles tabular data with mixed data types (numerical and categorical) well and is less prone to overfitting than a single decision tree.
- **Data Splitting:**
  - **Training (70%):** To teach the model patterns.
  - **Validation (15%):** To tune hyperparameters.
  - **Testing (15%):** To evaluate final performance on unseen data.
- **2 Hyperparameters to Tune:**
  1.  **`n_estimators`:** The number of trees in the forest. More trees generally increase accuracy but increase computational cost.
  2.  **`max_depth`:** The maximum depth of the tree. Limiting this prevents the model from memorizing noise in the training data.

#### 4. Evaluation & Deployment

- **2 Evaluation Metrics:**
  1.  **Recall:** Critical because we want to minimize False Negatives (missing a customer who is about to churn).
  2.  **F1-Score:** To maintain a balance between Precision and Recall, ensuring we don't just predict "Churn" for everyone.
- **Concept Drift:**
  - This occurs when the statistical properties of the target variable change over time (e.g., an economic downturn changes why people cancel).
  - **Monitoring:** I would compare the distribution of incoming live data against the training data baseline every month.
- **1 Deployment Challenge:**
  - **Scalability:** If the customer base grows to millions, the inference time must remain low to generate predictions in real-time for the dashboard.

---

## Part 2: Case Study Application (Hospital Readmission)

#### 1. Problem Scope

- **Problem:** Predict patient readmission risk within 30 days of discharge.
- **Objectives:** Reduce hospital costs, improve patient care quality, and allocate resources to high-risk patients efficiently.
- **Stakeholders:** Hospital Administrators (Cost management) and Clinical Staff (Patient care).

#### 2. Data Strategy

- **Data Sources:** Electronic Health Records (EHR) containing lab results, admission history, and patient demographics.
- **2 Ethical Concerns:**
  1.  **Patient Privacy:** Ensuring compliance with HIPAA by anonymizing Personal Identifiable Information (PII).
  2.  **Algorithmic Bias:** If the training data comes mostly from one demographic group, the model may perform poorly for minority groups.
- **Preprocessing Pipeline:**
  1.  Remove duplicate patient records.
  2.  Normalize vital signs (blood pressure, heart rate).
  3.  Create new features (Feature Engineering), such as "Length of Stay" or "Number of Previous Visits."

#### 3. Model Development (Theory)

- **Model Choice:** **Logistic Regression**.
- **Justification:** In healthcare, **interpretability** is often more important than raw accuracy. Doctors need to understand _why_ a patient is flagged as high risk (e.g., specific lab values) to trust the system.
- _(Code implementation for this section is located in the `assignment_code.py` file in this repository)._

#### 4. Deployment

- **Integration Steps:**
  1.  Wrap the model in a REST API (using Flask/FastAPI).
  2.  Connect the API to the hospital's EHR software.
  3.  Set up a dashboard for doctors to view risk scores.
- **Compliance:** Ensure all data transmission is encrypted and access is restricted to authorized medical personnel only (Role-Based Access Control).

#### 5. Optimization

- **Method:** **Regularization (L1/L2).** This penalizes large coefficients in the model, preventing it from becoming too complex and overfitting to the training data.

---

## Part 3: Critical Thinking

#### 1. Ethics & Bias

- **Impact of Bias:** If the training data historically reflects unequal access to care, the model might falsely predict that patients from low-income areas do not need readmission support, leading to worse health outcomes for them.
- **Mitigation Strategy:** Use **Fairness Constraints** during model training to ensure equal false-positive rates across different demographic groups.

#### 2. Trade-offs

- **Interpretability vs. Accuracy:** Deep Neural Networks might offer 2% higher accuracy but are "black boxes." In healthcare, a slightly less accurate Logistic Regression model is often preferred because it allows doctors to validate the medical reasoning behind a prediction.
- **Resource Constraints:** If computational resources are limited, we must avoid heavy models like Transformers or Deep Ensembles. A lightweight model like Decision Trees or Naive Bayes would be chosen for fast training and low-latency inference.

---

## Part 4: Reflection & Workflow Diagram

#### Reflection

- **Most Challenging Part:** Defining the **Data Strategy** was the hardest. Balancing the need for rich features with strict privacy regulations (HIPAA) and ethical considerations required careful thought.
- **Improvement:** With more time, I would implement a **Model Explainability** tool (like SHAP or LIME) to help doctors visualize exactly which features contributed to a specific patient's risk score.

#### Workflow Diagram

Below is the flowchart of the AI Development Lifecycle used in this project:

```mermaid
graph TD
    A[Problem Definition] --> B[Data Collection]
    B --> C[Data Preprocessing]
    C --> D[Model Development]
    D --> E[Evaluation]
    E --> F{Performance OK?}
    F -- No --> C
    F -- Yes --> G[Deployment]
    G --> H[Monitoring & Maintenance]
```
