"""
Pre-Signal Filter Analysis
===========================
Shows which stocks pass/fail the pre-signal filter
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orb'))

from config import get_config
from strategies import ORBStrategyV3
import pandas as pd
from datetime import datetime

# Test date
today = datetime.now().date()
test_date = today.strftime("%Y-%m-%d")

# Test stocks
test_stocks = ['TCS', 'INFY', 'HCLTECH', 'WIPRO', 'AXISBANK', 'ICICIBANK', 'ADANIENSOL', 'MARUTI']

# Create config
config = get_config("v3")
config.START_DATE = test_date
config.END_DATE = test_date

# Ultra-permissive filters (all disabled)
config.EMA_PRE_FILTER = False
config.USE_EMA_FILTER = False
config.USE_VOLUME_FILTER = False
config.REQUIRE_OPEN_EQUALS_LOW = False
config.REQUIRE_CLOSE_ABOVE_RANGE = False
config.REQUIRE_EMA_ALIGNMENT = False

print("=" * 100)
print(f"PRE-SIGNAL FILTER ANALYSIS - {test_date}")
print("=" * 100)
print(f"\nFilters Configuration:")
print(f"  EMA_PRE_FILTER: {config.EMA_PRE_FILTER}")
print(f"  USE_EMA_FILTER: {config.USE_EMA_FILTER}")
print(f"  USE_VOLUME_FILTER: {config.USE_VOLUME_FILTER}")
print(f"  REQUIRE_OPEN_EQUALS_LOW: {config.REQUIRE_OPEN_EQUALS_LOW}")
print(f"  REQUIRE_CLOSE_ABOVE_RANGE: {config.REQUIRE_CLOSE_ABOVE_RANGE}")
print(f"  REQUIRE_EMA_ALIGNMENT: {config.REQUIRE_EMA_ALIGNMENT}\n")

strategy = ORBStrategyV3(config)

# Test each stock
results = []

for symbol in test_stocks:
    try:
        result = strategy.backtest(symbol)
        
        # Get trades
        trades_df = result.get("trades_df", pd.DataFrame())
        num_trades = len(trades_df)
        
        # Get data info
        daily_bars = result.get("daily_bars", 0)
        intraday_bars = result.get("intraday_bars", 0)
        
        status = "✓ PASS" if num_trades > 0 else "✗ FAIL"
        
        results.append({
            'symbol': symbol,
            'status': status,
            'trades': num_trades,
            'daily_bars': daily_bars,
            'intraday_bars': intraday_bars,
            'has_trades': num_trades > 0
        })
        
    except Exception as e:
        results.append({
            'symbol': symbol,
            'status': '✗ ERROR',
            'trades': -1,
            'daily_bars': 0,
            'intraday_bars': 0,
            'has_trades': False
        })

# Summary
passed = [r for r in results if r['has_trades']]
failed = [r for r in results if not r['has_trades']]

print("=" * 100)
print(f"STOCKS PASSING PRE-SIGNAL FILTER ({len(passed)} / {len(test_stocks)})")
print("=" * 100 + "\n")

if passed:
    print(f"{'Symbol':<15} {'Status':<15} {'Trades':<10} {'Daily Bars':<15} {'Intraday Bars':<15}")
    print("-" * 70)
    for r in passed:
        print(f"{r['symbol']:<15} {r['status']:<15} {r['trades']:<10} {r['daily_bars']:<15} {r['intraday_bars']:<15}")
else:
    print("No stocks passed the pre-signal filter")

print(f"\n{'=' * 100}")
print(f"STOCKS FAILING PRE-SIGNAL FILTER ({len(failed)} / {len(test_stocks)})")
print(f"{'=' * 100}\n")

if failed:
    print(f"{'Symbol':<15} {'Status':<15} {'Trades':<10} {'Daily Bars':<15} {'Intraday Bars':<15}")
    print("-" * 70)
    for r in failed:
        print(f"{r['symbol']:<15} {r['status']:<15} {r['trades']:<10} {r['daily_bars']:<15} {r['intraday_bars']:<15}")
else:
    print("All stocks passed the pre-signal filter")

print(f"\n{'=' * 100}")
print("ANALYSIS")
print(f"{'=' * 100}\n")

print(f"Pass Rate: {len(passed)} / {len(test_stocks)} = {len(passed)/len(test_stocks)*100:.1f}%\n")

# Why stocks failed
print("Stocks that PASSED (generated signals):")
for r in passed:
    print(f"  ✓ {r['symbol']:<15} - {r['trades']} trade(s) generated")

print("\nStocks that FAILED (no signals):")
for r in failed:
    daily = r['daily_bars']
    intra = r['intraday_bars']
    reason = []
    if daily < 2:
        reason.append(f"insufficient daily bars ({daily})")
    if intra < 2:
        reason.append(f"insufficient intraday bars ({intra})")
    if not reason:
        reason.append("ORB pattern not met / no breakout signal")
    
    print(f"  ✗ {r['symbol']:<15} - {', '.join(reason)}")

print("\n" + "=" * 100)
