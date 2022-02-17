##
# To digest MACD indicator
# @var=tuple
##
MACD_FLAG_LEVELS = (5, 4, 3, 2, 1)

##
# To digest RSI indicator
# @var=tuple
##
RSI_FLAG_LEVELS = (7, 6, 5, 4, 3, 2, 1)

##
# Important intervals
# @var=string
##
TRADE_INTERVAL = '3m'
UPPER_INTERVAL = '15m'

##
# All intervals needed for predicting and trading
# @var=tuple
##
ALL_INTERVALS = ('3m', '15m')

##
# Long time intervals considered useful for training modeles
# @var=list
##
BASE_INTERVALS = ['1w']

##
# Conversion sample time
# @var=string
##
RESAMPLE_TIME = '15min'
