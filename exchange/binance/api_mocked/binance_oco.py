import random

from time import sleep
from datetime import datetime as dt

from config.exchange.binance import BINANCE_SERVER_MS_FACTOR

ids = (
    'X6FKuws7ZfsbWQ05xzgAcQ',
    'F6DuCmgjqFe1lVkbXXRJow',
    'a29xK5sGxAne5aRKuumAHQ',
    'OyPDlqYt2ICnpovNmi0WTg',
    'F2ybxVrauUWoMuMl30gk1w',
    'fUITbYrQBK8VMdZRW3SsFw',
    '3UhZExNXBLYnLDQsvPGFTQ',
    'Tv9Pn46zJxetv9gimnIL0g',
    'uS9aQjgsymk5gowqjetRlg',
    'XBd4n9fPQLS3UIsRzJQBcg',
    'q76yeC8NnjLrePcjGIso2A',
    'vYGrMJhwRPNt3LrYEdtmRQ',
    'fSkwdNElEbpeLPD2DUTbhA'
)

def oco(market, side, quantity, price, stopPrice, stopLimitPrice=None, status='NEW', errMsg=None):
    """
    Simulate an oco order request response.

    Parameters
    ----------
        market (str): market name.
        side (str): side of the order (BUY | SELL).
        quantity (str): original quantity.
        price (str): limit price.
        stopPrice (str): stop price.
        stopLimitPrice (str): stop limit price.
        status (str): current orders status.
        errMsg (str): simulated error message.

    Returns
    ----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    if not stopLimitPrice:
        stopLimitPrice = '0.00000000'

    if status == 'NEW':
        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'
    else:
        executedQty = quantity
        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

    orderListId = random.randint(100, 1000)
    stopLossOrderId = random.randint(10, 100)
    limitMakerOrderId = random.randint(10, 100)

    stopLossClientId = ids[random.randint(0,12)]
    limitMakerClientId = ids[random.randint(0,12)]

    fakeJson = {
        "orderListId": orderListId,
        "contingencyType": "OCO",
        "listStatusType": "EXEC_STARTED",
        "listOrderStatus": "EXECUTING",
        "listClientOrderId": ids[random.randint(0,12)],
        "transactionTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "symbol": market,
        "orders": [
            {
                "symbol": market,
                "orderId": stopLossOrderId,
                "clientOrderId": stopLossClientId
            },
            {
                "symbol": market,
                "orderId": limitMakerOrderId,
                "clientOrderId": limitMakerClientId
            }
        ],
        "orderReports": [
            {
                "symbol": market,
                "orderId": stopLossOrderId,
                "orderListId": orderListId,
                "clientOrderId": stopLossClientId,
                "transactTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
                "price": stopLimitPrice,
                "origQty": quantity,
                "executedQty": executedQty,
                "cummulativeQuoteQty": cmlQuoteQty,
                "status": status,
                "timeInForce": "GTC",
                "type": "STOP_LOSS_LIMIT",
                "side": side,
                "stopPrice": stopPrice
            },
            {
                "symbol": market,
                "orderId": limitMakerOrderId,
                "orderListId": orderListId,
                "clientOrderId": limitMakerClientId,
                "transactTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
                "price": price,
                "origQty": quantity,
                "executedQty": executedQty,
                "cummulativeQuoteQty": cmlQuoteQty,
                "status": status,
                "timeInForce": "GTC",
                "type": "LIMIT_MAKER",
                "side": side
            }
        ]
    }

    return (200, fakeJson)

def query(market, listClientOrderId, orderListId, status, stopLossOrderId, stopLossClientId,
            limitMakerOrderId, limitMakerClientId, errMsg=None):
    """
    Simulate an oco query request response.

    Parameters
    ----------
        market (str): market name.
        listClientOrderId (str): list client order id.
        orderListId (int): list order id.
        status (str): current list order status.        
        stopLossOrderId (int): stop loss order id.
        stopLossClientId (str): stop loss client order id.
        limitMakerOrderId (int): limit order id.
        limitMakerClientId (str): limit client order id.
        errMsg (str): simulated error message.

    Returns
    ----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    if status != 'ALL_DONE':
        statusType = 'EXEC_STARTED'
        orderStatus = 'EXECUTING'
    else:
        statusType = 'ALL_DONE'
        orderStatus = 'ALL_DONE'

    fakeJson = {
        "orderListId": orderListId,
        "contingencyType": "OCO",
        "listStatusType": statusType,
        "listOrderStatus": orderStatus,
        "listClientOrderId": listClientOrderId,
        "transactionTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "symbol": market,
        "orders": [
            {
                "symbol": market,
                "orderId": stopLossOrderId,
                "clientOrderId": stopLossClientId
            },
            {
                "symbol": market,
                "orderId": limitMakerOrderId,
                "clientOrderId": limitMakerClientId
            }
        ]
    }

    return (200, fakeJson)

def cancel(market, listClientOrderId, status, orderListId, side, quantity, price, stopLimitPrice, 
            stopLossOrderId, stopLossClientId, limitMakerOrderId, limitMakerClientId, 
            stopPrice=None, errMsg=None):
    """
    Simulate oco cancel request response.

    Parameters
    ----------
        market (str): market name.
        listClientOrderId (str): list client order id.
        status (str): mocked order status.
        orderListId (int): list order id.
        side (str): side of the order (BUY | SELL).
        quantity (str): original quantity.        
        price (str): limit price.
        stopLimitPrice (str): stop limit price.
        stopLossOrderId (int): stop loss order id.
        stopLossClientId (str): stop loss client order id.
        limitMakerOrderId (int): limit order
        limitMakerClientId (str): limi client order id.
        stopPrice (str): stop price.
        errMsg (str): simulated error message.

    Returns
    ----------
        (int, dict)
    """
    sleep(0.5)

    if errMsg:
        return (400, errMsg)

    if not stopLimitPrice:
        stopLimitPrice = '0.00000000'

    fakeJson = {
        "orderListId": orderListId,
        "contingencyType": "OCO",
        "listStatusType": "ALL_DONE",
        "listOrderStatus": "ALL_DONE",
        "listClientOrderId": listClientOrderId,
        "transactionTime": dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR,
        "symbol": market,
        "orders": [
            {
                "symbol": market,
                "orderId": stopLossOrderId,
                "clientOrderId": stopLossClientId
            },
            {
                "symbol": market,
                "orderId": limitMakerOrderId,
                "clientOrderId": limitMakerClientId
            }
        ],
        "orderReports": [
            {
                "symbol": market,
                "origClientOrderId": stopLossClientId,
                "orderId": stopLossOrderId,
                "orderListId": orderListId,
                "clientOrderId": ids[random.randint(0,12)],
                "price": stopLimitPrice,
                "origQty": quantity,
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": status,
                "timeInForce": "GTC",
                "type": "STOP_LOSS_LIMIT",
                "side": side,
                "stopPrice": stopPrice
            },
            {
                "symbol": market,
                "origClientOrderId": limitMakerClientId,
                "orderId": limitMakerOrderId,
                "orderListId": orderListId,
                "clientOrderId": ids[random.randint(0,12)],
                "price": price,
                "origQty": quantity,
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": status,
                "timeInForce": "GTC",
                "type": "LIMIT_MAKER",
                "side": side
            }
        ]
    }

    return (200, fakeJson)
