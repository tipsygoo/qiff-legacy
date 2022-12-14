def basefee(sniffData, comission):
    """
    Update summary's base order fee.

    Parameters
    ----------
        sniffData (dict): sniff information.
        comission (float): total base order comission.
    """
    sniffData['summary']['fees']['base'] = comission

def settlementfee(sniffData, comission):
    """
    Update summary's settlement order fee.

    Parameters
    ----------
        sniffData (dict): sniff information.
        comission (float): total base order comission.
    """
    sniffData['summary']['fees']['settlement'] = comission

def investment(sniffData, investment):
    """
    Update summary's trade invested amount.

    Parameters
    ----------
        sniffData (dict): sniff information.
        investment (float): total trade investment.
    """
    sniffData['summary']['investment'] = investment

def returns(sniffData, _return):
    """
    Update summary's trade returned amount.

    Parameters
    ----------
        sniffData (dict): sniff information.
        _return (float): total trade returned amount.
    """
    sniffData['summary']['returns'] = _return

def profit(sniffData, profit):
    """
    Update summary's trade profit percent.

    Parameters
    ----------
        sniffData (dict): sniff information.
        profit (float): trade profit value.
    """
    sniffData['summary']['profit'] = profit

def duration(sniffData, duration):
    """
    Update summary's trade total duration.

    Parameters
    ----------
        sniffData (dict): sniff information.
        duration (str): total trade duration.
    """
    sniffData['summary']['duration'] = duration
