from datetime import datetime as dt

from common.notify import Notify
from common import helper, formatting

from strategy.record_relocation import relocateFile

from controllers.sniff_controllers.sniff import sniff_api
from controllers.sniff_controllers.order import sniffdata_base_order_read
from controllers.sniff_controllers.order import sniffdata_settlement_order_read, sniffdata_settlement_oco_read
from controllers.sniff_controllers.trade import sniffdata_summary_read, sniffdata_summary_update, sniffdata_trade_update

from config.strategy.cft.directories import SNIFFERS_DIR, ACTIVE_SNIFF_DIR


def txTimeWindow(sniffData):
    """
    Extract transaction start and end times.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        (datetime.datetime, datetime.datetime)
    """
    start = dt.fromtimestamp(sniffdata_base_order_read.transactionTime(sniffData))

    if sniffdata_settlement_oco_read.listOrderId(sniffData) != -1:
        for i in range(2):
            if sniffdata_settlement_oco_read.orderStatus(sniffData, i) == 'FILLED':
                end = dt.fromtimestamp(sniffdata_settlement_oco_read.orderUpdateTime(sniffData, i))
    else:
        end = dt.fromtimestamp(sniffdata_settlement_order_read.updateTime(sniffData))

    return (start, end)

def wrapup(sniff):
    """
    Finalize trade by creating summary, notify success trades
    and relocate sniff file.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    investment = sniffdata_summary_read.investment(sniff.data)
    returns = sniffdata_summary_read.returns(sniff.data)
    fees = sniffdata_summary_read.basefee(sniff.data) + sniffdata_summary_read.settlementfee(sniff.data)
    profit = round((helper.safeDivision(returns-fees, investment) - 1) * 100, 2)

    start, end = txTimeWindow(sniff.data)    
    duration = formatting.durationstring(start, end)

    sniffdata_summary_update.profit(sniff.data, profit)
    sniffdata_summary_update.duration(sniff.data, duration)

    sniffdata_trade_update.stage(sniff.data)
    sniff_api.write(sniff.data, sniff.market)

    if profit > 0:
        category = 'gain'
        Notify.notify(sniff=sniff.market, profit=f'{profit:.2f}', duration=duration)
    else:
        category = 'loss'

    fileName = sniff.market + '.json'

    if relocateFile(sniff.market, fileName, ACTIVE_SNIFF_DIR, SNIFFERS_DIR + '/' + category):
        print('Wrapped sniff =>' + sniff.market)

    sniff.killme()

def pending(sniff):
    """
    Finalize a trade when a call to the API returned REJECTED or EXPIRED.
    Relocate sniff file to "pending" transactions directory.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    fileName = sniff.market + '.json'

    if relocateFile(sniff.market, fileName, ACTIVE_SNIFF_DIR, SNIFFERS_DIR + '/' + 'pending'):
        print('Pending sniff =>' + sniff.market)

    sniff.killme()
