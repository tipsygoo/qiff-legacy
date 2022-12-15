import talib

from sklearn.preprocessing import maxabs_scale


def nADOSC(df):
    """
    Normalized 'Chaikin A/D Oscillator'.

    Parameters
    ----------
        df (pandas DataFrame): dataset with index component's klines.

    Returns
    ----------
        numpy.ndarray
    """
    volADOSC = maxabs_scale(talib.ADOSC(df['High Price'], df['Low Price'], df['Close Price'], df['Quote Asset Volume'], fastperiod=10, slowperiod=20))

    return volADOSC

def idxEMA(df):
    """
    Compute 'Exponential Moving Average' using normalized-weihted price.

    Parameters
    ----------
        df (pandas DataFrame): dataset with index weighted information.
    """
    df['EMA'] = talib.EMA(df['nwCPRICE'], timeperiod=20)

def idxMACD(df):
    """
    Compute 'Moving Average Convergece Divergence' momentum indicator using normalized-weihted price.

    Parameters
    ----------
        df (pandas DataFrame): dataset with index weighted information.
    """
    df['MACD'], df['MACD SIG'], df['MACD HIST'] = talib.MACD(df['nwCPRICE'], fastperiod=12, slowperiod=26, signalperiod=9)

def idxRSI(df):
    """
    Compute 'Relative Strength Index' using normalized-weihted price.

    Parameters
    ----------
        df (pandas DataFrame): dataset with index weighted information.
    """
    df['RSI'] = talib.RSI(df['nwCPRICE'], timeperiod=14)
