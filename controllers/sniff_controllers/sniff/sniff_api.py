from datetime import datetime as dt
from datetime import timezone, timedelta

from common import helper

from filesystem.interface import listDir
from filesystem.io import writeJson, readJson

from config.system.datetime import ISO_STRING
from config.strategy.cft.directories import ACTIVE_SNIFF_DIR

tz = timezone(timedelta(hours=-6))


def listActive():
    """
    List currently active sniffers.

    Returns
    ----------
        list
    """
    sniffers = listDir(ACTIVE_SNIFF_DIR)
    sniffers = helper.removeExtensions(sniffers)

    return sniffers

def write(sniffData, market):
    """
    Write sniff data to register.

    Parameters
    ----------
        sniffData (dict): sniff information
        market (str): market name
    """
    sniffData['updated_at'] = dt.now(tz=tz).strftime(ISO_STRING+'%z')

    data = sniffData.copy()
    data.pop('exchange', False) ; data.pop('sweep_frame', False)

    # name = f'{market}_{sniffData["trade"]["type"]}_{sniffData["base_order"]["side"]}'

    writeJson(ACTIVE_SNIFF_DIR, f'{market}.json', {market:data})

def load(market):
    """
    Read and load sniff information from register for a specific market.

    Parameters
    ----------
        market (str): market name

    Returns
    ----------
        dict
    """
    sniffObject = readJson(ACTIVE_SNIFF_DIR, market + '.json')

    return sniffObject[market]
