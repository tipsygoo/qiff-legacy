from labels import Indi, LBL

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeUpdate, SniffTradeRead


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

  def TotalClosed(market, sniffData, lastKline, df):

    startingIndex = SniffTradeRead.StartingIndex(sniffData)

    currentKlines = countClosed(df, startingIndex)

    totalClosedKlines = updater(market, sniffData, currentKlines, lastKline)

    return totalClosedKlines, currentKlines

