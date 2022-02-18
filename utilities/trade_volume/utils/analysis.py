from binance import Binance


def getCurrentMarketPrice():

  btcbusd = Binance.PriceTicker('BTCBUSD')[0]['price']
  bnbbtc = Binance.PriceTicker('BNBBTC')[0]['price']
  ethbtc = Binance.PriceTicker('ETHBTC')[0]['price']

  return btcbusd, bnbbtc, ethbtc


class Analysis():

  def aggregation(df):

    investedBTC = df[df['Quote Asset'] == 'BTC']['Invested Amount'].sum()
    returnedBTC = df[df['Quote Asset'] == 'BTC']['Returned Amount'].sum()

    investedBNB = df[df['Quote Asset'] == 'BNB']['Invested Amount'].sum()
    returnedBNB = df[df['Quote Asset'] == 'BNB']['Returned Amount'].sum()

    investedETH = df[df['Quote Asset'] == 'ETH']['Invested Amount'].sum()
    returnedETH = df[df['Quote Asset'] == 'ETH']['Returned Amount'].sum()

    investedBUSD = df[df['Quote Asset'] == 'BUSD']['Invested Amount'].sum()
    returnedBUSD = df[df['Quote Asset'] == 'BUSD']['Returned Amount'].sum()

    investedUSDT = df[df['Quote Asset'] == 'USDT']['Invested Amount'].sum()
    returnedUSDT = df[df['Quote Asset'] == 'USDT']['Returned Amount'].sum()

    agg = {
      'BTC' : { 'I' : investedBTC , 'R' : returnedBTC },
      'BNB' : { 'I' : investedBNB , 'R' : returnedBNB },
      'ETH' : { 'I' : investedETH , 'R' : returnedETH },
      'BUSD': { 'I' : investedBUSD, 'R' : returnedBUSD},
      'USDT': { 'I' : investedUSDT, 'R' : returnedUSDT}
    }

    return  agg

  def totals(agg):

    btcbusd, bnbbtc, ethbtc = getCurrentMarketPrice()

    iTotal_BTC = agg['BTC']['I'] + agg['BNB']['I'] * float(bnbbtc) + agg['ETH']['I'] * float(ethbtc) + agg['BUSD']['I'] / float(btcbusd) + agg['USDT']['I'] / float(btcbusd)
    rTotal_BTC = agg['BTC']['R'] + agg['BNB']['R'] * float(bnbbtc) + agg['ETH']['R'] * float(ethbtc) + agg['BUSD']['R'] / float(btcbusd) + agg['USDT']['R'] / float(btcbusd)

    iTotal_USD = iTotal_BTC * float(btcbusd)
    rTotal_USD = rTotal_BTC * float(btcbusd)
    
    return (iTotal_BTC, rTotal_BTC), (iTotal_USD, rTotal_USD)
