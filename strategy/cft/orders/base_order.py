from common.notify import Notify

from exchange.binance.api.binance_order import BinanceOrder

from controllers.sniff_controllers.sniff import sniff_api
from controllers.sniff_controllers.trade import sniffdata_trade_read
from controllers.sniff_controllers.order import sniffdata_base_order_read

from strategy.cft.orders import process_order_response, process_order_status

from config.strategy.cft.scheme import BASE_ORDER_EXE_MODE


def baseorder(sniff):
    """
    Place a base order and handle response and errors.

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
    """
    quantity = sniffdata_trade_read.quantity(sniff.data)
    side = sniffdata_base_order_read.side(sniff.data)

    if BASE_ORDER_EXE_MODE == 'MARKET':
        reqcode, response = BinanceOrder.order(
            sniff.market,
            side,
            'MARKET',
            f'{quantity:.8f}',
        )
    elif BASE_ORDER_EXE_MODE == 'LIMIT':
        basePrice = sniffdata_trade_read.baseprice(sniff.data)
        reqcode, response = BinanceOrder.order(
            sniff.market,
            side,
            'LIMIT',
            f'{quantity:.8f}',
            price = f'{basePrice:.8f}',
        )

    if reqcode == 200:
        process_order_response.baseOrder(sniff.data, response)
        status = sniffdata_base_order_read.status(sniff.data)

        process_order_status.baseOrderStatus(sniff.data, status)
        sniff_api.write(sniff.data, sniff.market)

    else:
        Notify.notify(text=[
            f'<b>{side} BASE ORDER FAILURE</b>',
            '<i>' + response + '</i>',
            'Trade dropped',
            'Market: ' + sniff.market,
        ])

        sniff.killme()

def baseorderQuery(sniff):
    """
    Query order and handle response and errors.

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
        mockedStatus (str): forced current order status.
    """
    reqcode, response = BinanceOrder.query(
        sniff.market,
        sniffdata_base_order_read.clientOrderId(sniff.data)
    )

    if reqcode == 200:
        process_order_response.baseQuery(sniff.data, response)

        status = sniffdata_base_order_read.status(sniff.data)
        process_order_status.baseOrderStatus(sniff.data, status)

    else:
        side = sniffdata_base_order_read.side(sniff.data)
        orderId = sniffdata_base_order_read.orderId(sniff.data)

        Notify.notify(text=[
            f'<b>{side} BASE QUERY FAILURE</b>',
            '<i>' + response + '</i>',
            'Market: ' + sniff.market,
            'Order ID: ' + str(orderId)
        ])
