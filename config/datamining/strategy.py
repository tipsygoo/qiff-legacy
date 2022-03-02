##
# Base interval to track during live trading
# @var=string
##
TRADE_INTERVAL = '3m'

##
# How to process data when finding trading points
# Dynamic Trail 'dtrail'
# Fixed Trail 'ftrail'
# ['ftrail', 'dtrail']
# @var=list
##
DIGEST_TRAIL_TYPE = ['dtrail', 'ftrail']

##
# Start analyzing indicators from this index
# @var=int
##
INDI_IDX_SHIFT = 100

##
# Threashold to tag a trade point as a trailing trade
# @var=int
##
TRAILING_PCT_TH = 0.04
