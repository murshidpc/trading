"""
ORB Backtest Runner - 5-Minute Data (2 Months)
===============================================
Runs backtest with 5-minute data from yfinance for 2 months
"""

import sys
import os

# Change to orb directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Suppress user input prompts - auto-run
sys.argv = ['orb-strategy.py']

# Set environment to skip cache prompt
os.environ['SKIP_CACHE_PROMPT'] = '1'

# Import and run the backtest
import subprocess
result = subprocess.run(
    [sys.executable, 'orb-strategy.py'],
    cwd=os.path.dirname(os.path.abspath(__file__))
)

sys.exit(result.returncode)
