def filters(sniffData, filters):
    """
    Update exchange filters information

    Parameters
    ----------
        sniffData (dict): sniff information
        filter
    """
    sniffData['exchange']['filters'] = filters

def precisions(sniffData, precisions):
    """
    Update exchange precisions information

    Parameters
    ----------
        sniffData (dict): sniff information
        precisions
    """
    sniffData['exchange']['precisions'] = precisions
