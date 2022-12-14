import talib
from multiprocessing import Process

from common.helper import minmaxScaling
from sklearn.preprocessing import minmax_scale, maxabs_scale


def nCPRICE(df, Sff):
    """
    Normalized 'Close Price' with fixed min/max references. 

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    Sff.nCPRICE = minmaxScaling(df['Close Price'].values, df['Low Price'].min(), df['High Price'].max())

def nBBANDS(df, Sff):
    """
    Normalized 'Bollinger Bands' with fixed min/max reference.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    bbup, bbmid, bblow = talib.BBANDS(df['Close Price'].values, timeperiod=50, nbdevup=0.5, nbdevdn=0.5, matype=0)
    Sff.nBBUP = minmaxScaling(bbup,  df['Low Price'].min(), df['High Price'].max())
    Sff.nBBMID = minmaxScaling(bbmid,  df['Low Price'].min(), df['High Price'].max())
    Sff.nBBLOW = minmaxScaling(bblow,  df['Low Price'].min(), df['High Price'].max())

def nRSI(df, Sff):
    """
    Normalized 'Relative Srenght Index' values.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    Sff.nRSI = minmax_scale(talib.RSI(df['Close Price'].values, timeperiod=7))

def nTRANGE(df, Sff):
    """
    Normalized 'Trange' amplitude indicator.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    Sff.nTRANGE = minmax_scale(talib.TRANGE(df['High Price'].values, df['Low Price'].values, df['Close Price'].values))

def nMACD(df, Sff):
    """
    Normalized 'Moving Average Convergece Divergence' momentum indicator.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    macd, macdsignal, macdhist = talib.MACD(df['Close Price'].values, fastperiod=12, slowperiod=26, signalperiod=9)
    Sff.nMACD = maxabs_scale(macd)
    Sff.nMACD_SIGNAL = maxabs_scale(macdsignal)
    # Sff.nMACD_HIST = maxabs_scale(macdhist)

def nMOM(df, Sff):
    """
    Normalized 'Momentum' indicator.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    Sff.nMOM = maxabs_scale(talib.MOM(df['Close Price'].values, timeperiod=20))

def nADOSC(df, Sff):
    """
    Normalized 'Chaikin A/D Oscillator'.

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset
        Sff (NamespaceProxy): sniffer namespace object
    """
    Sff.nADOSC = maxabs_scale(talib.ADOSC(df['High Price'].values, df['Low Price'].values, df['Close Price'].values, df['Quote Asset Volume'].values, fastperiod=10, slowperiod=20))

def compute(klines, Sff):
    """
    Construct base features subprocesses then compute values for updated klines dataset.

    Parameters
    ----------
        klines (pandas DataFrame): updated market's klines
        Sff (NamespaceProxy): sniffer namespace object
    """
    features_p = []
    features_p.append(Process(name='p[features.nCPRICE]', target=nCPRICE, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nBBANDS]', target=nBBANDS, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nRSI]', target=nRSI, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nTRANGE]', target=nTRANGE, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nMACD]', target=nMACD, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nMOM]', target=nMOM, args=[klines, Sff], daemon=True))
    features_p.append(Process(name='p[features.nADOSC]', target=nADOSC, args=[klines, Sff], daemon=True))

    for process in features_p:
        process.start()       
    for process in features_p:
        process.join()

def forecast(Sff):
    """
    Create arrays with data to predict trades and trails according to information used to fit models.

    Parameters
    ----------
        Sff (NamespaceProxy): sniffer namespace object

    Returns:
        (list, list)
    """
    nMOMStd = Sff.nMOM[-96:].std()
    nMOMMean = Sff.nMOM[-96:].mean()
    nMACDTrails = list(Sff.nMACD[-9:])[::-1]

    # Trade
    forecastTrade = [
        Sff.nCPRICE[-1],
        Sff.nBBUP[-1],
        Sff.nBBMID[-1],
        Sff.nBBLOW[-1],
        Sff.nRSI[-1],
        Sff.nMACD_SIGNAL[-1],
        Sff.nTRANGE[-1], 
        Sff.nMOM[-1],
        Sff.nADOSC[-1],
        nMOMStd,
        nMOMMean,
    ]
    forecastTrade += nMACDTrails

    # Trails
    forecastTrail = []
    forecastTrail += list(Sff.nCPRICE[-9:])[::-1]
    forecastTrail += list(Sff.nRSI[-9:])[::-1]
    forecastTrail += nMACDTrails
    forecastTrail += [Sff.nTRANGE[-1], Sff.nMOM[-1], nMOMStd, nMOMMean]

    return ([forecastTrade], [forecastTrail])
