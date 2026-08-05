import pandas as pd
import numpy as np
import os

def generate_customer_data(n_samples=3900, seed=42):
    np.random.seed(seed)
    
    categories = ['Clothing', 'Footwear', 'Outerwear', 'Accessories']
    items = {
        'Clothing': ['Blouse', 'Sweater', 'Shirt', 'Dress', 'Pants', 'Jeans', 'Hoodie', 'Shorts'],
        'Footwear': ['Sneakers', 'Shoes', 'Boots', 'Sandals'],
        'Outerwear': ['Jacket', 'Coat'],
        'Accessories': ['Handbag', 'Belt', 'Sunglasses', 'Hat', 'Jewelry', 'Backpack', 'Scarf', 'Gloves']
    }
    locations = ['California', 'Texas', 'New York', 'Florida', 'Illinois', 'Pennsylvania', 'Ohio', 'Georgia', 'North Carolina', 'Michigan']
    sizes = ['S', 'M', 'L', 'XL']
    colors = ['Gray', 'Maroon', 'Turquoise', 'White', 'Charcoal', 'Silver', 'Pink', 'Purple', 'Olive', 'Gold', 'Violet', 'Teal', 'Blue', 'Yellow', 'Black', 'Green', 'Red', 'Magenta']
    seasons = ['Winter', 'Spring', 'Summer', 'Fall']
    subscription_statuses = ['Yes', 'No']
    shipping_types = ['Express', 'Free Shipping', 'Standard', 'Next Day Air', '2-Day Shipping', 'Store Pickup']
    payment_methods = ['Credit Card', 'Bank Transfer', 'Cash', 'PayPal', 'Venmo', 'Debit Card']
    frequencies = ['Fortnightly', 'Weekly', 'Bi-Weekly', 'Monthly', 'Every 3 Months', 'Quarterly', 'Annually']
    
    data = []
    for i in range(1, n_samples + 1):
        age = int(np.random.randint(18, 71))
        gender = np.random.choice(['Male', 'Female'], p=[0.68, 0.32]) # dataset distribution
        cat = np.random.choice(categories, p=[0.44, 0.15, 0.16, 0.25])
        item = np.random.choice(items[cat])
        
        base_amt = {'Clothing': 45, 'Footwear': 60, 'Outerwear': 75, 'Accessories': 35}[cat]
        amt = int(np.clip(np.random.normal(base_amt, 20), 20, 100))
        
        loc = np.random.choice(locations)
        sz = np.random.choice(sizes)
        col = np.random.choice(colors)
        season = np.random.choice(seasons)
        rating = round(float(np.random.uniform(2.5, 5.0)), 1)
        
        prev_purchases = int(np.random.randint(1, 51))
        sub_prob = 0.4 if prev_purchases > 25 else 0.2
        sub_status = np.random.choice(subscription_statuses, p=[sub_prob, 1 - sub_prob])
        
        discount = np.random.choice(['Yes', 'No'], p=[0.43, 0.57])
        promo = discount
        ship_type = np.random.choice(shipping_types)
        pay_method = np.random.choice(payment_methods)
        freq = np.random.choice(frequencies)
        
        data.append([
            i, age, gender, item, cat, amt, loc, sz, col, season,
            rating, sub_status, ship_type, discount, promo,
            prev_purchases, pay_method, freq
        ])
        
    columns = [
        'Customer ID', 'Age', 'Gender', 'Item Purchased', 'Category',
        'Purchase Amount (USD)', 'Location', 'Size', 'Color', 'Season',
        'Review Rating', 'Subscription Status', 'Shipping Type',
        'Discount Applied', 'Promo Code Used', 'Previous Purchases',
        'Payment Method', 'Frequency of Purchases'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/shopping_behavior_updated.csv', index=False)
    print(f"Dataset generated successfully with {len(df)} records at data/shopping_behavior_updated.csv")
    return df

if __name__ == '__main__':
    generate_customer_data()
