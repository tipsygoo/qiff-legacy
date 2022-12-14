import talib


def highamp(df):
    """
    Detected a high amplitude event by messuring trange feature. (Anti-pump filter)

    High amplitude event happens when:

        current trange > trange.mean()

    Parameters
    ----------
        df (pandas DataFrame): updated market's klines dataset

    Returns
    ----------
        bool
    """
    trange = talib.TRANGE(df['High Price'], df['Low Price'], df['Close Price'])

    return True if trange.iloc[-1] > trange.mean() else False
