from account import BinanceWallet

from config.cft.assets import QUOTE_ASSETS
from config.pdt.assets import DVG_QUOTE_ASSETS


class VirtualWallet():

  def __init__(self):

    self.assets = set(a for a in QUOTE_ASSETS + DVG_QUOTE_ASSETS)

    self.balance = dict((asset, 0) for asset in self.assets)

  def sync(self):

    df = BinanceWallet.Balance()

    for asset in self.assets:

      self.balance[asset] = float(df[df['asset'] == asset]['free'].values[0])

  def increase(self, asset, amount):

    self.balance[asset] += amount

    self.balance[asset] = round(self.balance[asset], 8)

  def decrease(self, asset, amount):

    self.balance[asset] -= amount

    self.balance[asset] = round(self.balance[asset], 8)
