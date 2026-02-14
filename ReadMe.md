# ML Assignment 2

## Problem Statement
To implement, evaluate, and compare multiple machine learning classification models on a real-world dataset and deploy the models using a Streamlit web application.

---

## Dataset Description
The UCI Credit Card Default dataset contains 30,000 records with 23 features related to demographic information, credit data, and payment history of customers.  
The target variable represents whether a customer will default on credit card payment in the next month.

---

## Models Used and Performance Comparison

| Model | Accuracy | AUC | Precision | Recall | F1 | MCC |
|-------|----------|-----|-----------|--------|----|-----|
| Logistic Regression | 0.8098 | 0.7271 | 0.6928 | 0.2353 | 0.3513 | 0.3249 |
| Decision Tree | 0.7218 | 0.6065 | 0.3738 | 0.4014 | 0.3871 | 0.2077 |
| KNN | 0.7953 | 0.6976 | 0.5509 | 0.3503 | 0.4283 | 0.3229 |
| Naive Bayes | 0.7085 | 0.7373 | 0.3984 | 0.6512 | 0.4944 | 0.3241 |
| Random Forest | 0.8150 | 0.7660 | 0.6362 | 0.3610 | 0.4606 | 0.3801 |
| XGBoost | 0.8158 | 0.7710 | 0.6394 | 0.3633 | 0.4633 | 0.3833 |

---

## Observations on Model Performance

| Model | Observation |
|-------|-------------|
| Logistic Regression | Achieved good accuracy but showed low recall, indicating difficulty in identifying defaulters. |
| Decision Tree | Easy to interpret but suffered from lower overall performance due to overfitting. |
| KNN | Provided balanced results but was sensitive to the choice of K and data scaling. |
| Naive Bayes | Showed high recall, making it effective in detecting defaulters, but had lower accuracy. |
| Random Forest | Demonstrated strong performance and good generalization due to ensemble learning. |
| XGBoost | Achieved the best overall performance with the highest AUC and MCC values. |

---

## Streamlit Application Features
- Dataset upload option (CSV file)
- Model selection dropdown
- Display of evaluation metrics
- Interactive visualization of results

---

## Deployment
The application has been deployed on Streamlit Community Cloud and is accessible via the provided live link.

---
