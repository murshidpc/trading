# CSV Viewing Extensions - Quick Guide

## ✅ Installed Extensions

### 1. **Rainbow CSV** (mechatroner.rainbow-csv)

- **Purpose:** Syntax highlighting for CSV columns
- **Features:**
  - Automatically colorizes each CSV column in a different color
  - Makes it easy to track data across rows
  - Shows column count in the status bar
  - No configuration needed - works automatically

**How to use:**

- Open any `.csv` file
- Each column will be displayed in a different color
- Hover over a column header to see column name and position
- Match-case toggle available in the status bar

---

### 2. **Edit CSV Extended** (janisdd.vscode-edit-csv)

- **Purpose:** Full CSV table viewer and editor
- **Features:**
  - View CSV as a formatted table
  - Edit cells directly in table view
  - Add/remove columns and rows
  - Sort by any column
  - Filter rows
  - Auto-adjust column widths

**How to use:**

1. Open a `.csv` file
2. Press `Ctrl+Shift+P` and type: `EditCSV: Edit as Table`
3. Or right-click on the file and select `Edit CSV`
4. Table view opens in a side panel
5. Click any cell to edit
6. Use the toolbar for sort/filter operations

---

### 3. **CSV to Table** (phplasma.csv-to-table)

- **Purpose:** Quick table preview
- **Features:**
  - Displays CSV data in a clean table format
  - Simple and lightweight
  - Good for quick viewing

**How to use:**

1. Open a `.csv` file
2. Press `Ctrl+Shift+P` and type: `CSV to Table: Convert CSV to Table`
3. Or right-click file and select `CSV to Table`

---

## 🚀 Quick Start

### View Summary File

```
File: outputs/summary/orb_summary.csv

Steps:
1. Click on the file in VS Code
2. Columns will be automatically highlighted in different colors (Rainbow CSV)
3. For table view: Right-click → "Edit CSV" or Ctrl+Shift+P → "EditCSV: Edit as Table"
```

### View Trade Files

```
File: outputs/trades/orb_trades_[SYMBOL].csv

Same steps as above - each symbol's trades will display in color-coded columns
```

---

## 📊 Example Views

### **Rainbow CSV View** (Default automatic)

```
Each column is highlighted:
- Column 1: Red
- Column 2: Blue
- Column 3: Green
- etc.

Makes pattern recognition easy!
```

### **Table View** (Edit CSV Extended)

```
┌──────────────────────────────────────────────┐
│ Entry  │ Exit  │ Entry_Time │ Exit_Time │ P&L │
├──────────────────────────────────────────────┤
│ 3100.5 │ 3092.3│ 09:35      │ 10:20     │ -810│
│ 3095.2 │ 3108.7│ 10:45      │ 11:15     │1370 │
│ ...    │ ...   │ ...        │ ...       │ ... │
└──────────────────────────────────────────────┘
```

---

## 💡 Tips & Tricks

### **Rainbow CSV Tips:**

- Hover over any cell to see its column position
- Use `Rainbow CSV: Align columns` (Ctrl+Shift+P) for better readability
- Check the status bar for total column count

### **Edit CSV Tips:**

- **Sort:** Click column header to sort ascending/descending
- **Filter:** Use the filter icon to show only matching rows
- **Edit:** Double-click any cell to edit inline
- **Keyboard:** Tab to move to next cell, Shift+Tab to previous

### **Quick Comparison:**

```
View Type          Use Case
─────────────────────────────────────
Rainbow CSV        Quick viewing, pattern spotting
Edit CSV Table     Detailed analysis, editing, sorting
CSV to Table       Simple table preview
```

---

## 🔧 Configuration (Optional)

### Rainbow CSV Settings:

```json
{
  "rainbow_csv.enable_tooltip": true,
  "rainbow_csv.enable_cache": true,
  "rainbow_csv.max_csv_file_size": 10 // MB
}
```

### Edit CSV Settings:

Settings → Search "Edit CSV" for customization options

---

## ✨ Recommended Workflow

1. **Quick Check:** Open file → see Rainbow CSV colors
2. **Detailed Analysis:** Right-click → "Edit CSV" → Table view with sorting
3. **Export/Edit:** Make changes → Save → Auto-updates with colors

---

## 🎯 Example: Viewing Your Backtest Results

### Check Summary Metrics:

```
Open: outputs/summary/orb_summary.csv
→ See trades, win_rate, net_pnl, profit_factor at a glance
→ Rainbow colors help identify the best performers
```

### Analyze Symbol Trades:

```
Open: outputs/trades/orb_trades_5PAISA.csv
→ Right-click → Edit CSV
→ Table view shows all trades
→ Sort by P&L to see best/worst trades
→ Filter for winning trades only
```

---

## 📱 Keyboard Shortcuts

| Shortcut                        | Extension         | Action           |
| ------------------------------- | ----------------- | ---------------- |
| `Ctrl+Shift+P` + "EditCSV"      | Edit CSV Extended | Open table view  |
| `Ctrl+Shift+P` + "CSV to Table" | CSV to Table      | Convert to table |
| `Ctrl+Shift+P` + "Rainbow"      | Rainbow CSV       | Align columns    |

---

## ❓ Troubleshooting

**"CSV not displaying colors?"**
→ Rainbow CSV automatically activates for .csv files. Check status bar shows "Rainbow CSV" mode.

**"Can't edit table?"**
→ Use Edit CSV Extended (right-click → "Edit CSV")

**"Table won't open?"**
→ Try: Ctrl+Shift+P → "EditCSV: Edit as Table"

---

Enjoy exploring your backtest results! 🚀
