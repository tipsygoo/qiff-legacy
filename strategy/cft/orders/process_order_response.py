from strategy.cft.orders import parse_response

from controllers.sniff_controllers.order import sniffdata_base_order_update
from controllers.sniff_controllers.order import sniffdata_settlement_order_update
from controllers.sniff_controllers.order import sniffdata_settlement_oco_update

from config.exchange.binance import BINANCE_SERVER_MS_FACTOR


def baseOrder(sniffData, response):
    """
    Parse exchange's order response and update sniff's base order register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    fills = parse_response.fills(response)
    sniffdata_base_order_update.fills(sniffData, fills)
    price = parse_response.price(response)
    sniffdata_base_order_update.price(sniffData, price)

    sniffdata_base_order_update.parameters(sniffData,
        response['type'],
        response['side'],
        response['status'],
        response['timeInForce']
    )
    sniffdata_base_order_update.orderIds(sniffData,
        response['orderId'],
        response['orderListId'],
        response['clientOrderId']
    )
    sniffdata_base_order_update.quantities(sniffData,
        float(response['origQty']),
        float(response['executedQty']),
        float(response['cummulativeQuoteQty'])
    )
    sniffdata_base_order_update.transactionTime(sniffData,
        response['transactTime'] / BINANCE_SERVER_MS_FACTOR
    )
    sniffdata_base_order_update.updateTime(sniffData,
        response['transactTime'] / BINANCE_SERVER_MS_FACTOR     # order may not have update time
    )

    if response['status'] == 'FILLED':
        parse_response.basefees(sniffData, response)

def baseQuery(sniffData, response):
    """
    Parse order query response and update sniff's base order register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    price = parse_response.price(response)
    sniffdata_base_order_update.price(sniffData, price)

    sniffdata_base_order_update.status(sniffData, response['status'])
    sniffdata_base_order_update.executedQuantity(sniffData, float(response['executedQty']))
    sniffdata_base_order_update.cummulativeQuoteQuantity(sniffData, float(response['cummulativeQuoteQty']))

    sniffdata_base_order_update.updateTime(sniffData,
        response['updateTime'] / BINANCE_SERVER_MS_FACTOR
    )

    if response['status'] == 'FILLED':
        parse_response.basefees(sniffData, response)

def settlementOrder(sniffData, response):
    """
    Parse exchange's order response and update sniff's settlement register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    fills = parse_response.fills(response)
    sniffdata_settlement_order_update.fills(sniffData, fills)

    price = parse_response.price(response)
    sniffdata_settlement_order_update.price(sniffData, price)

    stopPrice = parse_response.stopPrice(response)
    sniffdata_settlement_order_update.stopPrice(sniffData, stopPrice)

    sniffdata_settlement_order_update.parameters(sniffData,
        response['type'],
        response['side'],
        response['status'],
        response['timeInForce']
    )
    sniffdata_settlement_order_update.orderIds(sniffData,
        response['orderId'],
        response['orderListId'],
        response['clientOrderId']
    )
    sniffdata_settlement_order_update.quantities(sniffData,
        float(response['origQty']),
        float(response['executedQty']),
        float(response['cummulativeQuoteQty'])
    )
    sniffdata_settlement_order_update.transactionTime(sniffData,
        response['transactTime'] / BINANCE_SERVER_MS_FACTOR
    )
    sniffdata_settlement_order_update.updateTime(sniffData,
        response['transactTime'] / BINANCE_SERVER_MS_FACTOR     # order may not have update time
    )

    if response['status'] == 'FILLED':
        parse_response.settlementfees(sniffData, response)

def settlementQuery(sniffData, response):
    """
    Parse order query response and update sniff's setllement register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    price = parse_response.price(response)
    sniffdata_settlement_order_update.price(sniffData, price)

    sniffdata_settlement_order_update.status(sniffData, response['status'])
    sniffdata_settlement_order_update.executedQuantity(sniffData, float(response['executedQty']))
    sniffdata_settlement_order_update.cummulativeQuoteQuantity(sniffData, float(response['cummulativeQuoteQty']))

    sniffdata_settlement_order_update.updateTime(sniffData,
        response['updateTime'] / BINANCE_SERVER_MS_FACTOR
    )

    if response['status'] == 'FILLED':
        parse_response.settlementfees(sniffData, response)

def settlementCancel(sniffData, response):
    """
    Parse exchange's cancel response and update sniff's settlement register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    sniffdata_settlement_order_update.status(sniffData, response['status'])

def settlementOco(sniffData, response):
    """
    Parse exchange's OCO order response and update sniff's settlement register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    sniffdata_settlement_oco_update.listparams(sniffData, 
        response['orderListId'],
        response['contingencyType'],
        response['listStatusType'],
        response['listOrderStatus'],
        response['listClientOrderId'],
        response['transactionTime'] / BINANCE_SERVER_MS_FACTOR
    )

    sniffdata_settlement_oco_update.orderStopPrice(sniffData, 0, 
        float(response['orderReports'][0]['stopPrice'])
    )

    for i in range(2):
        sniffdata_settlement_oco_update.orderParams(sniffData, i,
            response['orderReports'][i]['type'],
            response['orderReports'][i]['side'],
            response['orderReports'][i]['status'],
            response['orderReports'][i]['timeInForce']
        )
        sniffdata_settlement_oco_update.orderIds(sniffData, i,
            response['orderReports'][i]['orderId'],
            response['orderReports'][i]['orderListId'],
            response['orderReports'][i]['clientOrderId']
        )
        sniffdata_settlement_oco_update.orderQuantities(sniffData, i,
            float(response['orderReports'][i]['origQty']),
            float(response['orderReports'][i]['executedQty']),
            float(response['orderReports'][i]['cummulativeQuoteQty']),
        )
        sniffdata_settlement_oco_update.orderTransactionTime(sniffData, i,
            response['orderReports'][i]['transactTime'] / BINANCE_SERVER_MS_FACTOR
        )
        sniffdata_settlement_oco_update.orderUpdateTime(sniffData, i,
            response['orderReports'][i]['transactTime'] / BINANCE_SERVER_MS_FACTOR      # order may not have update time
        )
        sniffdata_settlement_oco_update.orderPrice(sniffData, i,
            float(response['orderReports'][i]['price'])
        )

        if response['orderReports'][i]['status'] == 'FILLED':
            parse_response.settlementfees(sniffData, response['orderReports'][i])

def settlementOcoCancel(sniffData, response):
    """
    Parse exchange's OCO order cancel and update sniff's settlement register.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    sniffdata_settlement_oco_update.listStatusType(sniffData, response['listStatusType'])
    sniffdata_settlement_oco_update.listOrderStatus(sniffData, response['listOrderStatus'])

    for i in range(2):
        sniffdata_settlement_oco_update.orderStatus(sniffData, i,
            response['orderReports'][i]['status']
        )

def settlementOcoQuery(sniffData, response):
    """
    Parse order report query response.

    Parameters
    ----------
        sniffData (dict): sniff information.
        response (dict): exchange's order response.
    """
    sniffdata_settlement_oco_update.listStatusType(sniffData, response['listStatusType'])
    sniffdata_settlement_oco_update.listOrderStatus(sniffData, response['listOrderStatus'])

    for i in range(2):
        sniffdata_settlement_oco_update.orderStatus(sniffData, i,
            response['orderReports'][i]['status']
        )
        sniffdata_settlement_oco_update.orderUpdateTime(sniffData, i,
            response['orderReports'][i]['updateTime'] / BINANCE_SERVER_MS_FACTOR
        )
        sniffdata_settlement_oco_update.orderExecutedQuantity(sniffData, i,
            float(response['orderReports'][i]['executedQty'])
        )
        sniffdata_settlement_oco_update.orderCummQuoteQuantity(sniffData, i,
            float(response['orderReports'][i]['cummulativeQuoteQty'])
        )

        if response['orderReports'][i]['status'] == 'FILLED':
            parse_response.settlementfees(sniffData, response['orderReports'][i])
