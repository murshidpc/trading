"""
Kite Connect Access Token Generator
====================================
This script helps you generate an access token for Kite Connect API.

Steps:
1. Run this script
2. Visit the login URL printed by this script
3. Login with your Zerodha credentials (enable 2FA TOTP)
4. After successful login, you'll be redirected - copy the full redirect URL
5. Enter the redirect URL when prompted
6. Your access token will be generated and saved to .env file
"""

import os
import re
from dotenv import load_dotenv
from kiteconnect import KiteConnect

# Load existing credentials from .env
load_dotenv(".env")

api_key = os.environ.get("KITE_API_KEY", "").strip()
api_secret = os.environ.get("KITE_API_SECRET", "").strip()

if not api_key or not api_secret:
    print("ERROR: KITE_API_KEY and KITE_API_SECRET not found in .env file")
    print("Please add your credentials to .env first")
    exit(1)

print("\n" + "="*70)
print("KITE CONNECT ACCESS TOKEN GENERATOR")
print("="*70)

# Step 1: Initialize KiteConnect and get login URL
kite = KiteConnect(api_key=api_key)
login_url = kite.login_url()

print("\n[Step 1] Opening Kite Connect Login Portal")
print(f"Visit this URL in your browser:\n{login_url}\n")

input("Press ENTER after visiting the URL...")

# Step 2: Get redirect URL
print("\n[Step 2] Getting Request Token")
redirect_url = input(
    "\nAfter successful login, copy the FULL redirect URL from your browser "
    "and paste it here:\n> "
).strip()

# Extract request_token from redirect URL
# Format: https://yourredirecturl?request_token=xxxx&action=login&status=success
try:
    match = re.search(r"request_token=([a-zA-Z0-9]+)", redirect_url)
    if not match:
        print("\nERROR: Could not find request_token in the URL")
        print("Make sure you copied the full redirect URL")
        exit(1)
    
    request_token = match.group(1)
    print(f"\n✓ Request token extracted: {request_token[:10]}...")
    
except Exception as e:
    print(f"\nERROR: Failed to extract request token: {e}")
    exit(1)

# Step 3: Exchange request_token for access_token
print("\n[Step 3] Generating Access Token")
try:
    data = kite.generate_session(request_token, api_secret=api_secret)
    access_token = data["access_token"]
    
    print(f"✓ Access token generated successfully!")
    print(f"✓ Access token: {access_token[:20]}...")
    
except Exception as e:
    print(f"\nERROR: Failed to generate session: {e}")
    print("Make sure your API Key and API Secret are correct")
    exit(1)

# Step 4: Save to .env file
print("\n[Step 4] Saving to .env file")
try:
    with open(".env", "r") as f:
        env_content = f.read()
    
    # Replace the KITE_ACCESS_TOKEN line
    env_content = re.sub(
        r'KITE_ACCESS_TOKEN=.*',
        f'KITE_ACCESS_TOKEN={access_token}',
        env_content
    )
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("✓ Access token saved to .env file")
    
except Exception as e:
    print(f"\nERROR: Failed to save to .env file: {e}")
    print(f"Please manually add this to your .env file:\n")
    print(f"KITE_ACCESS_TOKEN={access_token}\n")
    exit(1)

print("\n" + "="*70)
print("SUCCESS! Kite Connect is now configured and ready to use.")
print("="*70)
print(f"\nYour access token is valid for ~30 days")
print(f"Regenerate after ~30 days or if you see 'Token expired' errors")
print(f"\nYou can now run: python orb/orb-strategy.py\n")
