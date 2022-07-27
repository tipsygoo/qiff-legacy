import numpy as np

from binance import Binance

from filesystem.io import writeJson

from dataframe.processing import refinetickers, arrangetickers

from controllers.assets import api_age_allowed, api_age_denied, api_top_markets

from controllers.sniffers.sniff import api_sniff
from controllers.sniffers.sniff_exchange import api_sniff_exchange_update


from exchange.binance import exinfo

from config.cft.directories import ACTIVE_SNIFF_PATH

from config.cft.assets import QUOTE_ASSETS
from config.cft.assets import FILTER, ASSET_AGE_TH
from config.cft.assets import BLACK_LIST, TEMPORARY_ALLOWED_MARKETS


def unlistedMarkets(df):
    """
    Find new markets tha are not still listed on any control list.

    Args:
        df (pandas DataFrame): 24h market tickers dataset

    Returns:
        list
    """
    allowedMarkets = api_age_allowed.markets()

    return df[~df['Symbol'].isin(allowedMarkets)]['Symbol'].to_list()

def allowTemp(denied):
    """
    Remove temporary allowed markets from denied list

    Args:
        denied (list): list of markets
    """
    for market in TEMPORARY_ALLOWED_MARKETS:
        if market in denied:
            denied.remove(market)

    return denied

def applyFilters(df):
    """
    Apply filter by type when they are active in configuration file.

    Args:
        df (pandas DataFrame): 24h market tickers dataset

    Returns:
        pandas DataFrame
    """
    df = refinetickers.keepTradableMarkets(df) if FILTER['INACTIVE'] else df
    df = refinetickers.filterPrice(df, QUOTE_ASSETS) if FILTER['PRICE-TH'] else df
    df = refinetickers.filterLowQuoteVolume(df, QUOTE_ASSETS) if FILTER['LOW-QUOTE-VOLUME'] else df
    df = refinetickers.filterList(df, allowTemp(BLACK_LIST)) if FILTER['BLACKLIST'] else df
    df = refinetickers.filterList(df, allowTemp(api_age_denied.markets())) if FILTER['AGE-DENIED'] else df
    df = refinetickers.filterOutOfRange(df) if FILTER['CTIME-RANGE'] else df

    return df

def explore(df):
    """
    Apply filters to markets to reduce the amount of posible markets to trade.

    Args:
        df (pandas DataFrame): 24h market tickers dataset
    """
    newAllowed, newDenied = [], []
    denyObject, allowObject = (api_age_denied.loadObject(), api_age_allowed.loadObject())

    df = arrangetickers.includeTradable(df, exinfo.symbols())
    df = arrangetickers.includeAssets(df, QUOTE_ASSETS)
    df = arrangetickers.includeCtimeOut(df)
    df = applyFilters(df)

    for market in unlistedMarkets(df):
        response, submitFlag = Binance.GetKlines(market, '1d')

        if submitFlag:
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

def dumpNewTopsSniffers(tops):
    """
    Construct and save new sniffers registers.
    Active sniffers are removed from top list before creating new register.

    Args:
        tops (list): list of new top markets
    """
    active = api_sniff.listActive()
    newTops = tops[np.logical_not(np.isin(np.array(tops), active))] if tops and active else tops

    for market in newTops:
        sniffObject = api_sniff.construct(market)
        sniffObject[market] = api_sniff_exchange_update.filters(sniffObject[market], exinfo.marketFilters(market))
        sniffObject[market] = api_sniff_exchange_update.precision(sniffObject[market], exinfo.marketPrecision(market))

        writeJson(ACTIVE_SNIFF_PATH, market + '.json', sniffObject)
