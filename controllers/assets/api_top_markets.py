from datetime import datetime as dt

from filesystem.io import readJson, writeJson

from config.system.datetime import ISO_STRING
from config.strategy.cft.directories import MARKET_RECORDS


def loadObject():
    """
    Load file with top markets information.

    Returns:
        dict
    """
    topObject = readJson(MARKET_RECORDS, 'top.json')

    return topObject

def write(topObject):
    """
    Write top markets object to file.

    Args:
        topObject (dict): top markets object
    """
    topObject['top']['updated_at'] = dt.now().strftime(ISO_STRING)

    writeJson(MARKET_RECORDS, 'top.json', topObject)

def markets():
    """
    Retrieve markets from top list.

    Args:
        allowObject (dict): json object for top list
    Returns:
        list
    """
    topObject = readJson(MARKET_RECORDS, 'top.json')

    return topObject['top']['assets']

def getUpdatedTime():
    """
    Retrieve last update from top records.

    Returns:
        str
    """
    topObject = readJson(MARKET_RECORDS, 'top.json')

    return topObject['top']['updated_at']

def replaceMarkets(topObject, markets):
    """
    Replace list of assets with list of new top markets.

    Args:
        topObject (dict): json object for top markets list
        markets (list): list of new top markets
    """
    topObject['top']['assets'] = markets
