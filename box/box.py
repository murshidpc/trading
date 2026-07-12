# import yfinance as yf
# import pandas as pd

# def scan_current_consolidation(symbol, days=15, range_threshold=3.5, overlap_req=0.7):
#     ticker_name = f"{symbol}.NS"
#     print(ticker_name)
#     # 1. Fetch data and handle the MultiIndex issue
#     df = yf.download(ticker_name, period="60d", interval="1d", progress=False, auto_adjust=True)
    
#     if df.empty:
#         return None

#     # Fix: If yfinance returns multi-level columns, flatten them
#     if isinstance(df.columns, pd.MultiIndex):
#         df.columns = df.columns.get_level_values(0)

#     recent = df.tail(days).copy()
    
#     # 2. Calculate the 'Box' Height
#     max_p = float(recent['High'].max())
#     min_p = float(recent['Low'].min())
#     box_height_pct = ((max_p - min_p) / min_p) * 100
    
#     # 3. Calculate Body Intersections
#     median_price = (max_p + min_p) / 2
#     intersect_days = 0
    
#     for i in range(len(recent)):

#         # .iloc[i] ensures we get a single scalar value, not a Series
#         open_p = float(recent['Open'].iloc[i])
#         close_p = float(recent['Close'].iloc[i])
        
#         body_min = min(open_p, close_p)
#         body_max = max(open_p, close_p)
#         print(f"Day {i}: Open={open_p}, Close={close_p}, Body Min={body_min}, Body Max={body_max}, Median={median_price}")
#         if body_min <= median_price <= body_max:
#             intersect_days += 1
            
#     print(f"Total intersecting days: {intersect_days} out of {days}")
#     overlap_rate = intersect_days / days
    
#     return {
#         "Stock": symbol,
#         "Price": round(float(recent['Close'].iloc[-1]), 2),
#         "Box_H%": round(box_height_pct, 2),
#         "Overlap": f"{int(overlap_rate*100)}%",
#         "Status": "RANGE" if (box_height_pct <= range_threshold and overlap_rate >= overlap_req) else "TRENDING"
#     }

# # --- Run the Scanner ---
# watchlist = ["SMARTWORKS"]
# results = [scan_current_consolidation(s) for s in watchlist]
# results = [r for r in results if r is not None]

# print("\n--- Current NSE Consolidation Report (Feb 2026) ---")
# print(pd.DataFrame(results))


# ITERATION 2

# from io import StringIO
# import requests
# import logging


# symbols = []

# url = 'https://www.niftyindices.com/IndexConstituent/ind_niftysmallcap250list.csv'

# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36'
# }
# response = requests.get(url, headers=headers)

# # Check if request was successful
# if response.status_code == 200:
#     csv_data = StringIO(response.text)
#     df = pd.read_csv(csv_data)
#     if not df.empty:
#         symbols = df["Symbol"].tolist()
# else:
#     logging.exception("McapShop: Error while fetching stock list from Nifty Mid Cap universe. Skipping strategy")
#     quit()

# # Function: Calculates price fall% from 20DMA and select top 5 Stocks from that list
# if len(symbols) == 0:
#     logging.exception("McapShop: Error while fetching stock list from Nifty universe. Skipping strategy")
#     quit()
    

# def scan_current_consolidation_backward(symbol, window=7, range_threshold=3.5):
#     ticker_name = f"{symbol}.NS"
#     df = yf.download(ticker_name, period="30d", interval="1d", progress=False, auto_adjust=True)
    
#     if df.empty: return None
#     if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)

#     # Take only the last 'window' days (e.g., last 7 days)
#     recent = df.tail(window).copy()
    
#     # Calculate Box based ONLY on these 7 days
#     max_p = float(recent['High'].max())
#     min_p = float(recent['Low'].min())
#     box_height_pct = ((max_p - min_p) / min_p) * 100
    
#     # Reference Price: Using the most recent Close as our 'Horizontal Line'
#     current_ref_price = float(recent['Close'].iloc[-1])
    
#     intersect_days = 0
#     print(f"\n--- Checking {symbol} (Last {window} Days Backward) ---")
    
#     # Iterate backward from the latest day
#     for i in range(len(recent)-1, -1, -1):
#         open_p = float(recent['Open'].iloc[i])
#         close_p = float(recent['Close'].iloc[i])
#         body_min, body_max = min(open_p, close_p), max(open_p, close_p)
        
#         # Does the current reference price fall within this day's body?
#         is_intersect = body_min <= current_ref_price <= body_max
#         status = "✅ Intersect" if is_intersect else "❌ No Intersect"
#         print(f"Day -{len(recent)-1-i}: Body[{round(body_min,2)} - {round(body_max,2)}] | Ref: {round(current_ref_price,2)} | {status}")
        
#         if is_intersect:
#             intersect_days += 1
            
#     overlap_rate = (intersect_days / window) * 100
    
#     return {
#         "Stock": symbol,
#         "Price": round(current_ref_price, 2),
#         "Box_H%": round(box_height_pct, 2),
#         "Overlap": f"{int(overlap_rate)}%",
#         "Status": "CONSOLIDATING" if (box_height_pct <= range_threshold and overlap_rate >= 60) else "VOLATILE"
#     }

# # Run for SMARTWORKS
# vcp_candidates = []
# for symbol in symbols:
#         result = scan_current_consolidation_backward(symbol, window=7)
#         if (result['Status'] == "CONSOLIDATING"):
#             print(f"Found Consolidating Stock: {symbol}")
#             vcp_candidates.append(symbol)
#         print("\nFinal Result:")
# print(vcp_candidates)


# ITERATION 3 

import yfinance as yf
import pandas as pd
import numpy as np

from io import StringIO
import requests
import logging


symbols = []

# url = 'https://www.niftyindices.com/IndexConstituent/ind_niftysmallcap250list.csv'
url = 'https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36'
}
response = requests.get(url, headers=headers)

# Check if request was successful
if response.status_code == 200:
    csv_data = StringIO(response.text)
    df = pd.read_csv(csv_data)
    if not df.empty:
        symbols = df["SYMBOL"].tolist()
else:
    logging.exception("McapShop: Error while fetching stock list from Nifty Mid Cap universe. Skipping strategy")
    quit()

# def get_consolidation_data(symbol, period=20):
    # Fetch Data
    # df = yf.download(symbol, period="3mo", interval="1d", auto_adjust=True)
    
    # # 1. Calculate Rolling Highs and Lows (SR Levels)
    # df['Period_High'] = df['High'].rolling(window=period).max()
    # df['Period_Low'] = df['Low'].rolling(window=period).min()
    
    # # 2. Calculate ATR (Volatility)
    # high_low = df['High'] - df['Low']
    # high_close = np.abs(df['High'] - df['Close'].shift())
    # low_close = np.abs(df['Low'] - df['Close'].shift())
    # ranges = pd.concat([high_low, high_close, low_close], axis=1)
    # true_range = np.max(ranges, axis=1)
    # df['ATR'] = true_range.rolling(14).mean()
    
    # # 3. Relative SR Range (The "Tightness" Metric)
    # # This matches the logic at [00:21:25]
    # df['SR_Range'] = df['Period_High'] - df['Period_Low']
    # df['Relative_Range'] = df['SR_Range'] / df['ATR']
    
    # # 4. Define Consolidation
    # # A low Relative_Range means price is tight relative to its average volatility
    # df['Is_Consolidating'] = df['Relative_Range'] < 2.5 # Threshold can be adjusted
    
    # return df.tail(10)

# Example for NSE (as requested previously
def scan_vcp(symbol):
    df = yf.download(symbol, period="1y", interval="1d", auto_adjust=True)
    if df.empty:
        return None

    # If yfinance returned MultiIndex columns (occurs sometimes), flatten them
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    if len(df) < 200:
        return None

    # 1. Trend Filter (Blue Green Red) [00:04:02]
    sma50 = df['Close'].rolling(50).mean()
    sma150 = df['Close'].rolling(150).mean()
    sma200 = df['Close'].rolling(200).mean()

    # Extract scalar values (avoid ambiguous Series truth values)
    try:
        current_price = float(df['Close'].iat[-1])
        s50 = float(sma50.iat[-1])
        s150 = float(sma150.iat[-1])
        s200 = float(sma200.iat[-1])
    except Exception:
        return None

    # If any values are NaN, we don't have enough history — skip
    if pd.isna(current_price) or pd.isna(s50) or pd.isna(s150) or pd.isna(s200):
        return None

    # Use explicit scalar comparisons instead of chained comparisons that may
    # create boolean Series and trigger the ambiguous truth ValueError.
    is_trending = (current_price > s50) and (s50 > s150) and (s150 > s200)

    # 2. Volatility Contraction (Last 10 days vs prior) [00:04:30]
    recent_atr = (df['High'] - df['Low']).tail(10).mean()
    prior_atr = (df['High'] - df['Low']).iloc[-30:-10].mean()
    is_contracting = recent_atr < (prior_atr * 0.8) # Volatility dropped by 20%

    # 3. Inside Bar (Mother-Baby Candle) [00:06:09]
    last = df.iloc[-1]
    prev = df.iloc[-2]
    is_inside_bar = (last['High'] <= prev['High']) and (last['Low'] >= prev['Low'])

    # 4. Volume Dry-up [00:08:50]
    avg_vol = df['Volume'].rolling(20).mean()
    is_low_vol = df['Volume'].iloc[-1] < avg_vol.iloc[-1]

    if is_trending and is_contracting and is_low_vol:
        return {
            "Symbol": symbol,
            "Price": round(current_price, 2),
            "Inside_Bar": is_inside_bar,
            "Setup": "VCP Candidate"
        }
    return None

vcp_candidates = []
for symbol in symbols:
        result = scan_vcp(f'{symbol}.NS')
        if result and result['Setup'] == "VCP Candidate":
            print(f"Found VCP Candidate: {symbol}")
            vcp_candidates.append(symbol)
        print("\nFinal Result:")
print(vcp_candidates)
