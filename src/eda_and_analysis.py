import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

def run_eda(filepath='data/shopping_behavior_updated.csv'):
    if not os.path.exists(filepath):
        from data.generate_dataset import generate_customer_data
        df = generate_customer_data()
    else:
        df = pd.read_csv(filepath)
        
    print("=== Dataset Overview ===")
    print(f"Shape: {df.shape}")
    print(df.info())
    print("\nSummary Statistics:")
    print(df.describe())
    
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    # Insights
    print("\n=== Key Business Insights ===")
    print("Total Revenue (USD):", df['Purchase Amount (USD)'].sum())
    print("Average Order Value (USD):", round(df['Purchase Amount (USD)'].mean(), 2))
    print("Subscription Rate (%):", round((df['Subscription Status'] == 'Yes').mean() * 100, 2))
    
    os.makedirs('reports', exist_ok=True)
    
    # Plot 1: Revenue by Category & Gender
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='Category', y='Purchase Amount (USD)', hue='Gender', estimator=sum, ci=None)
    plt.title('Total Revenue by Category and Gender')
    plt.ylabel('Total Revenue (USD)')
    plt.savefig('reports/revenue_by_category_gender.png', bbox_inches='tight')
    plt.close()
    
    # Plot 2: Purchase Amount by Subscription Status
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='Subscription Status', y='Purchase Amount (USD)', palette='Set2')
    plt.title('Spending Distribution: Subscribers vs Non-Subscribers')
    plt.savefig('reports/spending_by_subscription.png', bbox_inches='tight')
    plt.close()
    
    print("\nEDA completed. Plots saved in reports/ folder.")
    return df

if __name__ == '__main__':
    run_eda()
