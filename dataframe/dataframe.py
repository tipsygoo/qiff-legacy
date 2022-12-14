import pandas as pd

from exchange.binance.api.binance import Binance

from dataframe.headers.klines import KLS_HEADERS, KLS_NUMERIC_HEADERS
from dataframe.headers.tickers import TKS_HEADERS, TKS_NUMERIC_HEADERS


def tickers24h():
    """
    Construct tickers dataframe from api data.

    Returns
    ----------
        pandas DataFrame
    """
    status, response = Binance.tickers24h()

    if status != 200:
        return pd.DataFrame(columns=TKS_HEADERS)

    df = pd.DataFrame(response)
    df.columns = TKS_HEADERS

    df[TKS_NUMERIC_HEADERS] = df[TKS_NUMERIC_HEADERS].apply(pd.to_numeric, errors='coerce')

    return df

def klines(market, interval):
    """
    Construct klines dataframe from api data.

    Returns
    ----------
        pandas DataFrame
    """
    status, response = Binance.marketKlines(market, interval)

    if status != 200:
        return pd.DataFrame(columns=KLS_HEADERS)

    df = pd.DataFrame(response, columns=KLS_HEADERS)

    df[KLS_NUMERIC_HEADERS] = df[KLS_NUMERIC_HEADERS].apply(pd.to_numeric, errors='coerce')

    return df
