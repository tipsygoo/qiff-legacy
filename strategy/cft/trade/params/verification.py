from common.notify import Notify

from strategy.cft.trade.params import filters


def investment(sniff, freebalance, amount, quantity, price):
    """
    Verify that trade amounts comply with exchange filters and with the current
    available balance in the wallet.

    Returns True when amounts comply with filters and there is enough balance
    to trade. When values don't satisfy filter conditions returns False and 
    notifies issue.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
        freebalance (float): asset available balance.
        amount (float): total amount of assets to withdraw from wallet.
        quantity (float): quantity to be traded.
        price (float): base price when trade was predicted.

    Returns
    ----------
        bool
    """
    investment = price * quantity

    tradeSize = filters.tradesize(sniff.data)
    orderSize = filters.ordersize(sniff.data)

    if freebalance > amount and quantity >= tradeSize and investment >= orderSize:
       return True

    elif quantity < tradeSize:
        Notify.notify(text=[
            '<b>TRADE INVESTMENT FAIL</b>',
            '<i>' + 'Trade Amount' + '</i>',
            'Market: ' + sniff.market,
            'Qty: ' + str(quantity),
            'Min Qty: ' + str(tradeSize),
            'Price: ' + f'{price:.8f}'
        ])

    elif investment < orderSize:
        Notify.notify(text=[
            '<b>TRADE INVESTMENT FAIL</b>',
            '<i>' + 'Order Size' + '</i>',
            'Market: ' + sniff.market,
            'Investment: ' + str(investment),
            'Min Order Size: ' + str(orderSize),
            'Price: ' + f'{price:.8f}'
        ])

    return False

def pricefilter(sniffData, price):
    """
    Round price to the allowed decimals amount.

    Parameters
    ----------
        sniffData (dict): sniff's information.
        price (float): computed threashold.

    Returns
    ---------
        float
    """
    decimals = filters.pricesize(sniffData)

    return round(price, decimals)
