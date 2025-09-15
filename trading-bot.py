import logging
import sys
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(filename='bot.log', level=logging.INFO)
logging.info('This is a log message')

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.logger = self.setup_logger()
        if testnet:
            self.client = Client(api_key, api_secret, testnet=True)
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        else:
            self.client = Client(api_key, api_secret)

    def setup_logger(self):
        logger = logging.getLogger('BasicBot')
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        return logger

    def place_order(self, symbol, side, type_, quantity, price=None):
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': type_,
                'quantity': quantity
            }
            if type_.upper() == 'LIMIT' and price:
                params['price'] = price
                params['timeInForce'] = 'GTC'
            self.logger.info(f"Placing order: {params}")
            response = self.client.futures_create_order(**params)
            self.logger.info(f"Order response: {response}")
            return response
        except (BinanceAPIException, BinanceOrderException) as e:
            self.logger.error(f"Order failed: {str(e)}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None

def main():
    # api_key = input('Enter API Key: ')
    # api_secret = input('Enter API Secret: ')
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")
    bot = BasicBot(api_key, api_secret)

    while True:
        try:
            symbol = input('Symbol (e.g. BTCUSDT): ').upper()
            side = input('Side (BUY/SELL): ').upper()
            type_ = input('Order Type (MARKET/LIMIT): ').upper()
            quantity = float(input('Quantity: '))
            price = None
            if type_ == 'LIMIT':
                price = float(input('Limit Price: '))
            resp = bot.place_order(symbol, side, type_, quantity, price=price)
            print(f"Order Details: {resp if resp else 'Order Failed'}")
        except KeyboardInterrupt:
            print('Exiting.')
            break
        except Exception as err:
            print(f"Error: {err}")
            continue

if __name__ == "__main__":
    main()
