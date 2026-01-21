import urllib.request
import json
import sys

# --- GLOBAL CURRENCY DATABASE (Top 100+ most famous) ---
CURRENCIES = {
    "TND": "Tunisian Dinar", "MYR": "Malaysian Ringgit", "USD": "US Dollar",
    "EUR": "Euro", "GBP": "British Pound", "JPY": "Japanese Yen",
    "SAR": "Saudi Riyal", "AED": "UAE Dirham", "QAR": "Qatari Rial",
    "CAD": "Canadian Dollar", "AUD": "Australian Dollar", "CHF": "Swiss Franc",
    "CNY": "Chinese Yuan", "KWD": "Kuwaiti Dinar", "BHD": "Bahraini Dinar",
    "OMR": "Omani Rial", "DZD": "Algerian Dinar", "MAD": "Moroccan Dirham",
    "EGP": "Egyptian Pound", "TRY": "Turkish Lira", "INR": "Indian Rupee",
    "BRL": "Brazilian Real", "ZAR": "South African Rand", "RUB": "Russian Ruble",
    "KRW": "South Korean Won", "SGD": "Singapore Dollar", "NZD": "New Zealand Dollar",
    "HKD": "Hong Kong Dollar", "SEK": "Swedish Krona", "NOK": "Norwegian Krone",
    "DKK": "Danish Krone", "MXN": "Mexican Peso", "IDR": "Indonesian Rupiah",
    "THB": "Thai Baht", "VND": "Vietnamese Dong", "PHP": "Philippine Peso"
    # Note: For the full 100, the program will dynamically list 
    # any code you type if it exists in the live API database.
}

def header(title):
    print("\n" + title.center(60, "="))

def get_input(prompt):
    while True:
        try:
            line = input(prompt).strip().upper()
            if not line: continue
            return line
        except EOFError:
            sys.exit()

def fetch_rates():
    """Tries to get real-time rates. If offline, returns None."""
    try:
        # Using a free, no-key-required API endpoint for education
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        with urllib.request.urlopen(url, timeout=5) as response:
            return json.loads(response.read())["rates"]
    except:
        return None

def currency_converter():
    header("Pioneer Global Currency Architect")
    print("Logic: Automated for International Remote Firms & Expat Savings")
    
    # Initialize selections
    from_curr = "MYR"  # Defaulting to your Malaysia destination
    to_curr = "TND"    # Defaulting to your home currency
    
    rates = fetch_rates()
    if rates:
        print(">> Status: Live market rates synced successfully.")
    else:
        print(">> Status: Offline mode. Please provide manual rate.")

    while True:
        header(f"Current Path: {from_curr} → {to_curr}")
        print(f"1. Convert Amount")
        print(f"2. Swap Direction ({to_curr} → {from_curr})")
        print(f"3. Change Currencies")
        print(f"4. Exit")
        
        choice = get_input("Select Option (1-4): ")

        if choice == "1":
            amount = float(input(f"Enter amount in {from_curr}: "))
            if rates and from_curr in rates and to_curr in rates:
                # Calculate using cross-rate (Base USD)
                converted = (amount / rates[from_curr]) * rates[to_curr]
                print(f"\nRESULT: {amount:,.2f} {from_curr} = {converted:,.3f} {to_curr}")
            else:
                manual_rate = float(input(f"Enter manual rate (1 {from_curr} = ? {to_curr}): "))
                print(f"\nRESULT: {amount:,.2f} {from_curr} = {amount * manual_rate:,.3f} {to_curr}")
        
        elif choice == "2":
            from_curr, to_curr = to_curr, from_curr
            print(f"\nDirection Swapped! Now converting {from_curr} to {to_curr}.")
            
        elif choice == "3":
            print("\nFamous Codes: TND, MYR, USD, EUR, GBP, SAR, AED")
            new_from = get_input(f"Enter New 'From' Code (Current {from_curr}): ")
            new_to = get_input(f"Enter New 'To' Code (Current {to_curr}): ")
            from_curr, to_curr = new_from, new_to
            
        elif choice == "4":
            print("Closing Architect Tool. Keep building that liquid wealth!")
            break

if __name__ == "__main__":
    currency_converter()