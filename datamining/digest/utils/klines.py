import talib
import pandas as pd

from exchange.binance.timestamp import isostring


def tradepointsIndicators(df):
    """
    Compute indicators needed to find tradepoints (buys, sells and flats)

    Parameters
    ----------
        df (pandas DataFrame): klines dataframe

    Returns
    ----------
        pandas DataFrame
    """
    df['TRANGE'] = talib.TRANGE(df['High Price'], df['Low Price'], df['Close Price'])
    df['EMA'] = talib.EMA(df['Close Price'], timeperiod=100)
    df['BBAND UPPER'], df['BBAND MID'], df['BBAND LOWER'] = talib.BBANDS(df['Close Price'], timeperiod=50, nbdevup=0.5, nbdevdn=0.5, matype=0)

    return df

def classificationIndicators(df):
    """
    Compute indicators used for further classification analysis

    Parameters
    ----------
        df (pandas DataFrame): klines dataframe

    Returns
    ----------
        pandas DataFrame
    """
    df['BBAND UP'], df['BBAND MID'], df['BBAND LOW'] = talib.BBANDS(df['Close Price'], timeperiod=50, nbdevup=0.5, nbdevdn=0.5, matype=0)

    df['RSI7'] = talib.RSI(df['Close Price'], timeperiod=7)
    df['TRANGE'] = talib.TRANGE(df['High Price'], df['Low Price'], df['Close Price'])

    df['MACD'], df['MACD SIGNAL'], df['MACD HIST'] = talib.MACD(df['Close Price'], fastperiod=12, slowperiod=26, signalperiod=9)
    df['ADOSC'] = talib.ADOSC(df['High Price'], df['Low Price'], df['Close Price'], df['Quote Asset Volume'], fastperiod=10, slowperiod=20)
    df['MOM'] = talib.MOM(df['Close Price'], timeperiod=20)

    return df

def classificationPatterns(df):
    """
    Compute patterns used for further classification analysis
    
    Parameters
    ----------
        df (pandas DataFrame): klines dataframe

    Returns
    ----------
        pandas DataFrame
    """
    df['BELTHOLD'] = talib.CDLBELTHOLD(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['CLOSINGMARUBOZU'] = talib.CDLCLOSINGMARUBOZU(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['DOJI'] = talib.CDLDOJI(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['LONGLEGGEDDOJI'] = talib.CDLLONGLEGGEDDOJI(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['MARUBOZU'] = talib.CDLMARUBOZU(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['SHORTLINE'] = talib.CDLSHORTLINE(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])
    df['SPINNINGTOP'] = talib.CDLSPINNINGTOP(df['Open Price'], df['High Price'], df['Low Price'], df['Close Price'])

    return df

def timestampToDatetimeIndex(timestamp):
    """
    Converts timestamp to pandas datetime index

    Parameters
    ----------
        timestamp (pandas Series): Series containing timestamp date information

    Returns
    ----------
        pandas Series
    """
    timeIndex = pd.DatetimeIndex(timestamp.apply(lambda x: isostring(x)))

    return timeIndex
