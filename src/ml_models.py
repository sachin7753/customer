import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix, accuracy_score

def load_data(filepath='data/shopping_behavior_updated.csv'):
    if not os.path.exists(filepath):
        from data.generate_dataset import generate_customer_data
        return generate_customer_data()
    return pd.read_csv(filepath)

# -------------------------------------------------------------
# 1. Customer Segmentation (K-Means Clustering)
# -------------------------------------------------------------
def run_kmeans_segmentation(df, n_clusters=4):
    print("\n--- Running Customer Segmentation (K-Means) ---")
    features = ['Purchase Amount (USD)', 'Previous Purchases', 'Age', 'Review Rating']
    X = df[features].copy()
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    df['Cluster'] = kmeans.fit_predict(X_scaled)
    
    cluster_summary = df.groupby('Cluster')[features].mean().round(2)
    cluster_counts = df['Cluster'].value_counts()
    cluster_summary['Customer_Count'] = cluster_counts
    
    print("Cluster Summary (Mean Values):")
    print(cluster_summary)
    
    return kmeans, df

# -------------------------------------------------------------
# 2. Subscription Propensity Prediction (Logistic Regression)
# -------------------------------------------------------------
def run_subscription_propensity(df):
    print("\n--- Running Subscription Propensity Prediction (Logistic Regression) ---")
    
    df['Target_Subscription'] = (df['Subscription Status'] == 'Yes').astype(int)
    
    cat_cols = ['Gender', 'Category', 'Discount Applied', 'Frequency of Purchases', 'Payment Method']
    num_cols = ['Age', 'Purchase Amount (USD)', 'Previous Purchases', 'Review Rating']
    
    X = df[cat_cols + num_cols]
    y = df['Target_Subscription']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_cols),
            ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_cols)
        ]
    )
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)
    
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train_proc, y_train)
    
    y_pred = model.predict(X_test_proc)
    y_proba = model.predict_proba(X_test_proc)[:, 1]
    
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_proba):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return model, preprocessor

# -------------------------------------------------------------
# 3. Purchase Propensity / High Spender Modeling (Random Forest)
# -------------------------------------------------------------
def run_purchase_propensity_rf(df):
    print("\n--- Running High-Spender Purchase Propensity (Random Forest) ---")
    
    median_spend = df['Purchase Amount (USD)'].median()
    df['Target_HighSpender'] = (df['Purchase Amount (USD)'] > median_spend).astype(int)
    
    cat_cols = ['Gender', 'Category', 'Season', 'Subscription Status', 'Discount Applied', 'Shipping Type', 'Payment Method']
    num_cols = ['Age', 'Previous Purchases', 'Review Rating']
    
    X = df[cat_cols + num_cols]
    y = df['Target_HighSpender']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_cols),
            ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_cols)
        ]
    )
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)
    
    rf = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
    rf.fit(X_train_proc, y_train)
    
    y_pred = rf.predict(X_test_proc)
    y_proba = rf.predict_proba(X_test_proc)[:, 1]
    
    print(f"Random Forest Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_proba):.4f}")
    
    return rf, preprocessor

if __name__ == '__main__':
    df = load_data()
    run_kmeans_segmentation(df)
    run_subscription_propensity(df)
    run_purchase_propensity_rf(df)
