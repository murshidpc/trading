# Output Folder Structure - Organized Format

## 📁 New Directory Layout

```
orb/
├── orb-strategy.py           (Main backtest script)
└── outputs/                  (All output files)
    ├── summary/              ✨ Summary & Logs
    │   ├── orb_summary.csv   (Overall performance metrics for all symbols)
    │   └── missing_data_log.txt (Log of symbols with missing data)
    │
    └── trades/               ✨ Individual Trade Files
        ├── orb_trades_20MICRONS.csv
        ├── orb_trades_21STCENMGM.csv
        ├── orb_trades_360ONE.csv
        ├── orb_trades_3IINFOLTD.csv
        ├── orb_trades_3MINDIA.csv
        ├── orb_trades_3PLAND.csv
        ├── orb_trades_5PAISA.csv
        ├── orb_trades_63MOONS.csv
        ├── orb_trades_A2ZINFRA.csv
        ├── orb_trades_AAATECH.csv
        └── ... (more trade files)
```

---

## ✨ Benefits of This Organization

| Aspect                | Before                    | After                |
| --------------------- | ------------------------- | -------------------- |
| **Files in outputs/** | 1000+ mixed files         | Clean separation     |
| **Finding summary**   | Scroll through many files | `outputs/summary/`   |
| **Finding trades**    | Scroll through many files | `outputs/trades/`    |
| **Quick analysis**    | Hard to navigate          | Organized by purpose |
| **File count**        | Overwhelming              | Easy to navigate     |

---

## 📊 Folder Contents

### Summary Folder (`outputs/summary/`)

- **orb_summary.csv** - Quick overview of all symbols

  ```
  Contains: total_trades, win_rate, net_pnl, profit_factor,
            expectancy, max_drawdown, symbol
  ```

- **missing_data_log.txt** - Troubleshooting information
  ```
  Logs which symbols failed to fetch data and why
  ```

### Trades Folder (`outputs/trades/`)

- **orb*trades*[SYMBOL].csv** - Individual symbol trades
  ```
  One CSV file per symbol with all their trades:
  - Entry price, exit price, P&L
  - Entry time, exit time, duration
  - Exit reason (EOD/STOP/TARGET)
  - Trade direction (LONG/SHORT)
  ```

---

## 🎯 How to Use

### Quick Performance Check:

```powershell
# View overall results
cat outputs/summary/orb_summary.csv
```

### Analyze Specific Symbol:

```powershell
# Get detailed trades for one symbol
cat outputs/trades/orb_trades_TCS.csv
```

### Check for Issues:

```powershell
# See which symbols had data problems
cat outputs/summary/missing_data_log.txt
```

---

## 📈 Example Summary Output

```csv
total_trades,win_rate,net_pnl,profit_factor,expectancy,max_drawdown,symbol
39,43.59,146.25,1.08,3.75,-503.28,20MICRONS
39,58.97,2465.75,2.86,63.22,-297.40,5PAISA
37,43.24,607.13,1.32,16.41,-629.19,A2ZINFRA
```

---

## ✅ Implementation Complete

All output files are now automatically organized into:

- **Summary folder** - For metrics and logs
- **Trades folder** - For individual symbol trade details

No manual reorganization needed! Files are saved to the correct folders automatically.
