# code.py
import requests
from rich.console import Console
from rich.table import Table

def fetch_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1,
        "sparkline": "false"
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"⚠ Error fetching data: {e}")
        return None

def display_crypto_table(data):
    console = Console()
    table = Table(title="🚀 Top 10 Cryptocurrencies by Market Cap")

    table.add_column("Rank", justify="right", style="cyan", no_wrap=True)
    table.add_column("Name", style="magenta")
    table.add_column("Symbol", style="yellow")
    table.add_column("Price (USD)", justify="right", style="green")
    table.add_column("Market Cap (USD)", justify="right", style="red")
    table.add_column("24h Change (%)", justify="right", style="blue")

    for coin in data:
        table.add_row(
            str(coin["market_cap_rank"]),
            coin["name"],
            coin["symbol"].upper(),
            f"${coin['current_price']:,}",
            f"${coin['market_cap']:,}",
            f"{coin['price_change_percentage_24h']:.2f}%"
        )

    console.print(table)

if __name__ == "__main__":
    print("Scraping Top 10 Cryptocurrencies...")
    crypto_data = fetch_crypto_data()
    if crypto_data:
        display_crypto_table(crypto_data)
    else:
        print("⚠ Failed to fetch cryptocurrency data.")
