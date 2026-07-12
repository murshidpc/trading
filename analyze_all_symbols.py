import sys
import os
sys.path.insert(0, 'orb')
from config import get_config
from strategies import ORBStrategyV3
import pandas as pd
from pathlib import Path

test_date = '2026-03-02'
print('FULL MARKET PRE-SIGNAL FILTER ANALYSIS -', test_date)
print('=' * 100)

# Load symbols
symbols_df = pd.read_csv('orb/nse_symbols_cache.csv')
all_symbols = symbols_df['symbol'].unique().tolist()
all_symbols = [s.strip() for s in all_symbols if isinstance(s, str)]
print('Loaded', len(all_symbols), 'symbols from cache\n')

config = get_config('v3')
config.START_DATE = test_date
config.END_DATE = test_date
config.EMA_PRE_FILTER = False
config.USE_EMA_FILTER = False
config.USE_VOLUME_FILTER = False
config.REQUIRE_OPEN_EQUALS_LOW = False
config.REQUIRE_CLOSE_ABOVE_RANGE = False
config.REQUIRE_EMA_ALIGNMENT = False

strategy = ORBStrategyV3(config)

passed_stocks = []
failed_stocks = []

print('Testing', len(all_symbols), 'stocks...\n')

for idx, symbol in enumerate(all_symbols, 1):
    if idx % 200 == 0:
        print('Progress:', idx, '/', len(all_symbols), '...', flush=True)
    
    try:
        result = strategy.backtest(symbol)
        trades_df = result.get('trades_df', pd.DataFrame())
        num_trades = len(trades_df)
        
        if num_trades > 0:
            pnl = trades_df['pnl'].sum() if 'pnl' in trades_df.columns else 0
            win_rate = (trades_df['pnl'] > 0).sum() / num_trades * 100 if num_trades > 0 else 0
            passed_stocks.append({
                'symbol': symbol, 
                'trades': num_trades, 
                'pnl': pnl, 
                'win_rate': win_rate, 
                'avg_pnl': pnl / num_trades
            })
    except:
        pass

print('\n\nRESULTS SUMMARY')
print('=' * 100)
print('Total Stocks Tested:', len(all_symbols))
print('Passed (signals):', len(passed_stocks), '({:.1f}%)'.format(len(passed_stocks)/len(all_symbols)*100))
print('Failed (no signals):', len(all_symbols)-len(passed_stocks), '({:.1f}%)'.format((1-len(passed_stocks)/len(all_symbols))*100))
print()

if passed_stocks:
    passed_df = pd.DataFrame(passed_stocks)
    passed_df = passed_df.sort_values('pnl', ascending=False)
    
    print('STOCKS PASSING PRE-SIGNAL FILTER ({})'.format(len(passed_stocks)))
    print('=' * 100)
    print('  Symbol          Trades    P&L Rs      Win Rate    Avg P&L')
    print('-' * 70)
    
    for _, row in passed_df.iterrows():
        print('  {:<13} {:<7} {:>10.2f}  {:>7.1f}%   {:>8.2f}'.format(
            row['symbol'], 
            int(row['trades']), 
            row['pnl'], 
            row['win_rate'], 
            row['avg_pnl']
        ))
    
    print('-' * 70)
    total_pnl = passed_df['pnl'].sum()
    total_trades = int(passed_df['trades'].sum())
    avg_trade_pnl = total_pnl / total_trades if total_trades > 0 else 0
    print('  TOTAL           {:<7} {:>10.2f}                {:>8.2f}'.format(
        total_trades, 
        total_pnl, 
        avg_trade_pnl
    ))
    
    # Save results
    output_csv = 'presignal_filtered_{}.csv'.format(test_date.replace('-', ''))
    passed_df.to_csv(output_csv, index=False)
    
    # Save symbols list
    passed_symbols = sorted([s['symbol'] for s in passed_stocks])
    output_txt = 'presignal_symbols_{}.txt'.format(test_date.replace('-', ''))
    with open(output_txt, 'w') as f:
        f.write('\n'.join(passed_symbols))
    
    print('\nSaved {} symbols to {}'.format(len(passed_symbols), output_txt))
    print('Saved detailed results to {}'.format(output_csv))
    
    # Print the list
    print('\n' + '=' * 100)
    print('COMPLETE LIST OF PASSED STOCKS ({})'.format(len(passed_symbols)))
    print('=' * 100)
    for i in range(0, len(passed_symbols), 10):
        print(', '.join(passed_symbols[i:i+10]))
