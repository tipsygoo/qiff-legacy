from datetime import datetime as dt

from filesystem.interface import listDir
from filesystem.io import writeJson, readJson

from common import helper

from config.system.datetime import ISO_STRING
from config.cft.directories import ACTIVE_SNIFF_PATH


def construct(market):
    """
    Construct a new sniff register.

    Args:
        market (str): market name

    Returns:
        dict
    """
    sniff = { market : {
                'time_created' : dt.now().strftime(ISO_STRING),
                'time_finished' : 'NaN',
                'swiping_position' : -1,
                'exchange' : {},
                'features' : {},
                'trade' : {
                    'live' : False, # remove
                    'status' : 0, # remove
                    'stage' : 0,
                    'starting_index' : -1,
                    'starting_price' : -1,
                    'quantity' : -1,
                    'max_price' : -1,
                    'min_price' : -1,
                    'iceberg_splits' : 0,
                    'target' : { 'value' : -1, 'reached' : False, 'exit_mode' : 'IMMEDIATE' },
                    'stoplimit' : { 'stoploss' : -1, 'limit' : -1, 'reached' : False },
                    'dragback' : { 'threshold' : -1, 'value' : -1, 'reached' : False },
                    'klines_closed' : 0,
                    'label' : 'NaN'
                },
                'buy_order' : [{
                    'status' : 0, # remove
                    'stage' : 0,
                    'order_type' : 'NaN',
                    'order_id' : 'NaN',
                    'client_id' : 'NaN',
                    'price' :'-1',
                    'executed_quantity' : '-1',
                    'execution_time' : 'NaN',
                    'error_log' : { 'errors' : 'NaN', 'notify' : True }
                }],
                'sell_order' : [{
                    'status' : 0, # remove
                    'stage' : 0,
                    'target' : '-1',
                    'trailing' : False,
                    'previous_target' : '-1',
                    'order_type' : 'NaN',
                    'order_list_id' : 'NaN',
                    'client_list_id' : 'NaN',
                    'order_limit_id' : 'NaN',
                    'client_limit_id' : 'NaN',
                    'limit_type' : 'NaN',
                    'limit_status' : 'NaN',
                    'price' : '-1',
                    'limit_exe_qty' : '-1',
                    'order_stop_id' : 'NaN',
                    'client_stop_id' : 'NaN',
                    'stop_type' : 'NaN',
                    'stop_status' : 'NaN',
                    'stop' : '-1',
                    'limit' : '-1',
                    'stop_exe_qty' : '-1',
                    'cancel_id' : 'NaN',
                    'execution_time' : 'NaN',
                    'error_log' : { 'errors' : 'NaN', 'notify' : True }
                }],
                'summary' : {
                        'condition' : 'NaN',
                        'duration' : 'NaN',
                        'total_commission' : 'NaN',
                        'invested_amount' : 'NaN',
                        'returned_amount' : 'NaN',
                        'percent' : 'NaN'
                    }
                }
            }

    return sniff

def listActive():
    """
    List currently active sniffers.

    Returns:
        list
    """
    sniffers = listDir(ACTIVE_SNIFF_PATH)
    sniffers = helper.removeExtensions(sniffers)

    return sniffers

def write(market, sniffData):
    """
    Write sniff data to register.

    Args:
        market (str): market name
        sniffData (dict): sniff information
    """
    filename = market + '.json'
    sniffObject = {market : sniffData}

    writeJson(ACTIVE_SNIFF_PATH, filename, sniffObject)

def load(market):
    """
    Read and load sniff information from register for a specific market.

    Args:
        market (str): market name

    Returns:
        dict
    """
    sniffObject = readJson(ACTIVE_SNIFF_PATH, market + '.json')

    return sniffObject[market]
