from exchange.binance.api.binance_account import BinanceAccount


class Wallet(object):
    """
    Virtual wallet to keep track of available assets.
    """
    def __init__(self, offline=False):
        """
        Initialize wallet by either syncing to exchange or filling with test values.

        Parameters
        ----------
            offline (bool): flag to sync wallet to exchange or use test values. Defaults to False (sync to exchange)
        """
        if not offline: 
            self.__sync()
        else:
            self.__testfill()

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return 'Wallet()'

    def __sync(self):
        """
        Sync virtual wallet with exchange wallet.
        """
        _ , account = BinanceAccount.account()
        try:
            balances = account['balances']
            self.vault = {balance['asset']:float(balance['free']) for balance in balances}
        except Exception as e:
            print(e)

    def __testfill(self):
        """
        Fill wallet with test balances.
        """
        self.vault = {
            'BNB'  : 10,
            'BTC'  : 0.1,
            'ETH'  : 2,
            'USDT' : 1000,
            'BUSD' : 1000,
            'ADA'  : 5000,
            'MATIC': 5000,
            'ETC'  : 10,
            'LTC'  : 20,
            'XLM'  : 1000,
            'DASH' : 5,
            'API3' : 4000,
            'JASMY': 5000,
        }

    def freebalance(self, asset):
        """
        Query free balance for a specific asset.

        Parameters
        ----------
            asset (str): asset name to query.

        Returns
        ----------
            float
        """
        return self.vault.get(asset, 0.0)

    def withdraw(self, asset, amount):
        """
        Remove ammount to asset's balance.

        Parameters
        ----------
            asset (str): asset to remove balance from.
            amount (float): total amount to remove from asset.
        """
        self.vault[asset] -= amount

    def deposit(self, asset, amount):
        """
        Add amount to asset's balance.

        Parameters
        ----------
            asset (str): asset to add balance to.
            amount (float): total amount to add to asset.
        """
        self.vault[asset] += amount
