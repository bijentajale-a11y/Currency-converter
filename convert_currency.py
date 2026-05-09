import requests

print("===== Currency Converter =====")

from_currency = input("From Currency: ").upper()
to_currency = input("To Currency: ").upper()

amount = float(input("Enter Amount: "))

url = f"https://api.frankfurter.app/latest?from={from_currency}"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

data = response.json()

# print(data)   

if "rates" in data:

    rates = data["rates"]

    if to_currency in rates:

        exchange_rate = rates[to_currency]

        converted_amount = amount * exchange_rate

        print(f"\n{amount} {from_currency} = {converted_amount:.2f} {to_currency}")

    else:
        print("Invalid target currency code.")

else:
    print("Invalid source currency code.")