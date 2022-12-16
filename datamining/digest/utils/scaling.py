from datetime import timedelta


def MinMaxScaling(X, Xmin, Xmax):
    """
    Custom scaling using the same min/max reference price to standarized similar features.
    Used for price values and it's features as SMAs and EMAs.

    Parameters
    ----------
        X (float): Value to normalized
        Xmin (float): Minimum value
        Xmax (float): Maximum value

    Returns
    ----------
        float: normalized value
    """
    nX = (X - Xmin) / (Xmax - Xmin)

    return nX

def priceReference(inPoint, klLowInt, klHighInt):
    """
    Consolidates the lowest and the highest price from the trade point back to 2 days

    Parameters
    ----------
        inPoint (int): Point of interest
        klLowInt (pandas Dataframe): Low indicator value
        klHighInt (pandas Dataframe): High indicator value

    Returns
    ----------
        (float, float): (Lowerst value, Highest value)
    """
    end = klLowInt['Close Time'][inPoint].date()
    delta = klLowInt['Close Time'][inPoint] - timedelta(days=2)
    init = delta.date()

    extendedPrices = klHighInt[(klHighInt['Close Date'] >= init) & (klHighInt['Close Date'] <= end)]

    low = min(klLowInt['Low Price'][:inPoint].min(), extendedPrices['Low Price'].min())
    high = max(klLowInt['High Price'][:inPoint].max(), extendedPrices['High Price'].max())

    return (low, high)
