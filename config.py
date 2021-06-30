## __DIRECTORIES__

##
# Directory to store active sniffers
# @var=string
##
activeSniffFolder = 'sniffers/active'

##
# Folder to store all wrapped trades [sniff files]
# @var=string
##
wrappedSniffFolder = 'sniffers/wrapped'

##
# Directory to store models 
# @var=string
##
modelsFolder = 'models'

##
# Directory to store base indicator information
# @var=string
##
baseIndicatorsFolder = 'bindicator'

##
# Dicretory to store usefull json objects
# @var=string
##
jsonObjectsFolder = 'jsonobjects'

## __INDICATORS__

##
# To digest MACD indicator
# @var=tuple
##
macdFlagLevels = (5, 4, 3, 2, 1)

##
# To digest RSI indicator
# @var=tuple
##
rsiFlagLevels = (7, 6, 5, 4, 3, 2, 1)

## __MARKETS__

##
# Reference market use to help predict trade
# @var=string
##
baseMarket = 'BTCUSDT'

## __ASSETS__

##
# Quote assets to include during trading
# @var=list
##
quoteAssets = ['BNB', 'USDT']

##
# Price threshold for a asset per quoteAsset
# to filter them below this price when finding topassets
# @var=dict
##
assetPriceThreshold = {
                        'BTC' : 0.00000099,
                        'USDT': 0.0009,
                        'BNB' : 0.000009,
                        'ETH' : 0.000009
                      }

## __TRADE__

##
# Amount to trade per quote asset
# @var=dict
##
tradeAmount = {
               'BTC' : 0.00099,
               'USDT': 25,
               'BNB' : 0.72,
               'ETH' : 0.02
              }

##
# Important intervals
# @var=string
##
tradeInterval = '3m'
upperInterval = '15m'
baseInterval  = '1w'

##
# Conversion sample time
# @var=string
##
reSampleTime = '15min'

##
# All intervals needed for predicting and trading
# @var=tuple
##
allIntervals = ('3m', '15m')

##
# Long time intervals considered useful for training modeles
# @var=list
##
baseIntervals = ['1w']

## __ORDER PARAMS__

##
# Binance trading fee
# BNB discount @0.075%
# @var=float
##
tradingFee = 0.00075

##
# Minimun margin to consider taking a profit during a trade
# @3.5%
# @var=float
##
profitMargin = 0.025 # 0.038 # 0.035  # test increment to  => 0.038

##
# Increment during recursive target calculation in orderparams
# @0.2%
# @var=float
##
stdProfitInc = 0.002

##
# Dynamic trailing stop margin, it increments each time the trade reaches a new target
# to give margin to continue trailing.
# Originally fixed margin @3.0%, @var=int, 0.03
# @var=list
##
trailStopMargin = [0, 0.018,0.025,0.03,0.035] # [0, 0.02,0.025,0.03,0.035]

##
# Percent to set a stop loss for the trade, bought price as reference
# @3.0%
# @var=int
##
stopLossMargin = 0.03

##
# Percent to set the drab back limit for the trade, stop loss as reference
# @3.0%
# @var=int
##
dragBackMargin = 0.03

## __SWIPING SNIFFERS__

##
# Sniffer swiping strategy activation
# @var=bool
##
swipingActive = True

##
# Total amount of simultaneous sniffers to analyze at the same time. Dependant of computer power
# @var=int
##
simultaneousSniffers = 3

## __STRATEGY__

##
# Time to wait for next top markets exploration, in seconds
# @var=int
##
topFinderWaitTime = 3600  # quick test 300

##
# Indicates if an active trade expires by klTh
# @var=Bool
##
expireByKlCount = False

##
# Threshold for number of klines before expiration
# base interval * klTh (30m * 12 = 360m => 6h)
# @var=int
##
klTh = 500

##
# Mode configuration to buy and sell
# @var=string
##
bMODE = 'MARKET'
sMODE = 'WAIT_MARKET'

##
# Allowed trade modes
# @var=dict
##
tradeMode = {
             'BUY' : ('LIMIT', 'MARKET'),
             'SELL' : ('LIMIT_WAIT', 'WAIT_MARKET', 'WAIT_LIMIT')
            }

##
# Exit mode for each threshold
# @var=string
##
targetExitMode = 'IMMEDIATE'
stopLossExitMode = 'NEVER'
dragBackExitMode = 'HOLD_IMMEDIATELY'

##
# Allowed take profit modes
# @var=tuple
##
targetExitAllowedMode = ('IMMEDIATE', 'TRAIL', 'PREDICT_TRAIL')

##
# Allowed stop loss modes
# @var=tuple
##
stopLossExitAllowedMode = ('WHEN_EXPIRE', 'NEVER')

##
# Allowed drag back modes
# @var=tuple
##
dragBackExitAllowedMode = (
                            'LIQUIDATE',
                            'MITIGATE_IMMEDIATELY',
                            'MITIGATE_WHEN_EXPIRE',
                            'HOLD_IMMEDIATELY',
                            'HOLD_WHEN_EXPIRE'
                          )

##
# Buy and sell orders status reference
# @var=tuple
##
buyStatus = (
             'NOT_SET',
             'PREDICTED',
             'PARAMS_SET',
             'OPENED',
             'FILLED',
             'REJECTED/EXPIRED'
            )

sellStatus = (
              'NOT_SET',
              'TARGET_SET',
              'OPENED/SNIFFING',
              'FILLED',
              'REJECTED/EXPIRED',
              'CANCEL_SUBMITTED',
              'CANCEL_CONFIRMED',
              'TRADE_INFO_LOGGED',
              'PARAMS_RESET',
              'REOPENED'
             )

##
# Trade status reference
# @var=tuple
##
tradeStatus = (
                'INSPECTING',
                'PREDICTED',
                'LOGGING',
                'FINISHED'
              )

