import pandas as pd

from labels import Indi, LBL


class Compute(object):

  def RelativeStrengthIndex(df , n, price):

    delta = df[price].diff()

    dUp, dDown = delta.copy(), delta.copy()

    dUp[dUp < 0] = 0

    dDown[dDown > 0] = 0

    rolUp = dUp.ewm(com = n - 1, adjust=False).mean()

    rolDown = dDown.ewm(com = n - 1, adjust=False).mean().abs()

    rs = rolUp/rolDown 

    return 100.00 - ( 100.00 / (1.00 + rs) ) 

  def MovingAverage(df, n, price, matype):

    if matype == 'simple':

      return df[price].rolling(window = n).mean()

    else:

      return df[price].ewm(span = n, min_periods = n - 1 ).mean()


class Indicator(object):

  def RSI(ns, upperIndicators, isPartial):

    df = ns.df if not upperIndicators else ns.u_df

    df = df.iloc[-Indi.rsin * 10:] if isPartial else df

    ns.rsi = Compute.RelativeStrengthIndex(df, Indi.rsin, Indi.price)

  def MA(ns, lbl, upperIndicators, isPartial):

    if lbl == LBL.emaA:

      df = ns.df if not upperIndicators else ns.u_df

      df = df.iloc[-Indi.emaAn * 6:] if isPartial else df

      ns.emaA = Compute.MovingAverage(df, Indi.emaAn, Indi.price, Indi.matype)  

    elif lbl == LBL.emaB:

      df = ns.df if not upperIndicators else ns.u_df

      df = df.iloc[-Indi.emaBn * 6:] if isPartial else df

      ns.emaB = Compute.MovingAverage(df, Indi.emaBn, Indi.price, Indi.matype) 

    elif lbl == LBL.emaC:

      df = ns.df if not upperIndicators else ns.u_df

      ns.emaC = Compute.MovingAverage(df, Indi.emaCn, Indi.price, Indi.matype)

    elif lbl == LBL.emaD:

      df = ns.df if not upperIndicators else ns.u_df

      ns.emaD = Compute.MovingAverage(df, Indi.emaDn, Indi.price, Indi.matype)

    elif lbl == LBL.emaE:

      df = ns.df if not upperIndicators else ns.u_df

      ns.emaE = Compute.MovingAverage(df, Indi.emaEn, Indi.price, Indi.matype)

    elif lbl == LBL.emaMACD:

      df = ns.df if not upperIndicators else ns.u_df

      df[LBL.macd] = ns.macd

      df = df.iloc[-Indi.emaMACDn * 6:] if isPartial else df

      ns.emaMACD = Compute.MovingAverage(df, Indi.emaMACDn, LBL.macd, Indi.matype)

  def HIST(ns):

    ns.hist = ns.macd - ns.emaMACD

  def MACD(ns, upperIndicators, isPartial):

    tempDf = ns.df if not upperIndicators else ns.u_df

    df = tempDf.iloc[-Indi.nslow * 6:] if isPartial else tempDf

    emaslow = Compute.MovingAverage(df, Indi.nslow, Indi.price, Indi.matype)

    df = tempDf.iloc[-Indi.nfast * 6:] if isPartial else tempDf

    emafast = Compute.MovingAverage(df, Indi.nfast, Indi.price, Indi.matype)

    ns.macd = emafast - emaslow

    Indicator.MA(ns, LBL.emaMACD, upperIndicators, isPartial)

    Indicator.HIST(ns)


class Indicators(object):

  def Assign(ns):

    df = ns.df

    ns.rsi = df[LBL.rsi]
    ns.emaA = df[LBL.emaA]
    ns.emaB = df[LBL.emaB]
    ns.emaC = df[LBL.emaC]
    ns.emaD = df[LBL.emaD]
    ns.emaE = df[LBL.emaE]
    ns.macd = df[LBL.macd]
    ns.emaMACD = df[LBL.emaMACD]
    ns.hist = df[LBL.hist]  

  def Update(ns, upperIndicators = False):

    df = ns.df if not upperIndicators else ns.u_df

    df[LBL.rsi] = ns.rsi
    df[LBL.emaA] = ns.emaA
    df[LBL.emaB] = ns.emaB
    df[LBL.emaC] = ns.emaC
    df[LBL.emaD] = ns.emaD
    df[LBL.emaE] = ns.emaE
    df[LBL.macd] = ns.macd
    df[LBL.emaMACD] = ns.emaMACD
    df[LBL.hist] = ns.hist

    if not upperIndicators:

      ns.df = df

    else:

      ns.u_df = df

  def AssignToLastRow(ns, upperIndicators = False):

    df = ns.df if not upperIndicators else ns.u_df

    index = df.shape[0] - 1

    df.loc[index, (LBL.rsi)] = ns.rsi.iloc[-1]
    df.loc[index, (LBL.emaA)] = ns.emaA.iloc[-1]
    df.loc[index, (LBL.emaB)] = ns.emaB.iloc[-1]
    df.loc[index, (LBL.emaC)] = ns.emaC.iloc[-1]
    df.loc[index, (LBL.emaD)] = ns.emaD.iloc[-1]
    df.loc[index, (LBL.emaE)] = ns.emaE.iloc[-1]
    df.loc[index, (LBL.emaMACD)] = ns.emaMACD.iloc[-1]
    df.loc[index, (LBL.macd)] = ns.macd.iloc[-1]
    df.loc[index, (LBL.hist)] = ns.hist.iloc[-1]

    if not upperIndicators:

      ns.df = df

    else:

      ns.u_df = df


# class Klines(object):

#   def AssignKlDfToNsDf(market, interval, klineDF, ns):

#     df = ns.df

#     df[LBL.symbol]   = market
#     df[LBL.interval] = interval

#     df[LBL.Otime] = klineDF[LBL.Otime]
#     df[LBL.Ctime] = klineDF[LBL.Ctime]
#     df[LBL.opP]   = pd.to_numeric(klineDF[LBL.opP])
#     df[LBL.hgP]   = pd.to_numeric(klineDF[LBL.hgP])
#     df[LBL.lwP]   = pd.to_numeric(klineDF[LBL.lwP])
#     df[LBL.clP]   = pd.to_numeric(klineDF[LBL.clP])
#     df[LBL.baV]   = pd.to_numeric(klineDF[LBL.baV])
#     df[LBL.qaV]   = pd.to_numeric(klineDF[LBL.qaV])
#     df[LBL.NoT]   = pd.to_numeric(klineDF[LBL.NoT])
#     df[LBL.tbV]   = pd.to_numeric(klineDF[LBL.tbV])
#     df[LBL.tqV]   = pd.to_numeric(klineDF[LBL.tqV])

#     ns.df = df

