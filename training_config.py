## __DIRECTORIES__

##
# Compact sniff directory
# @var=string
##
csniffersFolder = 'training/csniffers'

##
# Active sniff directory
# @var=string
##
csniffActiveFolder = 'training/csniffers/active'

##
# Training csniff target directory
# @var=string
##
csniffTargetFolder = 'training/csniffers/target'

##
# Path to save dataframes during data consolidation 
# @var=string
##
dataConsolidationFolder = 'training/data/consolidation/dfs'

##
# Models directory path to use during backtesting data
# @var=string
##
backtestModelFolder = 'training/modeling/backtest/model'

##
# Trade model to use during backtesting data
# @var=string
##
modelName = '[RFC 0.88p,0.72p]_ALL_20210310 001620'

##
# Trail model to use during bactesting data
# @var=string
##
trailModelName = 'TRAIL2[RFC 0.73p,0.69p]_ALL_TRAIL2_20210310 001623'

##
# Training Intervals
# Intervals to log for further analysis and model training
# @var=list
##
trainingIntervals = ['3m', '5m', '15m']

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
profitMargin = 0.03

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

## __STRATEGY__

##
# Threshold for number of klines before expiration
# base interval * klTh (30m * 12 = 360m => 6h)
# @var=int
##
klTh = 120

## __BACKTEST__

##
# Number of folders to use during backtesting
# @var=int
##
amountOfTestFolders = 30

##
# Lower index to randomly choose folders during backtesting
# @var=int
##
randomFolderLowerIndex = 0

##
# Number of test points to use during backtesting
# @var=int
##
amountOfTestPoints = 15

##
# Lower index to randomly choose trade points during backtesting
# @var=int
##
randomTestPointLowerIndex = 100

