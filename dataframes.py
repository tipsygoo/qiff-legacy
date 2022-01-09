import numpy as np
import pandas as pd

from text import Text
from labels import LBL

from binance import Binance

from indicators import Indicators

from ktheaders import klinesOriginalHeaders

from klineconversionClass import KlineConvertion


def assignKlineToRow(Kl, df, index):    

  df.loc[index, (LBL.etime)] = Kl['E']

  df.loc[index, (LBL.opP)] = float(Kl['k']['o']) 
  df.loc[index, (LBL.clP)] = float(Kl['k']['c'])
  df.loc[index, (LBL.hgP)] = float(Kl['k']['h']) 
  df.loc[index, (LBL.lwP)] = float(Kl['k']['l'])
  df.loc[index, (LBL.NoT)] = float(Kl['k']['n'])
  df.loc[index, (LBL.baV)] = float(Kl['k']['v'])
  df.loc[index, (LBL.qaV)] = float(Kl['k']['q'])
  df.loc[index, (LBL.tbV)] = float(Kl['k']['V'])
  df.loc[index, (LBL.tqV)] = float(Kl['k']['Q'])

  df.loc[index, (LBL.kOtime)] = Kl['k']['t']
  df.loc[index, (LBL.kCtime)] = Kl['k']['T']
  df.loc[index, (LBL.kclose)] = int(Kl['k']['x'])

  return df

def assignUpperKlineToRow(df, u_df, index):

  u_df.loc[index, (LBL.opP)] = df.iloc[-1][LBL.opP]
  u_df.loc[index, (LBL.clP)] = df.iloc[-1][LBL.clP]
  u_df.loc[index, (LBL.hgP)] = df.iloc[-1][LBL.hgP]
  u_df.loc[index, (LBL.lwP)] = df.iloc[-1][LBL.lwP]
  u_df.loc[index, (LBL.NoT)] = df.iloc[-1][LBL.NoT]
  u_df.loc[index, (LBL.baV)] = df.iloc[-1][LBL.baV]
  u_df.loc[index, (LBL.qaV)] = df.iloc[-1][LBL.qaV]
  u_df.loc[index, (LBL.tbV)] = df.iloc[-1][LBL.tbV]
  u_df.loc[index, (LBL.tqV)] = df.iloc[-1][LBL.tqV]

  u_df.loc[index, (LBL.kOtime)] = df.iloc[-1][LBL.kOtime]
  u_df.loc[index, (LBL.kCtime)] = df.iloc[-1][LBL.Ctime]

  return u_df


class Frames(object):

  def ColumnsToNumeric(df, headers):

    for header in headers:

      df[header] = pd.to_numeric( df[header] , errors = 'coerce' )

    return df

  def Construct(data, originalHeaders, customHeaders = False, numericHeaders = False):

    df = pd.DataFrame(data, columns = originalHeaders)

    if customHeaders:

      df.columns = customHeaders

    if numericHeaders:

      df = Frames.ColumnsToNumeric(df, numericHeaders)

    return df

  def NormPrices(df):

    df[LBL.nmP] = ( df[LBL.lastP] - df[LBL.lwP] ) / ( df[LBL.hgP] - df[LBL.lwP] )

    df = df[np.isnan(df[LBL.nmP]) == False]

    return df


class SniffFrames(object):

  def AssignKlDfToNsDf(df_temp, nsDf):

    nsDf[LBL.etime] = df_temp[LBL.Otime]

    nsDf[LBL.opP] = pd.to_numeric(df_temp[LBL.opP])
    nsDf[LBL.clP] = pd.to_numeric(df_temp[LBL.clP])
    nsDf[LBL.hgP] = pd.to_numeric(df_temp[LBL.hgP])
    nsDf[LBL.lwP] = pd.to_numeric(df_temp[LBL.lwP])
    nsDf[LBL.NoT] = pd.to_numeric(df_temp[LBL.NoT])
    nsDf[LBL.baV] = pd.to_numeric(df_temp[LBL.baV])
    nsDf[LBL.qaV] = pd.to_numeric(df_temp[LBL.qaV])
    nsDf[LBL.tbV] = pd.to_numeric(df_temp[LBL.tbV])
    nsDf[LBL.tqV] = pd.to_numeric(df_temp[LBL.tqV])

    nsDf[LBL.kOtime] = df_temp[LBL.Otime]
    nsDf[LBL.kCtime] = df_temp[LBL.Ctime]
    nsDf[LBL.kclose] = int(True)

    return nsDf

  def ConstructWithKlines(market, interval, nsDf):

    response, connFlag = Binance.GetKlines(market, interval)

    if connFlag:

      klDf = pd.DataFrame(response, columns = klinesOriginalHeaders)

      return SniffFrames.AssignKlDfToNsDf(klDf, nsDf)

    return pd.DataFrame(columns = klinesOriginalHeaders)

  def UpdateKlines(sniff, df, rt_df):

    while sniff.jsonQ.qsize() > 0:

      Kl = sniff.jsonQ.get()

      n = df.shape[0] #; m = n - 1

      m = n - 1 if n > 0 else 0

      # if df.iloc[m][LBL.kclose]:
      if not df.empty and df.iloc[m][LBL.kclose]:

        ##  Add new row to dataframe then add Kline values in Q into the new row
        df.loc[n] = np.nan

        df = assignKlineToRow(Kl, df, n)

      else:

        ##  Overwrite last row with Kline values in Q 
        df = assignKlineToRow(Kl, df, m)

      ##  Update rt_df
      k = rt_df.shape[0]

      rt_df.loc[k] = np.nan

      rt_df = assignKlineToRow(Kl, rt_df, k)

    return df, rt_df

  def UpdateRtDfOnly(sniff, rt_df):

    Kl = sniff.jsonQ.get()

    k = rt_df.shape[0]

    rt_df.loc[k] = np.nan

    rt_df = assignKlineToRow(Kl, rt_df, k)

    return rt_df

  def UpdateUpperKlines(df, u_df):

    n = df.shape[0] - 1
    m = u_df.shape[0] - 1

    if n > m:

      u_df.loc[n] = np.nan

      u_df = assignUpperKlineToRow(df, u_df, n)

      u_df.loc[n, (LBL.kclose)] = int(False)
      u_df.loc[m, (LBL.kclose)] = int(True)

    else: 

      u_df = assignUpperKlineToRow(df, u_df, m)

    return u_df

