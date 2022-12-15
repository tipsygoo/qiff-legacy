def symbols(exchange):
    """
    Parse KuCoin exchange symbols information.

    Information has been standarized based on Binance symbols information.
        - Adding status 'TRADING' or 'BREAK'
        - Classifying filters as 'PRICE_FILTER' and 'LOT_SIZE'

    Parameters
    ----------
        exchange (dict): exchange information.

    Returns
    ----------
        dict
    """
    symbols = {}

    for symbol in exchange['data']:
        symbols[symbol['symbol']] = {
            'status' : 'TRADING' if symbol['enableTrading'] else 'BREAK',
            'allowed' : {
                'isMarginEnabled': symbol['isMarginEnabled'],
                'enableTrading': symbol['enableTrading']
            },
            'filters' : {
                'PRICE_FILTER' : {
                    'baseMinSize': symbol['baseMinSize'],
                    'quoteMinSize': symbol['quoteMinSize'],
                    'baseMaxSize': symbol['baseMaxSize'],
                    'quoteMaxSize': symbol['quoteMaxSize']
                },
                'LOT_SIZE' : {
                    'baseIncrement': symbol['baseIncrement'],
                    'quoteIncrement': symbol['quoteIncrement'],
                    'priceIncrement': symbol['priceIncrement'],
                    'priceLimitRate': symbol['priceLimitRate'],
                    'minFunds': symbol['minFunds']
                }
            }
        }

    return symbols

def tradingBaseAssets(symbols):
    """
    Return a list of unique active base assets.

    Parameters
    ----------
        symbols (dict): exchange symbols info.

    Returns
    ---------
        set
    """
    trading = []
    for symbol in symbols:
        if symbols[symbol]['status'] == 'TRADING':
            trading.append(symbol.split('-')[0])

    return set(trading)
