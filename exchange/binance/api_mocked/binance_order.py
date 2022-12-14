import random

from time import sleep
from datetime import datetime as dt

from config.exchange.binance import BINANCE_SERVER_MS_FACTOR

ids = (
    '2z9WkFg1ZFCwoX3U0TUb8g',
    '2xLPSokIexBELxs5eSQ1Kg',
    'eXm680UKum7vvzWwUP3cxA',
    '5hAPH94HG2AkxKpv3Yicbw',
    'fjkxKbZnryrcoEqRKlk5aQ',
    'i9D8kDSytUt6SN3aLLXspA',
    'kPLYhOzpKABcIDsxOq5qGQ',
    's8P02io902mbzveESHFxPg',
    'rXkXpqPtOHerDnULB6nObA',
    'Fi0Jv5Kz2LmUIKMMGW4YEw',
    'FXi4GSld7ptuQEax1QFICQ',
    'bALXqDIC6OIfwZBKD94OZg',
    'HvqH3XK7pvOsiYqPqeK3tA'
)

def order(market, side, orderType, quantity, price, stopPrice=None, status='NEW', errMsg=None):
    """
    Create a fake response for an order.

    Parameters
    ----------
        market (str): market name.
        side (str): side of the order (BUY | SELL).
        orderType (str): order execution type (MARKET | LIMIT).
        quantity (str): original quantity.
        price (str): mocked order price.
        status (str): mocked status of the order after placing it.
        stopPrice (str): stop price for a STOP_LOSS_LIMIT order.
        errMsg (str): simulated error message.

    Returns
    ----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    if status != 'FILLED':
        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'
    else:
        executedQty = quantity
        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

    fills = []
    if orderType == 'MARKET':
        fills = [
            {
            "price": price,
            "qty": quantity,
            "commission": "0.0000756",
            "commissionAsset": "BNB",
            "tradeId": 56
            }
        ]
        price = '0.00000000'

    fakeJson = {
        "symbol": market,
        "orderId": random.randint(100, 1000),
        "orderListId": -1,
        "clientOrderId": ids[random.randint(0,12)],
        "transactTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "price": price,
        "origQty": quantity,
        "executedQty": executedQty,
        "cummulativeQuoteQty": cmlQuoteQty,
        "status": status,
        "timeInForce": "GTC",
        "type": orderType,
        "side": side,
        "fills": fills
    }

    if stopPrice:
        fakeJson['stopPrice'] = stopPrice

    return (200, fakeJson)

def query(market, clientOrderId, orderId, status, side, orderType, quantity, price, errMsg=None):
    """
    Create a fake response for an order query.

    Parameters
    ----------
        market (str): market name.
        clientOrderId (str): client order id.
        orderId (int): order id.
        status (str): mocked status of the order after placing it.
        side (str): side of the order (BUY | SELL).        
        orderType (str): order execution type (MARKET | LIMIT).
        quantity (str): original quantity.
        price (str): mocked order price.
        errMsg (str): simulated error message.  

    Response
    ----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    investment = '{:.8f}'.format(float(quantity) * float(price))

    if status != 'FILLED':
        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'
        working = True
    else:
        cmlQuoteQty = '{:.8f}'.format(float(quantity) * float(price))
        executedQty = quantity
        working = False

    if orderType == 'MARKET':
        price = '0.00000000'

    fakeJson = {
        "symbol": market,
        "orderId": orderId,
        "orderListId": -1,
        "clientOrderId": clientOrderId,
        "price": price,
        "origQty": quantity,
        "executedQty": executedQty,
        "cummulativeQuoteQty": cmlQuoteQty,
        "status": status,
        "timeInForce": "GTC",
        "type": orderType,
        "side": side,
        "stopPrice": "0.00000000",
        "icebergQty": "0.00000000",
        "time": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "updateTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "isWorking": working,
        "origQuoteOrderQty": investment
    }

    return (200, fakeJson)

def cancel(market, clientOrderId, status, orderId, side, orderType, quantity, price, errMsg=None):
    """
    Ceate a fake order cancellation response.

    Parameteres
    -----------
        market (str): market name.
        clientOrderId (str): client order id.
        status (str): mocked order status.
        orderId (int): order id.
        side (str): side of the order (BUY | SELL).
        orderType (str): order execution type (MARKET | LIMIT).
        quantity (str): original quantity.
        price (str): mocked order price.
        errMsg (str): simulated error message.

    Returns
    -----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    if orderType == 'MARKET':
        price = '0.00000000'

    fakeJson = {
        "symbol": market,
        "origClientOrderId": clientOrderId,
        "orderId": orderId,
        "orderListId": -1,
        "clientOrderId": ids[random.randint(0,12)],
        "price": price,
        "origQty": quantity,
        "executedQty": "0.00000000",
        "cummulativeQuoteQty": "0.00000000",
        "status": status,
        "timeInForce": "GTC",
        "type": orderType,
        "side": side
    }

    return (200, fakeJson)
