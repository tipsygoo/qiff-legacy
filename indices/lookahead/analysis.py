from indices.sentiment import analysis as sentiment


def downdiverge(index):
    """
    Apply filters then test divergence for down tokens.

    Parameters
    ----------
        index (pandas DataFrame): down-lvgt dataset with features.

    Returns
    ----------
        bool
    """
    cycle, trend = sentiment.sentiment(index)
    hist = sentiment.histAnalysis(index['MACD HIST'].iloc[-1])

    if 40 < index['RSI'].iloc[-1] < 50 and abs(index['MACD HIST'].iloc[-1]) < 0.06:
        if cycle != hist:
            return True
        elif cycle == '+' and trend == 'bottom':
            return True
        elif cycle == '-' and trend == 'top':
            return True

    return False

def updiverge(index):
    """
    Apply filters then test divergence for up tokens.

    Parameters
    ----------
        index (pandas DataFrame): up-lvgt dataset with features.

    Returns
    ----------
        bool
    """
    cycle, trend = sentiment.sentiment(index)
    hist = sentiment.histAnalysis(index['MACD HIST'].iloc[-1])

    if 40 < index['RSI'].iloc[-1] < 60 and 0.02 < abs(index['MACD HIST'].iloc[-1]) < 0.05:
        if cycle != hist:
            return True
        elif cycle == '+' and trend == 'bottom':
            return True
        elif cycle == '-' and trend == 'top':
            return True

    return False

def disruption(index):
    """
    Apply sequence of tests to find a possible comming disruption in the market.

    Parameters
    ----------
        index (dict): datasets for each market type containing important features to find a disruption event.

    Returns
    ----------
        bool
    """
    updisp = False
    dwdisp = False

    if index['prime']['nwVOL ADOSC'].iloc[-72:].std() > 0.09:
        dwdisp = downdiverge(index['down-lvgt'])

        if index['prime']['nwCPRICE'].iloc[-1] > index['prime']['EMA'].iloc[-1]:
            updisp = updiverge(index['up-lvgt'])

    return any([updisp, dwdisp])
