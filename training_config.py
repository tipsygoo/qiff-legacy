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

## __STRATEGY__

##
# Threshold for number of klines before expiration
# base interval * klTh (30m * 12 = 360m => 6h)
# @var=int
##
klTh = 120


## __TRAINING__

##
# How to process data when finding trading points
# Dynamic Trail 'dtrail'
# Fixed Trail 'ftrail'
# ['ftrail', 'dtrail']
# @var=list
##
digestTrailType = ['dtrail', 'ftrail']

##
# Start analyzing data after starting idx to have enough data for indicators calculation
# @var=int
##
startingIdxToComputeIndicators = 100

##
# Threashold to tag a trade point as trailing
# @var=int
##
percentThForTrailing = 3.5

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

