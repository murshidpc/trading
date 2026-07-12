from truedata_ws.websocket.TD import TD
import pandas as pd
from datetime import datetime, timedelta

# 1. Setup Credentials
username = 'trial784'
password = 'murshid784'

# 2. Define Parameters
# NIFTY-I is the continuous Nifty Future symbol in TrueData
symbol = 'NIFTY-I' 
start_time = datetime.now() - timedelta(days=1) # Fetch last 1 day

# Initialize TrueData Object
td_obj = TD(username, password)

print(f"Fetching tick data for {symbol}...")

try:
    # 3. Fetch Historical Ticks
    # 'bid_ask=True' is CRITICAL for footprint data
    hist_data = td_obj.get_historic_data(symbol, start_time=start_time, tick_data=True, bid_ask=True)

    if hist_data:
        # Convert to DataFrame
        df = pd.DataFrame(hist_data)
        
        # 4. Identify Aggressor (Footprint Logic)
        # Trade at Ask = Buy Aggression | Trade at Bid = Sell Aggression
        df['type'] = 'Neutral'
        df.loc[df['ltp'] >= df['ask'], 'type'] = 'Buy'
        df.loc[df['ltp'] <= df['bid'], 'type'] = 'Sell'

        # 5. Create 1-Minute Price Levels (Footprint)
        df['time_1m'] = pd.to_datetime(df['timestamp']).dt.floor('1min')
        
        footprint = df.groupby(['time_1m', 'ltp', 'type'])['last_quantity'].sum().unstack(fill_value=0)
        
        # 6. Save to CSV
        footprint.to_csv('nifty_footprint_data.csv')
        print("Success! Data saved to nifty_footprint_data.csv")
        print(footprint.head(10))
    else:
        print("No data received. Check if your trial allows tick history.")

finally:
    td_obj.disconnect()