import sys
import json
import os
sys.path.append('/opt/.manus/.sandbox-runtime')
from data_api import ApiClient

def save_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

client = ApiClient()

# 1. Deep Dive: NVDA
print("Fetching NVDA data...")
nvda_profile = client.call_api('YahooFinance/get_stock_profile', query={'symbol': 'NVDA'})
nvda_insights = client.call_api('YahooFinance/get_stock_insights', query={'symbol': 'NVDA'})
nvda_chart = client.call_api('YahooFinance/get_stock_chart', query={'symbol': 'NVDA', 'range': '1y', 'interval': '1d'})

save_json(nvda_profile, 'nvda_profile.json')
save_json(nvda_insights, 'nvda_insights.json')
save_json(nvda_chart, 'nvda_chart.json')

# 2. Comparison: AAPL vs MSFT
print("Fetching Comparison data (AAPL vs MSFT)...")
comparison_chart = client.call_api('YahooFinance/get_stock_chart', query={
    'symbol': 'AAPL', 
    'range': '1y', 
    'interval': '1d',
    'comparisons': 'MSFT'
})
save_json(comparison_chart, 'comparison_chart.json')

# 3. Insider Activity: TSLA
print("Fetching TSLA Insider data...")
tsla_holders = client.call_api('YahooFinance/get_stock_holders', query={'symbol': 'TSLA'})
tsla_profile = client.call_api('YahooFinance/get_stock_profile', query={'symbol': 'TSLA'})

save_json(tsla_holders, 'tsla_holders.json')
save_json(tsla_profile, 'tsla_profile.json')

print("All data fetched successfully.")
