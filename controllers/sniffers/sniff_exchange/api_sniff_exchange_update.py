def filters(sniffData, filters):
    """
    Update exchange filters information

    Args:
        sniffData (dict): sniff information
        filter

    Returns:
        dict
    """
    sniffData['exchange']['filters'] = filters

    return sniffData

def precision(sniffData, precisions):
    """
    Update exchange precisions information

    Args:
        sniffData (dict): sniff information
        precisions

    Returns:
        dict
    """
    sniffData['exchange']['precisions'] = precisions

    return sniffData
