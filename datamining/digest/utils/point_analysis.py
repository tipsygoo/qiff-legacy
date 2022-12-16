import numpy as np

from config.datamining.digest import BUY_MARGIN, TRAIL_STOP_MARGIN, BUY_MAX_WAIT, TRAIL_FACTOR
from config.datamining.digest import SELL_MARGIN, SELL_STOP_MARGIN, SELL_MAX_WAIT
from config.datamining.digest import FLAT_MARGINS, FLAT_MIN_DURATION


def isBuy(df, n, expire, buyMargin, buyStop, buyWait):
    """
    Inspect klines dataset to extract gains and losses and termine if n is a buy point with the specific parameters

    Parameters
    ----------
        df (pandas DataFrame): Market klines dataset
        n (int): Point n to inspect
        expire (bool): If True losses before max wait don't count
        buyMargin (float): Rate to consider a trade a gain
        buyStop (float): Stop loss for the trade
        buyWait (int): Number of bins to wait before the trade expires (x * int) (240 * 3[m] -> 12h)

    Returns
    ----------
        bool
    """
    buyMargin = buyMargin if buyMargin else BUY_MARGIN
    buyStop = buyStop if buyStop else TRAIL_STOP_MARGIN[0]
    buyWait = buyWait if buyWait else BUY_MAX_WAIT

    gains = np.where(df['High Price'] / df.iloc[n]['Close Price'] - 1 >= buyMargin)[0]
    gains = gains[gains > n]
    losses = np.where(df['Low Price'] / df.iloc[n]['Close Price'] - 1 <= buyStop)[0]
    losses = losses[losses > n]

    if (gains.size != 0) and (gains.min()-n <= buyWait):
        if expire:
            return True
        elif (losses.size == 0) or (losses.min() > gains.min()):
            return True
    return False

def isSell(df, n, expire, sellMargin, sellStop, sellWait):
    """
    Inspect klines dataset to extract gains and losses and termine if n is a sell point with the specific parameters

    Parameters
    ----------
        df (pandas DataFrame): Market klines dataset
        n (int): Point n to inspect
        expire (bool): If True losses before max wait don't count
        sellMargin (float): Rate to consider a trade a gain
        sellStop (float): Stop loss for the trade
        sellWait (int): Number of bins to wait before the trade expires (x * int) (240 * 3[m] -> 12h)

    Returns
    ----------
        bool
    """
    sellMargin = sellMargin if sellMargin else SELL_MARGIN
    sellStop = sellStop if sellStop else SELL_STOP_MARGIN
    sellWait = sellWait if sellWait else SELL_MAX_WAIT

    gains = np.where(df['Low Price'] / df.iloc[n]['Close Price'] - 1 <= sellMargin)[0]
    gains = gains[gains > n]
    losses = np.where(df['High Price'] / df.iloc[n]['Close Price'] - 1 >= sellStop)[0]
    losses = losses[losses > n]

    if (gains.size != 0) and (gains.min()-n <= sellWait):
        if expire:
            return True
        elif (losses.size == 0) or (losses.min() > gains.min()):
            return True
    return False

def isFlat(df, n):
    """
    Extract flat points for a specific n point

    Parameters
    ----------
        df (pandas DataFrame): Market klines dataset
        n (int): Point n to inspect

    Returns
    ----------
        bool
    """
    flats = np.where((df['Low Price'] / df.iloc[n]['Close Price'] - 1 >= FLAT_MARGINS[0]) & (df['High Price'] / df.iloc[n]['Close Price'] - 1 <= FLAT_MARGINS[1]))[0]
    flats = flats[flats >= n]
    end = n+FLAT_MIN_DURATION

    if n in flats and end in flats:
        if np.where(flats == end)[0][0] == FLAT_MIN_DURATION:
            return True

    return False

def isTrail(df, n, buyMargin, buyWait, progressive):
    """
    Extract maximun gain by testing trail factors for each n point.
    When a progressive trail is required the n point is updated with previous factor gain point to get the next oco donw limit.

    Parameters
    ----------
        df (pandas DataFrame): Market klines dataset
        n (int): Point n to inspect
        buyMargin (float): Rate to consider a trade a gain
        buyWait (int): Number of bins to wait before the trade expires (x * int) (240 * 3[m] -> 12h)
        progressive (bool): If True trail calculation is progressive, n point changes according to found gain point

    Returns
    ----------
        bool
    """
    buyMargin = buyMargin if buyMargin else BUY_MARGIN
    buyWait = buyWait if buyWait else BUY_MAX_WAIT

    target = {factor:None for factor in TRAIL_FACTOR}
    stoploss = {factor:None for factor in TRAIL_FACTOR}

    nf = {}
    for factor in TRAIL_FACTOR:
        if not progressive:
            nf[factor] = n
        else:
            nf[factor] = n if factor == 1 else -1

    for factor in TRAIL_FACTOR:
        if nf[factor] > 0:
            points = np.where(df['High Price'] / df.iloc[n]['Close Price'] - 1 >= factor * buyMargin)[0]
            points = points[points > n]

            if (points.size != 0) and (points.min() - n < buyWait):
                target[factor] = points.min()

                if progressive and factor+1 <= max(TRAIL_FACTOR):
                    nf[factor+1] = target[factor]

    for i, factor in enumerate(TRAIL_FACTOR):
        if nf[factor] > 0:
            points = np.where(df['Low Price'] / df.iloc[nf[factor]]['Close Price'] - 1 <= TRAIL_STOP_MARGIN[i])[0]
            points = points[points > nf[factor]]

            if points.size != 0:
                stoploss[factor] = points.min()

    for factor in TRAIL_FACTOR:
        if target[factor] and stoploss[factor] and target[factor] > stoploss[factor]:
            target[factor] = None

    trailCount = 0
    for factor in TRAIL_FACTOR:
        if target[factor] and not stoploss[factor]:
            trailCount += 1
        elif target[factor] and target[factor] < stoploss[factor]:
            trailCount += 1
        else:
            break

    if trailCount > 1:
        trailSummary(df, n, target, stoploss, trailCount, progressive)
        return True

    return False

def trailSummary(df, n, target, stoploss, factor, progressive):
    """
    Print trail data summary

    Parameters
    ----------
        df (pandas DataFrame): Market klines dataset
        n (int): Point n to inspect
        target (dict): Maximun target reached for each factor
        stoploss (dict): Stoploss triggered for each factor
        factor (int): Max factor reached during trail inspection
        progressive (bool): If True prints additional trail information and guard band rate
    """
    print('n -> ', n)

    if progressive:
        print('targets: ', target)
        print('stoploss: ', stoploss)

    maxTrailOut = target[factor]

    print('max out -> ', maxTrailOut)
    print('max: ', df.iloc[maxTrailOut]['High Price'] / df.iloc[n]['Close Price'] - 1)

    if progressive:
        guard = df.iloc[maxTrailOut]['Close Price'] + df.iloc[maxTrailOut]['Close Price'] * TRAIL_STOP_MARGIN[factor-1]
        print('guard:', guard / df.iloc[n]['Close Price'] - 1)

def evaluation(opts, prediction, df, n):
    """
    Evaluates model results to confirm an acurrate prediction

    Parameters
    ----------
        opts (dict): cmd user options
        prediction (str): Category predicted by model
        df (pandas DataFrame):
        n (int):

    Returns
    ----------
        bool
    """
    if prediction == 'buy':
        return isBuy(df, n, opts['expire'], opts['buymargin'], opts['buystop'], opts['buywait'])
    elif prediction == 'buy-loss':
        return not isBuy(df, n, opts['expire'], opts['buymargin'], opts['buystop'], opts['buywait'])
    elif prediction == 'flat':
        return isFlat(df, n) or (not isBuy(df, n, opts['expire'], opts['buymargin'], opts['buystop'], opts['buywait']) and not isSell(df, n, opts['expire'], opts['sellmargin'], opts['sellstop'], opts['sellwait']))
    elif prediction == 'sell':
        return isSell(df, n, opts['expire'], opts['sellmargin'], opts['sellstop'], opts['sellwait'])
    elif prediction == 'sell-loss':
        return not isSell(df, n, opts['expire'], opts['sellmargin'], opts['sellstop'], opts['sellwait'])
    elif prediction == 'trail':
        return isTrail(df, n, opts['buymargin'], opts['buywait'], opts['progressive-trail'])
