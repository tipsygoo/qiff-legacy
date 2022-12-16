def keepMaxGainsPerOut(locsDf):
    """
    Keep the 'out' point with max percentage (%) and drop the rest

    Parameters
    ----------
        locsDf (pandas Dataframe): locations information

    Returns
    ----------
        pandas Dataframe
    """
    maxs = locsDf.groupby(['out']).max()['%'].values
    mask = locsDf['%'].isin(maxs)

    locsDf = locsDf[mask].drop_duplicates('out', keep='last').reset_index(drop=True)

    return locsDf

def keepMaxLossPerOut(locsDf):
    """
    Keep the 'out' point with min percentage (%) and drop the rest

    Parameters
    ----------
        locsDf (pandas Dataframe): locations information

    Returns
    ----------
        pandas Dataframe
    """
    maxs = locsDf.groupby(['out']).min()['%'].values
    mask = locsDf['%'].isin(maxs)

    locsDf = locsDf[mask].drop_duplicates('out', keep='last').reset_index(drop=True)

    return locsDf
