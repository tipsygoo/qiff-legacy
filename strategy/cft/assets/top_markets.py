import numpy as np

from exchange.binance.api.binance import Binance

from dataframe.processing import refinetickers, arrangetickers
from controllers.assets import api_age_allowed, api_age_denied, api_top_markets

from controllers.exinfo_controllers import exinfo_read
from controllers.sniff_controllers.sniff import sniff_api

from config.strategy.cft.assets import QUOTE_ASSETS
from config.strategy.cft.assets import FILTER, ASSET_AGE_TH
from config.strategy.cft.assets import BLACK_LIST, TEMPORARY_ALLOWED_MARKETS


def unlisted(df):
    """
    Find markets tha are not listed on any age-control list.

    Parameters
    ----------
        df (pandas DataFrame): 24h market tickers dataset

    Returns
    ----------
        list
    """
    listedMarkets = api_age_allowed.markets() + api_age_denied.markets()

    return df[~df['Symbol'].isin(listedMarkets)]['Symbol'].to_list()

def allowtemp(denied):
    """
    Remove temporary allowed markets from denied list.

    Parameters
    ----------
        denied (list): list of markets
    """
    mask = np.isin(denied, TEMPORARY_ALLOWED_MARKETS, invert=True)
    denied = list(np.array(denied)[mask])

    return denied

def applyFilters(df):
    """
    Apply filter by type when they are active in configuration file.

    Parameters
    ----------
        df (pandas DataFrame): 24h market tickers dataset

    Returns
    ----------
        pandas DataFrame
    """
    if FILTER['INACTIVE']:
        df = refinetickers.inactiveMarkets(df)
    if FILTER['QUOTE_VOLUME']:
        df = refinetickers.filterQuoteVolume(df, QUOTE_ASSETS)
    if FILTER['PRICE']:
        df = refinetickers.filterPrice(df, QUOTE_ASSETS)
    if FILTER['AGE_DENIED']:
        markets = allowtemp(api_age_denied.markets())
        df = refinetickers.filterList(df, markets)
    if FILTER['BLACK_LIST']:
        markets = allowtemp(BLACK_LIST)
        df = refinetickers.filterList(df, markets)
    if FILTER['TIME_OUT_OF_RANGE']:
        df = refinetickers.filterOutOfRange(df)
    if FILTER['MATCH_KUCOIN_BASE_ASSETS']:
        df = refinetickers.matchKucoinBaseAssets(df)
    if FILTER['LAVERAGE_TOKENS']:
        df = refinetickers.removeLaverageTokens(df)

    return df

def explore(df):
    """
    Apply filters to markets to reduce the amount of posible markets to trade.

    Parameters
    ----------
        df (pandas DataFrame): 24h market tickers dataset

    Returns
    ----------
        list
    """
    newAllowed, newDenied = [], []
    denyObject, allowObject = api_age_denied.loadObject(), api_age_allowed.loadObject()

    df = arrangetickers.includeTradable(df, exinfo_read.binanceSymbols())
    df = arrangetickers.includeAssets(df, QUOTE_ASSETS)
    df = arrangetickers.includeCloseTimeLag(df)

    df = applyFilters(df)

    for market in unlisted(df):
        status, response = Binance.marketKlines(market, '1d')
        if status == 200:
            age = len(response)
            if age > ASSET_AGE_TH:
                api_age_allowed.addMarket(allowObject, market)
                newAllowed += [market]
            else:
                api_age_denied.addMarket(denyObject, market, age)
                newDenied += [market]

    df = refinetickers.filterList(df, newDenied)

    newDenied and api_age_denied.write(denyObject)
    newAllowed and api_age_allowed.write(allowObject)

    topObject = api_top_markets.loadObject()
    topMarkets = df['Symbol'].to_list()

    api_top_markets.replaceMarkets(topObject, topMarkets)
    api_top_markets.write(topObject)

    return topMarkets

def marketsRestart(top, running):
    """
    Find out if some new top markets found during exploration are not currently running.
    Returns a flag indicating if strategy needs to be restarted to process new markets.

    Parameters
    ----------
        top (list): recently found top markets.
        running (list): current market's sniffers being analyized.

    Returns
    ----------
        bool
    """
    flag = bool(np.count_nonzero(np.isin(top, running) == False))

    return flag

def classification(top):
    """
    Retrieve all active markets and construct a list of unique markets
    consisting in active markets and new-found top markets.

    Active Markets: markets that have an active trade (a record already exists).
    Inspecting Markets: new found markets that are still in inspecting stage (only exist in memory).

    Parameters
    ----------
        top (list): names of recently found top markets.

    Returns
    ----------
        (list, list, list): (markets, active, inspecting)
    """
    active = sniff_api.listActive()
    markets = list(np.unique(np.concatenate([top, active])))

    mask = np.isin(top, active, invert=True)
    inspecting = list(np.array(top)[mask])

    return (markets, active, inspecting)
