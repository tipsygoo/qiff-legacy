from collections import namedtuple

Ths = namedtuple('Ths', ['low', 'high'])

# #
# Number of days in exchange before moving asset to allow list.
# @var=int
# #
ASSET_AGE_TH = 180

# #
# Permited seconds for ticker closetime to be behind current time. For TIME_OUT_OF_RANGE filter.
# @var=int
# #
PERMITTED_CLOSETIME_LAG = 240

# #
# Quote assets to include for trading.
# @var=list
# #
QUOTE_ASSETS = ['ETH'] #['BTC', 'BNB', 'ETH', 'BUSD', 'USDT']

# #
# Amount to trade per quote asset for buy orders.
# @var=dict
# #
TRADE_AMOUNT = {
    'BTC' : 0.00217, #0.00417,
    'BNB' : 1.41454,
    'ETH' : 0.06, #0.12319,
    'USDT': 156,
    'BUSD': 50,
}

# #
# Base assets available for selling.
# @var=list
# #
BASE_ASSETS = [] #['ADA', 'BTC', 'BNB', 'DASH', 'ETC', 'ETH', 'LTC', 'MATIC', 'XLM']

# #
# Amount to trade per base asset for sell orders.
# @var=dict
# #
BASE_TRADE_AMOUNT = {
    'ADA'  : 300,
    'BTC'  : 0.00417,
    'BNB'  : 1, 
    'DASH' : 0.5,
    'ETC'  : 4,
    'ETH'  : 0.12319,
    'LTC'  : 2,
    'MATIC': 300,
    'XLM'  : 500
}

# #
# Markets filter activation by type. When True, filter is applied to tickers dataframe.
# @var=dict
# #
FILTER = {
    'PRICE' : True,
    'INACTIVE' : True,
    'BLACK_LIST' : True,
    'AGE_DENIED' : True,
    'QUOTE_VOLUME' : True,
    'LAVERAGE_TOKENS': False,
    'TIME_OUT_OF_RANGE' : False,
    'MATCH_KUCOIN_BASE_ASSETS' : True,
}

# #
# Volume quantile threasholds per quote asset. Remove markets outside this range when finding new assets.
# @var=dict
# #
VOL_QUANTILES = {
    'BTC' : Ths(0.50, 0.75),
    'BNB' : Ths(0.25, 0.50),
    'ETH' : Ths(0.25, 0.50),
    'BUSD': Ths(0.35, 0.75),
    'USDT': Ths(0.33, 0.75),
    'DAI' : Ths(0.35, 0.75),
    'GBP' : Ths(0.35, 0.75),
    'EUR' : Ths(0.35, 0.75)
}

# #
# Price quantile threasholds per quote asset. Remove markets outside this range when finding new assets.
# @var=dict
# #
PRICE_QUANTILES = {
    'BTC' : Ths(0.75, 1.00),
    'BNB' : Ths(0.40, 1.00),
    'ETH' : Ths(0.50, 0.75),
    'BUSD': Ths(0.25, 1.00),
    'USDT': Ths(0.25, 1.00),
    'DAI' : Ths(0.25, 1.00),
    'GBP' : Ths(0.25, 1.00),
    'EUR' : Ths(0.25, 1.00)
}

# #
# Include markets to permanent exclude them from trading.
# @var=list
# #
BLACK_LIST = [
    'BUSDUSDT',
    'TUSDUSDT', 'TUSDBUSD',
    'USDCUSDT', 'USDCBUSD',
    'PAXUSDT', 'PAXBUSD',
    'GBPUSDT', 'GBPBUSD',
    'EURUSDT', 'EURBUSD',
    'AUDUSDT', 'AUDBUSD',

    'SKYBTC',

    'XRPBNB', 'XRPUSDT', 'XRPBTC', 'XRPETH',
    'TRXBNB', 'TRXUSDT', 'TRXBTC', 'TRXETH',
    'JSTBNB', 'JSTUSDT', 'JSTBTC', 'JSTETH',
    'DOGEBNB', 'DOGEUSDT', 'DOGEBTC', 'DOGEETH',
    'SHIBBNB', 'SHIBUSDT', 'SHIBBTC', 'SHIBETH',
    'RUNEBNB', 'RUNEUSDT', 'RUNEBTC', 'RUNEETH',

    # ASSETS IN LENDING
    # 'EOSBNB', 'EOSUSDT', 'EOSBTC', 'EOSETH',
    # 'LTCBNB', 'LTCUSDT', 'LTCBTC', 'LTCETH',
    # 'NEOBNB', 'NEOUSDT', 'NEOBTC', 'NEOETH',
    # 'ONTBNB', 'ONTUSDT', 'ONTBTC', 'ONTETH',
    # 'VETBNB', 'VETUSDT', 'VETBTC', 'VETETH',
    # 'XLMBNB', 'XLMUSDT', 'XLMBTC', 'XLMETH',
    # 'DASHBNB', 'DASHUSDT', 'DASHBTC', 'DASHETH',

    'ETHBNB', 'ETHUSDT', 'ETHBTC',
    'BETHETH', 'HEGICETH'
]

# #
# Add markets to temporary allow them for trading if they are black listed or denied by age.
# @var=list
# #
TEMPORARY_ALLOWED_MARKETS = []
