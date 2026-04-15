from binance.client import Client
import os
from dotenv import load_dotenv

#load environment variables
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

def get_client():
    try:
        client = Client(API_KEY, API_SECRET)

        # Set testnet URL
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        return client
    
    except Exception as e:
        print(f"Error creating client: {e}")
        return None
    
if __name__ == "__main__":
        client = get_client()
        print(client)
    
