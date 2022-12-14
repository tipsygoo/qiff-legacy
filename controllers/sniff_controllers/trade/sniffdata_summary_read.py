def basefee(sniffData):
    """
    Read base order fee from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['summary']['fees']['base']

def settlementfee(sniffData):
    """
    Read settlement order fee from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['summary']['fees']['settlement']

def investment(sniffData):
    """
    Read trade invested amount from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['summary']['investment']

def returns(sniffData):
    """
    Read trade returned amount from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['summary']['returns']

def profit(sniffData):
    """
    Read trade profit percent from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['summary']['profit']

def duration(sniffData):
    """
    Read trade total duration from summary.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['summary']['duration']
