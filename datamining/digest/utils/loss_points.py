def removeLossUnderIdx(lossDf, idx=100):
    """
    Slice data starting from index value

    Parameters
    ----------
        lossDf (pandas Dataframe): loss locations
        idx (int): initial index to start keeping loss points information

    Returns
    ----------
        pandas Dataframe
    """
    return lossDf[idx+1:]

def filterLossBelowIndicator(kl, lossDf):
    """
    Remove buy loss point when Close Price is greater than Bollinger Band Mid

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        lossDf (pandas Dataframe): loss points information

    Returns
    ----------
        pandas Dataframe
    """
    idxs = lossDf.index.values
    mask = kl['Close Price'].iloc[idxs] < kl['BBAND MID'].iloc[idxs]

    return lossDf[mask]

def filterSellLossAboveIndicator(kl, lossDf):
    """
    Remove sell loss point when Close Price is smaller than Bollinger Band Mid

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        lossDf (pandas Dataframe): loss points information

    Returns
    ----------
        pandas Dataframe
    """
    idxs = lossDf.index.values
    mask = kl['Close Price'].iloc[idxs] > kl['BBAND MID'].iloc[idxs]

    return lossDf[mask]
