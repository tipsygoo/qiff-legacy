## __DIRECTORIES__

##
# Directory to store all closed signales
# @var=string
##
SIGNALS_FOLDER = 'signals'

##
# Directory to store active signales
# @var=string
##
ACTIVE_SIGNAL_PATH = 'signals/active'


## __ASSETS__

##
# Asset to use to get market prices for all quote assets
# @var=string
##
DVG_PRICE_REF_QUOTE_ASSET = 'USDT'

##
# Assets to inspect for divergence. Must have free balance in wallet to trade
# @var=list
##
DVG_QUOTE_ASSETS = ['BTC', 'BNB', 'ETH', 'BUSD', 'USDT']

##
# Assets wich don't need to be converted to compare prices.
# They must be included in DVG_QUOTE_ASSETS list as well.
# @var=list
##
DVG_STABLE_COINS = ['BUSD', 'USDT']

##
# Minimun margin to consider a signal profitable
# @1.7%
# @var=float
##
DVG_PROFIT_MARGIN = 0.017

## __TRADE__

##
# Amount to trade per quote asset
# @var=dict
##
DVG_TRADE_AMOUNT = {
                    'BTC' : 0.00067879,
                    'BNB' : 0.06648936,
                    'ETH' : 0.01012966,
                    'USDT': 25,
                    'BUSD': 25
                   }

## __STRATEGY__

##
# Buy and sell orders status reference
# @var=tuple
##
ORDER_STAGE = (
              'NOT_SET',
              'PARAMS_SET',
              'OPENED',
              'FILLED',
              'REJECTED/EXPIRED',
              'CANCEL_ORDER',
              'CANCEL_CONFIRMED',
              )

TEST_STAGE = (
              'BUY_PARAMS',
              'SELL_PARAMS',
              'SWAP_PARAMS',
              'COMPLETE'
              )

##
# Trade status reference
# @var=tuple
##
TRADE_STAGE = (
               'TEST_PARAMS',
               'SWAP',
               'BUY',
               'SELL',
               'MERGE',
               'COMPLETE'
               )
