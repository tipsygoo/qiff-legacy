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

##
# Threshold for number of klines before expiration
# base interval * klTh (30m * 12 = 360m => 6h)
# @var=int
##
klTh = 120

