## __DIRECTORIES__

##
# Path to store binary files related to exchange information updated every 24hrs
# @var=string
##
exInfoPath = 'bin/exinfo/binance'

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
modelsFolder = 'bin/models'

##
# Directory to store base indicator information
# @var=string
##
baseIndicatorsFolder = 'bindicator'

##
# Directory to store usefull json objects
# @var=string
##
jsonObjectsFolder = 'jsonobjects'

##
# Directory to store DFs for future analysis or statistics
# @var=string
##
analysisDfsFolder = 'tools/dfs/analysis'

##
# Directory to store temporary sniff data (ns info from sniffClass) while app is automatically restarting (Top Finding)
# @var=string
##
tempBinSniffDataFolder = 'bin/temp/sniff/data'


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
# Quote assets to include for trading
# @var=list
##
quoteAssets = ['BTC','BNB', 'ETH', 'BUSD']

##
# Price threshold for a asset per quoteAsset
# to filter them below this price when finding topassets
# @var=dict
##
assetPriceThreshold = {
                        'BTC' : 0.00000079,
                        'BNB' : 0.000007,
                        'ETH' : 0.000001, # 0.0000007
                        'USDT': 0.009,    # 0.0007
                        'BUSD': 0.0004    # 0.0007
                      }

## __TRADE__

##
# Amount to trade per quote asset
# @var=dict
##
tradeAmount = {
               'BTC' : 0.00417, #0.00393, 0.00370  0.00339  0.00329  0.00301
               'BNB' : 1.41454, #1.33333, #1.29450, 1.25679  1.22019  1.18465
               'ETH' : 0.12319, #0.11612, #0.11274, 0.10946  0.10627  0.10317
               'USDT': 156,     #152  143  139  135
               'BUSD': 50 #215      #209  203  197  175  164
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
# Minimun margin to consider taking a profit
# @2.8%
# @var=float
# 0.028 works great for fast trading, holding up to 3 days in average -> keep this as the default
# 0.030 testing 3% to increase profit, holding time still unkown
# 0.035 -> 0.038 took too much time to complete, also test was during bearish market
##
profitMargin = 0.025

##
# Increment during recursive target calculation in orderparams
# @0.2%
# @var=float
##
stdProfitInc = 0.002

##
# Stop Loss increment for each time the trade reaches a new target
# @3.0%
# @var=float
##
fixedTrailStopMargin = 0.03

##
# Dynamic trailing stop margin, it increments each time the trade reaches a new target
# to give margin to continue trailing.
# @var=list
##
dynamicTrailStopMargin = [0, 0.018, 0.025, 0.03, 0.035] # [0, 0.02,0.025,0.03,0.035]

##
# Percent to set a stoploss for the trade, bought price as reference
# @3.0%
# @var=float
##
stopLossMargin = 0.03

##
# Percent to set dragback limit for the trade, stoploss as reference
# @3.0%
# @var=float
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
sMODE = 'WAIT_LIMIT' #'WAIT_MARKET'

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
# LIQUIDATE sells at market price onces drag back is reached
# WAIT_FOR_TARGET does nothing when drag back is reached
# HOLD opens a limit order to sell at target price when it is reached
# MITIGATE opens an OCO order to try to sell at a higher pricer but could sell at lower price if price is dropping
# @var=tuple
##
dragBackExitAllowedMode = (
                            'LIQUIDATE',
                            'WAIT_FOR_TARGET',
                            'HOLD_IMMEDIATELY',
                            'HOLD_WHEN_EXPIRE',
                            'MITIGATE_IMMEDIATELY',
                            'MITIGATE_WHEN_EXPIRE'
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

