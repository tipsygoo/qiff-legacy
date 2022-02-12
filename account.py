import pandas as pd

from binance import BinanceAccount


class BinanceWallet():

  def Balance():

    response, connFlag = BinanceAccount.Balance()

    if connFlag:

      df = pd.DataFrame(response['balances'])

      return df

    return False, response

  def AssetFreeBalance(asset):

    response, connFlag = BinanceAccount.Balance()

    if connFlag:

      df = pd.DataFrame(response['balances'])

      freeBalance = df[df['asset'] == asset]['free'].values[0]

      return asset, freeBalance

    return False, response

  def AssetLockedBalance(asset):

    response, connFlag = BinanceAccount.Balance()

    if connFlag:

      df = pd.DataFrame(response['balances'])

      lockedBalance = df[df['asset'] == asset]['locked'].values[0]

      return asset, lockedBalance

    return False, response


class BinanceTransactions():

  def OpenOrders():

    openMarkets = []

    response, submitFlag = BinanceAccount.OpenOrders()

    if submitFlag:

      for order in response:

          openMarkets += [order['symbol']]

      return openMarkets, response

    return False, response
