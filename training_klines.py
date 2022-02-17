from labels import LBL

from binance import Binance
from dataframes import DataFrame

from ktheaders import klinesOriginalHeaders

from training_csniff import CompactSniff, CompactSniffRead, CompactSniffUpdate

from config.training.directories import ACTIVE_CSNIFF_PATH


def countClosedWithRtDF(rt_df):

  options = rt_df[LBL.kclose].value_counts().shape[0]

  for i in range(0, options):

    value = rt_df[LBL.kclose].value_counts().index[i]

    if value == 1:

      return rt_df[LBL.kclose].value_counts()[1]

  return 0

def updater(market, csniff, currentKlines, logedKlines, lastKline):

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


class TrainingKlines(object):

  def TotalClosedCSniff(market, csniff, lastKline, rt_df):

    logedKlines = CompactSniffRead.Klines(csniff)

    currentKlines = countClosedWithRtDF(rt_df)

    totalClosedKlines = updater(market, csniff, currentKlines, logedKlines, lastKline)

    return totalClosedKlines, currentKlines

  def SaveToDF(market, interval):

    if interval != '3m':

      response, submited = Binance.GetKlines(market, interval)

    else:

      response, submited = Binance.GetKlines(market, interval, 600)

    if submited:

      df = DataFrame.Construct(response, klinesOriginalHeaders)

      path = ACTIVE_CSNIFF_PATH + '/' + market + '/'

      dfName = 'kl' + interval

      df.to_csv(path + dfName)

      return True

    return False

