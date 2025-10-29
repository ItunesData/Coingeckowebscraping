#coingecko price update webscraping

import requests

def get_solana_price_usd():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "solana",
        "vs_currencies": "usd"
    }

    response = requests.get(url, params=params)
    response.raise_for_status() 

    data = response.json()
    price = data["solana"]["usd"]
    return price

if __name__ == "__main__":
    try:
        price_usd = get_solana_price_usd()
        print(f"Solana price: ${price_usd:.2f} USD")
    except Exception as e:
        print("Error fetching price:", e)

