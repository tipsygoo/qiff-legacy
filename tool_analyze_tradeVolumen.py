import sys
from getopt import getopt

import pandas as pd

from binance import Binance

from config.directories.tools import DF_ANALYSIS_PATH


def loadAndFormatDf(fileName):

  try:

    df = pd.read_csv(DF_ANALYSIS_PATH + '/' + fileName).drop('Unnamed: 0', axis=1)

  except Exception as e:

    sys.exit(e)

  df['Start Time'] = pd.to_datetime(df['Start Time'])
  df['Days'] = pd.to_numeric(df['Days'])
  df['Mins'] = pd.to_numeric(df['Mins'])
  df['Buy Price'] = pd.to_numeric(df['Buy Price'])
  df['Invested Amount'] = pd.to_numeric(df['Invested Amount'])
  df['Sell Price'] = pd.to_numeric(df['Sell Price'])
  df['Returned Amount'] = pd.to_numeric(df['Returned Amount'])
  df['End Time'] = pd.to_datetime(df['End Time'])

  return df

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

def getCurrentMarketPrice():

  btcbusd = Binance.PriceTicker('BTCBUSD')[0]['price']
  bnbbtc = Binance.PriceTicker('BNBBTC')[0]['price']
  ethbtc = Binance.PriceTicker('ETHBTC')[0]['price']

  return btcbusd, bnbbtc, ethbtc

def report(BTC, USD):

  print('Profit: USD {:,.2f}'.format(USD[1] - USD[0]))

  print('\nTotal Volume')

  print('BTC {:,.2f} '.format(BTC[0] + BTC[1]), 'USD {:,.2f}'.format(USD[0] + USD[1]))

  print('\nInvested Volume')

  print('BTC {:,.2f} '.format(BTC[0]), 'USD {:,.2f}'.format(USD[0]))

  print('\nReturned Volume')

  print('BTC {:,.2f} '.format(BTC[1]), 'USD {:,.2f}'.format(USD[1]))

def main(fileName):

  df = loadAndFormatDf(fileName)

  agg = aggregation(df)

  BTC, USD = totals(agg)

  report(BTC, USD)


def extractArguments(argv):

  try:

    opts, args = getopt(argv, 'hf:v', ['help','file='])

  except Exception as e:

    sys.exit('[-h | --help][-f <filename> | --file=<filename>]')

  return opts

def evaluateOptions(opts):

  if not opts:

    sys.exit('File name is missing [-f <filename> | --file=<filename>]')

  elif opts[0][0] == '-h' or opts[0][0] == '--help':

    sys.exit('[-h | --help][-f <filename> | --file=<filename>]')

  elif opts[0][0] == '-f' or opts[0][0] == '--file':

    return opts[0][1]

if __name__ == '__main__':

  opts = extractArguments(sys.argv[1:])

  fileName = evaluateOptions(opts)

  main(fileName)

