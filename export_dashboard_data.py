import pandas as pd
import numpy as np
import json
import os
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def export_data():
    df = pd.read_csv('data/shopping_behavior_updated.csv')
    
    # 1. KPIs
    total_revenue = float(df['Purchase Amount (USD)'].sum())
    aov = float(df['Purchase Amount (USD)'].mean())
    sub_rate = float((df['Subscription Status'] == 'Yes').mean() * 100)
    total_customers = len(df)
    
    # 2. Revenue by Category and Gender
    rev_cat_gender = df.groupby(['Category', 'Gender'])['Purchase Amount (USD)'].sum().unstack(fill_value=0).to_dict()
    
    # 3. Category Sales Share
    cat_sales = df.groupby('Category')['Purchase Amount (USD)'].sum().to_dict()
    
    # 4. Payment Method breakdown
    pay_methods = df.groupby('Payment Method')['Purchase Amount (USD)'].sum().to_dict()
    
    # 5. Season breakdown
    season_sales = df.groupby('Season')['Purchase Amount (USD)'].sum().to_dict()

    # 6. K-Means Segmentation
    features = ['Purchase Amount (USD)', 'Previous Purchases', 'Age', 'Review Rating']
    X_km = df[features].copy()
    scaler = StandardScaler()
    X_km_scaled = scaler.fit_transform(X_km)
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    df['Cluster'] = kmeans.fit_predict(X_km_scaled)
    
    cluster_means = df.groupby('Cluster')[features].mean().round(2).to_dict(orient='index')
    cluster_counts = df['Cluster'].value_counts().to_dict()
    for k in cluster_means:
        cluster_means[k]['count'] = cluster_counts[k]
        
    # Sample points for 2D plot (Purchase Amount vs Previous Purchases)
    sample_points = df[['Customer ID', 'Purchase Amount (USD)', 'Previous Purchases', 'Age', 'Cluster', 'Category', 'Subscription Status']].sample(200, random_state=42).to_dict(orient='records')
    
    # 7. Sample Records for Table (top 50)
    table_sample = df.head(50).to_dict(orient='records')

    dashboard_payload = {
        'kpis': {
            'total_revenue': total_revenue,
            'aov': round(aov, 2),
            'sub_rate': round(sub_rate, 1),
            'total_customers': total_customers
        },
        'rev_by_cat_gender': rev_cat_gender,
        'cat_sales': cat_sales,
        'pay_methods': pay_methods,
        'season_sales': season_sales,
        'clusters': cluster_means,
        'cluster_samples': sample_points,
        'table_sample': table_sample
    }
    
    os.makedirs('dashboard', exist_ok=True)
    with open('dashboard/dashboard_data.json', 'w') as f:
        json.dump(dashboard_payload, f, indent=2)
    print("Dashboard payload exported to dashboard/dashboard_data.json")

if __name__ == '__main__':
    export_data()
