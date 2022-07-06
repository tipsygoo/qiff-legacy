def highAmplitudeFilter(kl, sellsDf):
    """
    Remove points when amplitude value is greater than amplitude mean

    Args:
        kl (pandas DataFrame): klines information
        sellsDf (pandas DataFrame): sell locations information

    Returns:
        pandas DataFrame
    """
    idxs = sellsDf.index.values
    mask = (kl['TRANGE'].iloc[idxs] < kl['TRANGE'].mean()).values

    return sellsDf[mask]

def belowIndicatorFilter(kl, sellsDf):
    """
    Remove points when Close Price is smaller than indicators values

    Args:
        kl (pandas DataFrame): klines information
        sellsDf (pandas DataFrame): sell locations information

    Returns:
        pandas DataFrame
    """
    idxs = sellsDf.index.values
    mask = ((kl['Close Price'].iloc[idxs] > kl['BBAND UPPER'].iloc[idxs]) & 
            (kl['Close Price'].iloc[idxs] > kl['EMA'].iloc[idxs])).values

    return sellsDf[mask]
