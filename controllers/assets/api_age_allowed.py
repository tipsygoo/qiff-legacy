from datetime import datetime as dt

from filesystem.io import readJson, writeJson

from config.system.datetime import ISO_STRING
from config.strategy.cft.directories import AGE_RECORDS_DIR


def loadObject():
    """
    Load file with age-allowed markets information.

    Returns:
        dict
    """
    allowObject = readJson(AGE_RECORDS_DIR, 'allow.json')

    return allowObject

def write(allowObject):
    """
    Write allow object to file.

    Args:
        allowObject (dict): control list object
    """
    allowObject['allow']['updated_at'] = dt.now().strftime(ISO_STRING)

    writeJson(AGE_RECORDS_DIR, 'allow.json', allowObject)

def markets():
    """
    Retrieve markets from allow records.

    Args:
        allowObject (dict): json object for allow list
    Returns:
        list
    """
    allowObject = readJson(AGE_RECORDS_DIR, 'allow.json')

    return allowObject['allow']['assets']

def addMarket(allowObject, market):
    """
    Append new market to control list.

    Args:
        allowObject (dict): json object for allow list
        market (str): name of the market to append
    """
    allowObject['allow']['assets'] += [market]
