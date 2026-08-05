# Customer Shopping Behavior Analysis & Machine Learning Extensions

A data analytics and machine learning portfolio project analyzing customer purchasing patterns, loyalty metrics, and subscription behavior using **Python**, **SQL**, **Power BI**, and **Scikit-Learn**.

---

## 📌 Project Overview
Understanding customer purchasing behavior, subscription retention, and spending drivers is critical for modern retail e-commerce. This project analyzes customer transactions to uncover key factors influencing spend amount, purchase frequency, and subscription adoption.

Additionally, this project provides **Machine Learning Extensions**:
1. **Customer Segmentation (K-Means Clustering)** – Groups customers into distinct behavioral personas (e.g., VIP High-Spenders, Occasional Buyers).
2. **Subscription Propensity Modeling (Logistic Regression)** – Predicts likelihood of a customer enrolling in a subscription plan.
3. **High-Spender Purchase Propensity (Random Forest)** – Identifies high-value orders and key revenue drivers.

---

## 📁 Repository Structure

```
customer/
├── data/
│   ├── generate_dataset.py           # Script to generate dataset schema
│   └── shopping_behavior_updated.csv # Raw transactional dataset (3,900 rows)
├── sql/
│   └── customer_behavior_queries.sql # Business analytics SQL queries
├── src/
│   ├── eda_and_analysis.py           # Data cleaning & visualization
│   └── ml_models.py                  # K-Means, Logistic Regression & Random Forest
├── reports/                          # Visual plots & export charts
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

---

## 🛠️ Tech Stack & Tools Used
* **Python 3.x**: `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`
* **SQL**: Aggregate functions, CTEs, Window Functions for customer behavior analytics
* **Power BI**: Interactive dashboards tracking KPIs, Revenue, AOV, Subscription Rates
* **Machine Learning**: K-Means, Logistic Regression, Random Forest Classifier

---

## 📊 Key Analytics & Insights
- **Revenue Drivers**: Clothing and Footwear represent the largest share of total sales revenue.
- **Subscription Behavior**: Subscribers display higher average order values and repeat purchase frequency compared to non-subscribers.
- **Discount & Promo Impact**: Discount usage strongly correlates with initial conversion but requires targeted segmentation to boost long-term subscription retention.

---

## 🤖 Machine Learning Extensions

### 1. Customer Segmentation (K-Means)
- Features: `Purchase Amount (USD)`, `Previous Purchases`, `Age`, `Review Rating`
- Identifies 4 distinct customer clusters: High-Value Loyalists, Frequent Moderate Spenders, New Low-Frequency Shoppers, At-Risk Customers.

### 2. Subscription Propensity Prediction (Logistic Regression)
- Predicts binary outcome: `Subscription Status (Yes/No)`
- Evaluated with Accuracy, Precision, Recall, and ROC-AUC score.

### 3. High-Spender Purchase Propensity (Random Forest)
- Predicts high-spending orders above median threshold.
- Generates Feature Importance rankings for business decision making.

---

## 🚀 How to Run the Project

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/Customer-Shopping-Behavior-Analysis.git
   cd Customer-Shopping-Behavior-Analysis
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate Dataset & Run EDA**:
   ```bash
   python data/generate_dataset.py
   python src/eda_and_analysis.py
   ```

4. **Run Machine Learning Extensions**:
   ```bash
   python src/ml_models.py
   ```
