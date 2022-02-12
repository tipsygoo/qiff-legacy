class SignalArbitrageUpdate():

  def Buy(signalData, market, price):

    signalData['arbitrage']['buy']['market'] = market
    signalData['arbitrage']['buy']['price'] = price

    return signalData

  def Sell(signalData, market, price):

    signalData['arbitrage']['sell']['market'] = market
    signalData['arbitrage']['sell']['price'] = price

    return signalData

  def Swap(signalData, market, price, side):

    signalData['arbitrage']['swap']['market'] = market
    signalData['arbitrage']['swap']['price'] = price
    signalData['arbitrage']['swap']['side'] = side

    return signalData

  def Margin(signalData, margin):

    signalData['arbitrage']['margin'] = margin

    return signalData


class SignalArbitrageRead():

  def Buy(signalData):

    market = signalData['arbitrage']['buy']['market']
    price = float(signalData['arbitrage']['buy']['price'])

    return market, price

  def BuyMarket(signalData):

    market = signalData['arbitrage']['buy']['market']

    return market

  def BuyPrice(signalData):

    price = float(signalData['arbitrage']['buy']['price'])

    return price

  def Sell(signalData):

    market = signalData['arbitrage']['sell']['market']
    price = float(signalData['arbitrage']['sell']['price'])

    return market, price

  def SellMarket(signalData):

    market = signalData['arbitrage']['sell']['market']

    return market

  def SellPrice(signalData):

    price = float(signalData['arbitrage']['sell']['price'])

    return price

  def Swap(signalData):

    market = signalData['arbitrage']['swap']['market']
    price = float(signalData['arbitrage']['swap']['price'])
    side = signalData['arbitrage']['swap']['side']

    return market, price, side

  def SwapMarket(signalData):

    market = signalData['arbitrage']['swap']['market']

    return market

  def SwapPrice(signalData):

    price = float(signalData['arbitrage']['swap']['price'])

    return price

  def SwapSide(signalData):

    side = signalData['arbitrage']['swap']['side']

    return side

  def Margin(signalData):

    margin = signalData['arbitrage']['margin']

    return margin
