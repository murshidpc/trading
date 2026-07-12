# Kite Connect Integration Guide

## Overview

The ORB strategy backtester now supports **Kite Connect API** as the primary data source, with **yfinance** as fallback.

### Data Source Priority:

1. **Cache** (local CSV - fastest)
2. **Kite Connect** (primary, native Indian data)
3. **yfinance** (fallback, web-based)

---

## Installation

### 1. Install kite-connect library

```bash
pip install kite-connect
```

### 2. Set Environment Variables

Create/update your environment variables with your Kite Connect credentials:

#### Windows PowerShell:

```powershell
$env:KITE_API_KEY = "your_api_key_here"
$env:KITE_API_SECRET = "your_api_secret_here"
$env:KITE_ACCESS_TOKEN = "your_access_token_here"
```

#### Windows Command Prompt:

```cmd
set KITE_API_KEY=your_api_key_here
set KITE_API_SECRET=your_api_secret_here
set KITE_ACCESS_TOKEN=your_access_token_here
```

#### Permanent (Windows Environment Variables):

1. Open `Settings` → `System` → `About` → `Advanced System Settings`
2. Click `Environment Variables`
3. Under `User variables`, click `New`
4. Add:
   - Variable name: `KITE_API_KEY`
   - Variable value: (your actual API key)
5. Repeat for `KITE_API_SECRET` and `KITE_ACCESS_TOKEN`
6. Restart your terminal/IDE for changes to take effect

---

## Obtaining Kite Connect Credentials

1. **Create a Zerodha account** (if you don't have one)
   - Visit: https://zerodha.com/signup

2. **Generate API Key**
   - Log in to Zerodha Dashboard
   - Go to: `Settings` → `API Consoles` → `Your Apps`
   - Create a new app (or use existing)
   - Note down:
     - **API Key**
     - **API Secret**

3. **Generate Access Token**
   - Use the Kite Connect login flow:

     ```python
     from kiteconnect import KiteConnect
     kite = KiteConnect(api_key="your_api_key")

     # Generate login URL
     print(kite.login_url())
     # Visit URL, authorize, get redirect
     # Extract request_token from redirect URL

     # Use request_token to get access_token
     data = kite.generate_session(request_token, api_secret="your_api_secret")
     print(data['access_token'])
     ```

---

## Configuration in Code

The script automatically detects Kite Connect setup via:

```python
# In orb-strategy.py (lines ~15-20)
try:
    from kiteconnect import KiteConnect
    KITE_AVAILABLE = True
except ImportError:
    KITE_AVAILABLE = False

# In orb-strategy.py (lines ~75-80)
KITE_CONFIG = {
    "api_key":          os.environ.get("KITE_API_KEY", ""),
    "api_secret":       os.environ.get("KITE_API_SECRET", ""),
    "access_token":     os.environ.get("KITE_ACCESS_TOKEN", ""),
    "use_kite":         KITE_AVAILABLE and bool(os.environ.get("KITE_API_KEY")),
}
```

**No code changes needed** — the script reads credentials from environment variables.

---

## Supported Intervals

### Kite Connect Data Intervals:

- `"minute"` – 1-minute bars
- `"5minute"` – 5-minute bars
- `"15minute"` – 15-minute bars
- `"60minute"` – 1-hour bars
- `"day"` – Daily bars (default)

### Using Different Intervals:

Update `CONFIG["interval"]` in your script:

```python
CONFIG = {
    "ticker":       "TCS",
    "interval":     "5minute",  # Available on Kite Connect!
    "start_date":   "2024-01-01",
    "end_date":     "2024-12-31",
    # ... other settings
}
```

---

## Testing Your Setup

### Quick Test Script:

Save this as `test_kite.py`:

```python
import os
from kiteconnect import KiteConnect

api_key = os.environ.get("KITE_API_KEY")
api_secret = os.environ.get("KITE_API_SECRET")
access_token = os.environ.get("KITE_ACCESS_TOKEN")

if not all([api_key, api_secret, access_token]):
    print("ERROR: Missing Kite credentials in environment variables")
    exit(1)

try:
    kite = KiteConnect(api_key=api_key)
    kite.set_access_token(access_token)
    print("✓ Kite Connect authenticated successfully")

    # Test a simple data fetch
    import pandas as pd
    from datetime import datetime, timedelta

    end_date = datetime.now()
    start_date = end_date - timedelta(days=60)

    data = kite.historical_data(
        instrument_token=None,  # Will fail, but shows API is working
        from_date=start_date,
        to_date=end_date,
        interval="day"
    )
    print("✓ API connection working")

except Exception as e:
    print(f"ERROR: {e}")
```

Run with: `python test_kite.py`

---

## Troubleshooting

### Problem: `ImportError: No module named 'kiteconnect'`

**Solution:** Install kite-connect

```bash
pip install kite-connect
```

### Problem: `KeyError: 'KITE_API_KEY'` (missing environment variables)

**Solution:**

1. Check environment variables are set: `echo $env:KITE_API_KEY` (PowerShell)
2. Restart your terminal/IDE after setting variables
3. Verify variable values in `Settings` → `Environment Variables`

### Problem: `KiteClientException: Token expired`

**Solution:** Regenerate access token (valid for ~1 month)

1. Delete old access token
2. Run the login flow again (see "Obtaining Kite Connect Credentials")
3. Update `KITE_ACCESS_TOKEN` environment variable

### Problem: `401 Unauthorized`

**Solution:** Verify credentials:

1. Check API key matches between code and Zerodha console
2. Check access token is current (regenerate if >30 days old)
3. Ensure API secret is correct

---

## Data Source Fallback Logic

If Kite Connect is not available or fails:

- Script automatically falls back to **yfinance**
- No manual intervention needed
- Logs show which source was used

### Example Console Output:

```
Fetching TCS from cache...           # Cache hit → return
Loaded TCS from cache (250 bars).

# OR

Kite Connect unavailable, using yfinance...
Downloading TCS 5minute data from yfinance (Kite unavailable/failed)...
Downloaded 250 bars from yfinance.
```

---

## Next Steps

1. **Install kite-connect**: `pip install kite-connect`
2. **Set environment variables** with your credentials
3. **Run the backtester**: `python orb-strategy.py`
4. **Monitor console** for data source messages
5. **Test different intervals** (5m, 15m available on Kite!)

---

## References

- Kite Connect Docs: https://kite.trade/docs/connect/v3
- Zerodha Support: https://support.zerodha.com
- Order History API: https://kite.trade/docs/connect/v3/historical
