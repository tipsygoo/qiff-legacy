from common.notify import Notify

from exchange.binance.api.binance_oco import BinanceOco
from exchange.binance.api.binance_order import BinanceOrder

from controllers.sniff_controllers.sniff import sniff_api, sniffdata

from strategy.cft.orders import params
from strategy.cft.orders import process_order_response, process_order_status

from controllers.sniff_controllers.trade import sniffdata_trade_update
from controllers.sniff_controllers.order import sniffdata_settlement_oco_read, sniffdata_settlement_order_read


def settlementOrder(sniff):
    """
    Place a settlement order. Handle response and errors.

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
    """
    side = sniffdata_settlement_order_read.side(sniff.data)
    orderId = sniffdata_settlement_order_read.orderId(sniff.data)
    quantity, target = params.settlementQuantityTarget(sniff)

    if orderId == -1:
        orderType = 'LIMIT'
        reqcode, response = BinanceOrder.order(
            sniff.market,
            side,
            orderType,
            f'{quantity:.8f}',
            price = f'{target:.8f}'
        )
    else:
        resetParams = sniff.data['trade'].pop('reset')
        orderType = resetParams['order_type']

        if orderType == 'MARKET':
            reqcode, response = BinanceOrder.order(
                sniff.market,
                side,
                orderType,
                f'{quantity:.8f}'
            )
        elif orderType == 'LIMIT':
            limit = resetParams['limit']

            reqcode, response = BinanceOrder.order(
                sniff.market,
                side,
                orderType,
                f'{quantity:.8f}',
                price = f'{limit:.8f}',
            )
        elif orderType == 'OCO':
            stoplimit = resetParams['stoplimit']

            reqcode, response = BinanceOco.oco(
                sniff.market,
                side,
                f'{quantity:.8f}',
                f'{target:.8f}',
                f'{stoplimit:.8f}',
                f'{stoplimit:.8f}',
            )

    if reqcode == 200:
        if orderId == -1:
            process_order_response.settlementOrder(sniff.data, response)
            status = sniffdata_settlement_order_read.status(sniff.data)
        else:
            if orderType == 'OCO':
                sniffdata_trade_update.trailreset(sniff.data, resetParams['trailreset'])
                sniffdata_trade_update.trailFactor(sniff.data)

                sniffdata.addOCOSettlementRegister(sniff.data)
                process_order_response.settlementOco(sniff.data, response)
                status = sniffdata_settlement_oco_read.status(sniff.data)
            else:
                sniffdata.addSettlementRegister(sniff.data)
                process_order_response.settlementOrder(sniff.data, response)
                status = sniffdata_settlement_order_read.status(sniff.data)

        process_order_status.settlementOrderStatus(sniff.data, status)
        sniff_api.write(sniff.data, sniff.market)

    else:
        Notify.notify(text=[
            f'<b>{side} SETTLEMENT ORDER FAILURE</b>',
            '<i>' + response + '</i>',
            'Market: ' + sniff.market,
            'Quantity: ' + f'{quantity:.8f}',
            'Price: ' + f'{target:.8f}',
            'Order Type: ' + orderType
        ])

def settlementCancel(sniff):
    """
    Sumbit order cancelation request and handle response and errors.

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
        mockedStatus (str): mocked returned order status. Default 'CANCELED'.
    """
    orderId = sniffdata_settlement_order_read.orderId(sniff.data)
    listOrderId = sniffdata_settlement_order_read.listOrderId(sniff.data)

    if listOrderId == -1:
        side = sniffdata_settlement_order_read.side(sniff.data)

        reqcode, response = BinanceOrder.cancel(
            sniff.market,
            sniffdata_settlement_order_read.clientOrderId(sniff.data)
        )
    else:
        side = sniffdata_settlement_oco_read.orderSide(sniff.data, 1)

        reqcode, response = BinanceOco.cancel(
            sniff.market,
            sniffdata_settlement_oco_read.listClientOrderId(sniff.data)
        )

    if reqcode == 200:
        if listOrderId == -1:
            process_order_response.settlementCancel(sniff.data, response)
            status = sniffdata_settlement_order_read.status(sniff.data)
        else:
            process_order_response.settlementOcoCancel(sniff.data, response)
            status = sniffdata_settlement_oco_read.status(sniff.data)

        process_order_status.settlementOrderStatus(sniff.data, status)
        sniff_api.write(sniff.data, sniff.market)

    else:
        id = orderId if listOrderId == -1 else listOrderId
        orderTypeId = 'Order ID: ' if listOrderId == -1 else 'List Order ID: '

        Notify.notify(text=[
            f'<b>{side} SETTLEMENT CANCEL FAILURE</b>',
            '<i>' + response + '</i>',
            'Market: ' + sniff.market,
            orderTypeId + str(id),
        ])

def settlementQuery(sniff):
    """
    Query order then handle response and errors.

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
        mockedStatus (str): mocked order status.
    """
    ocoresponse = {}
    ocoleg = sniff.data['trade'].pop('query')

    listOrderId = sniffdata_settlement_order_read.listOrderId(sniff.data)
    if listOrderId == -1:
        side = sniffdata_settlement_order_read.side(sniff.data)
        orderId = sniffdata_settlement_order_read.orderId(sniff.data)

        reqcode, response = BinanceOrder.query(
            sniff.market,
            sniffdata_settlement_order_read.clientOrderId(sniff.data)
        )
    else:
        side = sniffdata_settlement_oco_read.orderSide(sniff.data, ocoleg)

        reqcode, response = BinanceOco.query(
            sniffdata_settlement_oco_read.listClientOrderId(sniff.data)
        )
        if reqcode == 200:
            ocoresponse = response.copy()
            ocoresponse['orderReports'] = []

            if response['listOrderStatus'] == 'ALL_DONE':
                for i in range(2):
                    side = sniffdata_settlement_oco_read.orderSide(sniff.data, i)
                    orderId = sniffdata_settlement_oco_read.orderId(sniff.data, i)

                    reqcode, response = BinanceOrder.query(
                        sniff.market,
                        sniffdata_settlement_oco_read.orderClientId(sniff.data, i)
                    )
                    if reqcode != 200:
                        break
                    ocoresponse['orderReports'] += [response]

    if reqcode == 200:
        if listOrderId == -1:
            process_order_response.settlementQuery(sniff.data, response)
            status = sniffdata_settlement_order_read.status(sniff.data)
        else:
            process_order_response.settlementOcoQuery(sniff.data, ocoresponse)
            status = sniffdata_settlement_oco_read.status(sniff.data)

        process_order_status.settlementOrderStatus(sniff.data, status)

    else:
        if not ocoresponse and listOrderId != -1:
            orderTypeId = 'List Order ID: '
            id = listOrderId
        else:
            orderTypeId = 'Order ID: '
            id = orderId

        Notify.notify(text=[
            f'<b>{side} SETTLEMENT QUERY FAILURE</b>',
            '<i>' + response + '</i>',
            'Market: ' + sniff.market,
            orderTypeId + str(id)
        ])
