from datetime import datetime as dt

from filesystem.io import readJson, writeJson

from config.system.datetime import DATE_STRING, ISO_STRING
from config.strategy.cft.directories import AGE_RECORDS_DIR


def loadObject():
    """
    Load file with age-denied markets information.

    Returns:
        dict
    """
    denyObject = readJson(AGE_RECORDS_DIR, 'deny.json')

    return denyObject

def write(denyObject):
    """
    Write deny object to file.

    Args:
        denyObject (dict): control list object
    """
    denyObject['deny']['updated_at'] = dt.now().strftime(ISO_STRING)

    writeJson(AGE_RECORDS_DIR, 'deny.json', denyObject)

def markets():
    """
    Retrieve markets from deny records.

    Returns:
        list
    """
    denyObject = readJson(AGE_RECORDS_DIR, 'deny.json')

    markets = []
    for asset in denyObject['deny']['assets']:
        markets += [asset['market']]

    return markets

def currentAges():
    """
    Retrieve current ages for all denied markets.

    Returns:
        list
    """
    denyObject = readJson(AGE_RECORDS_DIR, 'deny.json')

    ages = []
    for asset in denyObject['deny']['assets']:
        ages += [asset['current_age']]

    return ages

def updateCurrentAge(denyObject):
    """
    Update denied market's current age.

    Args:
        denyObject (dict): json object for deny list
    """
    now = dt.now()

    for asset in denyObject['deny']['assets']:
        delta = now - dt.strptime(asset['added_on'], DATE_STRING)
        asset['current_age'] = delta.days + asset['age_when_added']

def addMarket(denyObject, market, age):
    """
    Append new market to control list

    Args:
        denyObject (dict): json object for deny list
        market (str): name of the market to append
        age (int): number of days a market has been listed in the exchange
    """
    newMarket = {
        'market': market,
        'added_on': dt.now().strftime(DATE_STRING),
        'age_when_added': age,
        'current_age': age
    }

    denyObject['deny']['assets'] += [newMarket]

def replaceMarkets(denyObject, markets):
    """
    Replace list of assets with the remaining denied markets.

    Args:
        denyObject (dict): json object for deny list
        markets (list): list of remaining denied markets
    """
    denyObject['deny']['assets'] = markets
