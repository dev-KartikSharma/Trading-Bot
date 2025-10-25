import logging
import sys
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

logging.basicConfig(
    filename='trading_bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

API_KEY = "w3mloHlY5cYkWRsH2WMT1c6wE6fSDlESENwvhtgHxHF5dDXStp7Wwubfd46jIsko"
API_SECRET = "fV3Ug6zmHWtaLiMRFpqz0eibxBF9SDOq2ZGpCyFW8PCOwVYR036fYHqBuH5EnoJd"

class BasicBot:
    """
    trading bot for futures in binance
    """
    def __init__(self, api_key, api_secret, testnet=True):
        """
        Initializes the bot client.
        """
        try:
            self.client = Client(api_key, api_secret)
            if testnet:
                self.client.FUTURES_URL = 'https://testnet.binancefuture.com'
                logging.info("Client initialized for Futures Testnet.")
                
            # testing connection
            self.client.futures_account()
            logging.info("Successfully connected to Binance Futures API.")
            print("Successfully connected to Binance Futures Testnet.")
            
        except BinanceAPIException as e:
            logging.error(f"API connection error: {e}")
            print(f"Error: Could not connect to Binance API. Check keys and permissions. \nDetails: {e}")
            sys.exit(1)
        except Exception as e:
            logging.error(f"An unexpected error occurred during initialization: {e}")
            print(f"An unexpected error occurred: {e}")
            sys.exit(1)

    def place_market_order(self, symbol, side, quantity):
        """
        place order in stock market
        """
        try:
            logging.info(f"Attempting MARKET {side} order for {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            logging.info(f"API Response: {order}")
            return order
        except BinanceAPIException as e:
            logging.error(f"API Error placing market order: {e}")
            print(f"API Error: {e}")
            return None
        except BinanceOrderException as e:
            logging.error(f"Order Error placing market order: {e}")
            print(f"Order Error: {e}")
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        """
        place limit order on stock
        """
        try:
            logging.info(f"Attempting LIMIT {side} order for {quantity} {symbol} @ {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
            logging.info(f"API Response: {order}")
            return order
        except BinanceAPIException as e:
            logging.error(f"API Error placing limit order: {e}")
            print(f"API Error: {e}")
            return None
        except BinanceOrderException as e:
            logging.error(f"Order Error placing limit order: {e}")
            print(f"Order Error: {e}")
            return None

def get_input_from_user(prompt, what_type):
    while True:
        user_input = input(prompt)
        try:
            value = what_type(user_input)
            return value
        except ValueError:
            print(f"Invalid input. Please enter a valid {what_type.__name__}.")

def main_command_line():
    """
    command line interface for the trading bot
    """
    if API_KEY == "YOUR_TESTNET_API_KEY" or API_SECRET == "YOUR_TESTNET_API_SECRET":
        print("Error: Please update API_KEY and API_SECRET variables with your Binance Testnet credentials.")
        logging.error("Script started with placeholder API keys.")
        sys.exit(1)
        
    trader_bot = BasicBot(api_key=API_KEY, api_secret=API_SECRET, testnet=True)

    while True:
        print("\n--- Simplified Trading Bot CLI ---")
        print("1: Place Market Order")
        print("2: Place Limit Order")
        print("exit: Quit")
        user_choice = input("Enter your choice (1, 2, or 'exit'): ").strip().lower()

        if user_choice == 'exit':
            print("Exiting bot.")
            break
        
        if user_choice not in ['1', '2']:
            print("Invalid choice. Please try again.")
            continue

        symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
        side = ""
        while side not in ['BUY', 'SELL']:
            side = input("Enter side (BUY or SELL): ").strip().upper()
            if side not in ['BUY', 'SELL']:
                print("Invalid side. Must be 'BUY' or 'SELL'.")
        quantity = get_input_from_user("Enter quantity (e.g., 0.001): ", float)
        order_info = None
        if user_choice == '1':
            print(f"Placing MARKET {side} order for {quantity} {symbol}...")
            order_info = trader_bot.place_market_order(symbol, side, quantity)  
        elif user_choice == '2':
            price = get_input_from_user(f"Enter limit price (e.g., 60000.50): ", float)
            print(f"Placing LIMIT {side} order for {quantity} {symbol} @ {price}...")
            order_info = trader_bot.place_limit_order(symbol, side, quantity, price)

        if order_info:
            print("--- Order Succeeded! ---")
            print(f"Order ID: {order_info.get('orderId')}")
            print(f"Symbol: {order_info.get('symbol')}")
            print(f"Side: {order_info.get('side')}")
            print(f"Type: {order_info.get('type')}")
            print(f"Status: {order_info.get('status')}")
            print(f"Quantity: {order_info.get('origQty')}")
            if order_info.get('type') == 'LIMIT':
                print(f"Price: {order_info.get('price')}")
            print("--------------------------")
        else:
            print("--- Order Failed ---")
            print("Check logs ('trading_bot.log') for error details.")
            print("--------------------")

if __name__ == "__main__":
    main_command_line()



