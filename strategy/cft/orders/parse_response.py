from common.helper import safeDivision

from controllers.sniff_controllers.trade import sniffdata_summary_update

from config.exchange.binance import TRADING_FEE


def price(response):
    """
    Parse order price.

    Market order doesn't return price as it is an average of fill orders.

    When price returned is cero, then price is computed using the executed quantity
    and cummulative quote quantity of an order to get an aproximated price.

    Parameters
    ----------
        response (dict): exchange response.

    Returns
    ----------
        float
    """
    price = float(response.get('price', 0))
    if price == 0:
        cummulativeQuoteQty = float(response['cummulativeQuoteQty'])
        executedQty = float(response['executedQty'])
        price = safeDivision(cummulativeQuoteQty, executedQty)

    return float(f'{price:.8f}')

def stopPrice(response):
    """
    Sanity check to verify 'stopPrice' is in the response.

    Parameters
    ----------
        response (dict): exchange response.
    
    Returns
    ----------
        float
    """
    if 'stopPrice' in response.keys():
        return float(response['stopPrice'])
    return 0.0

def fills(response):
    """
    Sanity check to verify 'fills' is in the response.

    Paremeters
    ----------
        response (dict): exchange response.

    Returns
    ----------
        list
    """
    if 'fills' in response.keys():
        return response['fills']
    return []

def basefees(sniffData, response):
    """
    Compute base order fees according to order side.
    Update trade summary information with investment and fee information.

    Parameters
    ----------
        sniffData (dict):
        response (dict): exchange response.
    """
    investment = float(response['executedQty'])
    if response['side'] == 'BUY':
        investment = float(response['cummulativeQuoteQty'])
    fee = round(investment * TRADING_FEE, 8)
    sniffdata_summary_update.investment(sniffData, investment)
    sniffdata_summary_update.basefee(sniffData, fee)

def settlementfees(sniffData, response):
    """
    Compute settlement order fees according to order side.
    Update trade summary information with returns and fee information.

    Parameters
    ----------
        sniffData (dict):
        response (dict):
    """
    returns = float(response['executedQty'])
    if response['side'] == 'SELL':
        returns = float(response['cummulativeQuoteQty'])
    fee = round(returns * TRADING_FEE, 8)
    sniffdata_summary_update.returns(sniffData, returns)
    sniffdata_summary_update.settlementfee(sniffData, fee)
