import pandas as pd
import numpy as np
import os
import random

def create_dirs_if_not_exists(path):
    if not os.path.exists(path):
        os.makedirs(path)

base_path = r"C:\Users\sohum\.gemini\antigravity\scratch\eSIM_Dashboard_Project\data"
create_dirs_if_not_exists(base_path)

np.random.seed(42)
random.seed(42)

# =========================================================
# 1. Roaming Usage Trends
# =========================================================
years = list(range(2020, 2028))
regions = ['North America', 'Europe', 'Asia-Pacific (APAC)', 'LATAM', 'Middle East & Africa']

trends_data = []

for year in years:
    for region in regions:
        # Simulate COVID dip in 2020-2021, and rocket growth from 2022+ driven by eSIM
        base_trad = 500 if year <= 2021 else 800
        base_esim = 10 if year <= 2021 else (year - 2021) * 350
        
        # Region multipliers
        if region == 'North America':
            mult_t, mult_e = 1.8, 1.9
        elif region == 'Europe':
            mult_t, mult_e = 1.5, 1.7 # High eSIM growth
        elif region == 'Asia-Pacific (APAC)':
            mult_t, mult_e = 1.0, 1.5 + ((year-2021)*0.2) # Fastest growing later on
        else:
            mult_t, mult_e = 0.6, 0.5
            
        trad_roaming = int(base_trad * mult_t * np.random.uniform(0.9, 1.1))
        # eSIM exploding YoY
        esim_roaming = int(base_esim * mult_e * (1.3 ** (year - 2022 if year >=2022 else 0)) * np.random.uniform(0.85, 1.15))
        
        # Slowly taper off traditional
        if year >= 2024:
            trad_roaming = int(trad_roaming * 0.95**(year-2023))
            
        trends_data.append({
            'Year': year,
            'Region': region,
            'Traditional_Roaming_Data_PB': max(10, trad_roaming),
            'eSIM_Roaming_Data_PB': max(2, esim_roaming)
        })

df_trends = pd.DataFrame(trends_data)
df_trends.to_csv(os.path.join(base_path, 'roaming_usage_trends.csv'), index=False)

# =========================================================
# 2. Market Share by Region (2025/2026 Snapshot)
# =========================================================
market_share_data = [
    {'Region': 'North America', 'Total_Market_USD_Millions': 1850, 'eSIM_Penetration_Rate_Pct': 38.5, 'YoY_Growth_Pct': 22.1},
    {'Region': 'Europe', 'Total_Market_USD_Millions': 1650, 'eSIM_Penetration_Rate_Pct': 45.2, 'YoY_Growth_Pct': 28.4}, # Europe huge penetration
    {'Region': 'Asia-Pacific (APAC)', 'Total_Market_USD_Millions': 1200, 'eSIM_Penetration_Rate_Pct': 29.8, 'YoY_Growth_Pct': 41.5}, # Fast growth
    {'Region': 'LATAM', 'Total_Market_USD_Millions': 450, 'eSIM_Penetration_Rate_Pct': 15.4, 'YoY_Growth_Pct': 18.2},
    {'Region': 'Middle East & Africa', 'Total_Market_USD_Millions': 380, 'eSIM_Penetration_Rate_Pct': 12.1, 'YoY_Growth_Pct': 15.6}
]

df_market = pd.DataFrame(market_share_data)
df_market.to_csv(os.path.join(base_path, 'market_share_by_region.csv'), index=False)

# =========================================================
# 3. eSIM Pricing Analysis across Major Providers
# =========================================================
destinations = ['UK', 'France', 'Germany', 'Spain', 'Italy', 'Japan', 'USA']
durations = [7, 10, 15, 30]

providers = ['Holafly', 'Airalo', 'Nomad']
pricing_data = []

for dest in destinations:
    for days in durations:
        for provider in providers:
            # Holafly pricing logic (Unlimited)
            if provider == 'Holafly':
                data_vol = 'Unlimited'
                if days == 7: price = 27
                elif days == 10: price = 34
                elif days == 15: price = 47
                elif days == 30: price = 69
                # Add tiny geographic variance
                if dest in ['Japan', 'USA']: price += 5
                
            # Airalo pricing logic (Fixed, approx 1GB per 2-3 days)
            elif provider == 'Airalo':
                gb = 3 if days == 7 else (5 if days == 10 else (10 if days == 15 else 20))
                data_vol = f'{gb}GB'
                price = gb * np.random.uniform(3.5, 4.5) 
                # slight discount for 30 days
                if days == 30: price = price * 0.8
                
            # Nomad pricing logic (Mixed, usually fixed but attempts to compete)
            elif provider == 'Nomad':
                gb = 5 if days == 7 else (10 if days == 10 else (15 if days == 15 else 30))
                data_vol = f'{gb}GB'
                price = gb * np.random.uniform(2.8, 3.8)
                if dest in ['Japan']: price = price * 0.8 # Nomad highly competitive in Asia

            price = round(price, 2)
            cost_per_day = round(price / days, 2)
            
            pricing_data.append({
                'Provider': provider,
                'Destination_Country': dest,
                'Plan_Type': 'Unlimited' if provider == 'Holafly' else 'Fixed-Data',
                'Duration_Days': days,
                'Data_Allowance': data_vol,
                'Price_USD': price,
                'Cost_Per_Day_USD': cost_per_day
            })

df_pricing = pd.DataFrame(pricing_data)
df_pricing.to_csv(os.path.join(base_path, 'esim_pricing_analysis.csv'), index=False)

# =========================================================
# 4. eSIM Customer Segments
# =========================================================
np.random.seed(101) # new seed
num_customers = 5000

# Traveller types & base config
customer_profiles = {
    'Business Professional': {'dur_mean': 5, 'dur_std': 2, 'data_mean': 15, 'data_std': 5},
    'Leisure Traveler (Short City Break)': {'dur_mean': 6, 'dur_std': 1.5, 'data_mean': 8, 'data_std': 3},
    'Leisure Traveler (Long Holiday)': {'dur_mean': 15, 'dur_std': 4, 'data_mean': 25, 'data_std': 8},
    'Backpacker / Digital Nomad': {'dur_mean': 35, 'dur_std': 15, 'data_mean': 60, 'data_std': 25}
}

types_dist = ['Business Professional']*800 + \
             ['Leisure Traveler (Short City Break)']*1900 + \
             ['Leisure Traveler (Long Holiday)']*1600 + \
             ['Backpacker / Digital Nomad']*700

customer_records = []
for i in range(num_customers):
    c_type = random.choice(types_dist)
    p = customer_profiles[c_type]
    
    duration = max(1, int(np.random.normal(p['dur_mean'], p['dur_std'])))
    data_usage = max(0.5, round(np.random.normal(p['data_mean'], p['data_std']), 1))
    
    # Target destinations primarily Europe (70%), USA (15%), Japan (15%)
    dest = random.choices(
        ['UK', 'France', 'Germany', 'Spain', 'Italy', 'USA', 'Japan'],
        weights=[0.15, 0.15, 0.1, 0.15, 0.15, 0.15, 0.15]
    )[0]
    
    # Acquisition channel
    channel = random.choices(
        ['Organic Search', 'Social Media Influencer', 'Travel Blog Affiliate', 'Direct App Download', 'Paid Ads'],
        weights=[0.3, 0.25, 0.2, 0.15, 0.1]
    )[0]
    
    # Preferred plan type inferred based on usage (Holafly target vs Airalo target)
    pref_plan = 'Unlimited' if data_usage > 15 else 'Fixed-Data'
    
    # Device
    device = random.choices(['iPhone 15/14', 'iPhone 13/12', 'Samsung Galaxy S23/S22', 'Google Pixel', 'Other Android'],
                            weights=[0.4, 0.25, 0.2, 0.1, 0.05])[0]

    customer_records.append({
        'Customer_ID': 10000 + i,
        'Traveller_Type': c_type,
        'Destination_Country': dest,
        'Trip_Duration_Days': duration,
        'Data_Usage_GB': data_usage,
        'Preferred_Plan_Type': pref_plan,
        'Acquisition_Channel': channel,
        'Device_Model': device
    })

df_customers = pd.DataFrame(customer_records)
df_customers.to_csv(os.path.join(base_path, 'esim_customer_segments.csv'), index=False)

print("Data generation complete. 4 datasets successfully generated.")
