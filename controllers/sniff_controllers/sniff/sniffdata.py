from datetime import datetime as dt
from datetime import timezone, timedelta

from config.system.datetime import ISO_STRING

tz = timezone(timedelta(hours=-6))


def construct(market):
    """
    Construct a logical sniff.

    Parameters
    ----------
        market (str): market name

    Returns
    ----------
        dict
    """
    data = {
        market : {
            'trade' : {
                'stage' : 0,
                'type' : 'NaN',
                'asset' : 'NaN',
                'quantity' : -1,
                'base_price' : -1,
                'iceberg_splits' : 0,
                'target_exit_mode' : 'NaN',
                'trail_factor' : 2,
                'target' : -1,
                'stoploss' : -1,
                'dragback' : -1,
                'trailreset' : -1,
            },
            'base_order' : {
                'stage' : 0,
                'side' : 'NaN',
                'type' : 'NaN',
                'status' : 'NaN',
                'order_id' : -1,
                'order_list_id': -1,
                'client_order_id' : 'NaN',
                'price' : 0,
                'stop_price': 0,
                'original_quantity' : 0,
                'executed_quantity' : 0,
                'cummulative_quote_quantity': 0,
                'time_in_force' : 'NaN',
                'transaction_time' : 'NaN',
                'update_time': 'NaN',
                'fills' : [],
            },
            'settlement_order' : [{
                'stage' : 0,
                'side' : 'NaN',
                'type' : 'NaN',
                'status' : 'NaN',
                'order_id' : -1,
                'order_list_id': -1,
                'client_order_id' : 'NaN',
                'price' : 0,
                'stop_price': 0,
                'original_quantity' : 0,
                'executed_quantity' : 0,
                'cummulative_quote_quantity': 0,
                'time_in_force' : 'NaN',
                'transaction_time' : 'NaN',
                'update_time' : 'NaN',
                'fills' : [],
            }],
            'summary' : {
                'investment' : 0,
                'returns' : 0,
                'profit' : 0,
                'fees' : {
                    'base': 0.0,
                    'settlement': 0.0,
                },
                'duration' : 'NaN',
                },
            'created_at' : dt.now(tz=tz).strftime(ISO_STRING+'%z'),
            'updated_at' : dt.now(tz=tz).strftime(ISO_STRING+'%z'),
        }
    }

    return data[market]

def exchangefield(sniffData):
    """
    Add 'exchange' field to sniff directory.

    Parameters
    ----------
        sniffData (dict): sniff information
    """
    sniffData['exchange'] = {}

def addSettlementRegister(sniffData):
    """
    Append new stardard settlement order to sniff orders.

    Parameters
    ----------
        sniffData (dict): sniff information
    """
    sniffData['settlement_order'].append(
        {
            'stage' : 0,
            'side' : 'NaN',
            'type' : 'NaN',
            'status' : 'NaN',
            'order_id' : -1,
            'order_list_id': -1,
            'client_order_id' : 'NaN',
            'transaction_time' : 'NaN',
            'update_time' : 'NaN',
            'price' : 0,
            'stop_price': 'NaN',
            'original_quantity' : 0,
            'executed_quantity' : 0,
            'cummulative_quote_quantity': 0,
            'time_in_force' : 'NaN',
            'fills' : [],
        }
    )

def addOCOSettlementRegister(sniffData):
    """
    Append new oco settlement order to sniff orders.

    Parameters
    ----------
        sniffData (dict): sniff information
    """
    sniffData['settlement_order'].append(
        {
            'stage': 0,
            'order_list_id': -1,
            'contingency_type': 'NaN',
            'list_status_type': 'NaN',
            'list_order_status': 'NaN',
            'list_client_order_id': 'NaN',
            'tansaction_time': 'NaN',
            'order_reports': [
                {
                    'side' : 'NaN',
                    'type' : 'NaN',
                    'status' : 'NaN',
                    'order_id' : -1,
                    'order_list_id': -1,
                    'client_order_id' : 'NaN',
                    'price' : 0,
                    'stop_price': 'NaN',
                    'original_quantity' : 0,
                    'executed_quantity' : 0,
                    'cummulative_quote_quantity': 0,
                    'time_in_force' : 'NaN',
                    'transaction_time' : 'NaN',
                    'update_time' : 'NaN',
                },
                {
                    'side' : 'NaN',
                    'type' : 'NaN',
                    'status' : 'NaN',
                    'order_id' : -1,
                    'order_list_id': -1,
                    'client_order_id' : 'NaN',
                    'price' : 0,
                    'stop_price': 'NaN',
                    'original_quantity' : 0,
                    'executed_quantity' : 0,
                    'cummulative_quote_quantity': 0,
                    'time_in_force' : 'NaN',
                    'transaction_time' : 'NaN',
                    'update_time' : 'NaN',
                },
            ]
        }
    )
