def filters(sniffData, filter):
    """
    Read exchange filter data from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.
        filter (str): name of the filter to extract.

    Returns
    ----------
        dict
    """
    filters = sniffData['exchange']['filters']

    return filters[filter]
