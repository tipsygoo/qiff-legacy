from labels import Indi, LBL

from binance import Binance
from dataframes import Frames

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeUpdate, SniffTradeRead

from csniff import CompactSniff, CompactSniffRead, CompactSniffUpdate

from ktheaders import klinesOriginalHeaders


def countClosed(df, startingIndex):

  options = df.iloc[startingIndex:][LBL.kclose].value_counts().shape[0]

  for i in range(0, options):

    value = df.iloc[startingIndex:][LBL.kclose].value_counts().index[i]

    if value == 1:

      return df.iloc[startingIndex:][LBL.kclose].value_counts()[1]

  return 0

def updater(market, sniffData, currentKls, lastKl):

  logedKls = SniffTradeRead.KlinesClosed(sniffData)

  if int(currentKls) > int(logedKls):

    totalKls = int(currentKls)

    sniffData = SniffTradeUpdate.KlinesClosed(sniffData, int(totalKls))

    Sniff.SaveData(sniffData, market)

  elif int(lastKl) < int(currentKls):

    totalKls = int(logedKls) + 1

    sniffData = SniffTradeUpdate.KlinesClosed(sniffData, int(totalKls))

    Sniff.SaveData(sniffData, market)

  else:

    totalKls = int(logedKls)

  return totalKls


class GetValue(object):

  def Max(rt_df):

    maxVal = rt_df[Indi.price].max()

    return maxVal

  def Min(rt_df):

    minVal = rt_df[Indi.price].min()

    return minVal

  def MaxMin(rt_df):

    maxVal = rt_df[Indi.price].max()

    minVal = rt_df[Indi.price].min()

    return maxVal, minVal


class Klines(object):

  # def CountClosed(df, startingIndex):

  #   options = df.iloc[startingIndex:][LBL.kclose].value_counts().shape[0]

  #   for i in range(0, options):

  #     value = df.iloc[startingIndex:][LBL.kclose].value_counts().index[i]

  #     if value == 1:

  #       return df.iloc[startingIndex:][LBL.kclose].value_counts()[1]

  #   return 0

  def CountClosedFromRTDf(rt_df):

    options = rt_df[LBL.kclose].value_counts().shape[0]

    for i in range(0, options):

      value = rt_df[LBL.kclose].value_counts().index[i]

      if value == 1:

        return rt_df[LBL.kclose].value_counts()[1]

    return 0

  # def Updater(market, sniffData, currentKls, lastKl):

  #   logedKls = SniffTradeRead.KlinesClosed(sniffData)

  #   if int(currentKls) > int(logedKls):

  #     totalKls = int(currentKls)

  #     sniffData = SniffTradeUpdate.KlinesClosed(sniffData, int(totalKls))

  #     Sniff.SaveData(sniffData, market)

  #   elif int(lastKl) < int(currentKls):

  #     totalKls = int(logedKls) + 1

  #     sniffData = SniffTradeUpdate.KlinesClosed(sniffData, int(totalKls))

  #     Sniff.SaveData(sniffData, market)

  #   else:

  #     totalKls = int(logedKls)

  #   return totalKls

  def UpdateCSniff(market, csniff, currentKlines, logedKlines, lastKline):

    if int(currentKlines) > int(logedKlines):

      totalKls = int(currentKlines)

      csniff = CompactSniffUpdate.Klines(csniff, int(totalKls))

      CompactSniff.SaveUpdate(market, csniff)

    elif lastKline < currentKlines:

      totalKls = int(logedKlines) + 1 

      csniff = CompactSniffUpdate.Klines(csniff, int(totalKls))

      CompactSniff.SaveUpdate(market, csniff)

    else:

      totalKls = int(logedKlines)

    return totalKls

  def TotalClosed(market, sniffData, lastKline, df):

    startingIndex = SniffTradeRead.StartingIndex(sniffData)

    # currentKls = Klines.CountClosed(df, startingIndex)
    currentKlines = countClosed(df, startingIndex)

    # totalClosedKl = Klines.Updater(market, sniffData, currentKls, lastKline)
    totalClosedKlines = updater(market, sniffData, currentKlines, lastKline)

    return totalClosedKlines, currentKlines

  def TotalClosedCSniff(market, csniff, lastKline, rt_df):

    currentKlines = Klines.CountClosedFromRTDf(rt_df)

    logedKlines = CompactSniffRead.Klines(csniff)

    totalClosedKlines = Klines.UpdateCSniff(market, csniff, currentKlines, logedKlines, lastKline)

    return totalClosedKlines, currentKlines

  def SaveDf(market, interval):

    if interval != '3m':

      response, submited = Binance.GetKlines(market, interval)

    else:

      response, submited = Binance.GetKlines(market, interval, 600)

    if submited:

      df = Frames.Construct(response, klinesOriginalHeaders)

      path = 'training/csniffers/' + market + '/'

      dfName = 'kl' + interval

      df.to_csv(path + dfName)

      return True

    return False

