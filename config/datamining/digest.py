# #
# Interval for klines to use to find tradepoints
# @var=str
# #
TRADEPOINT_KLINT = '3m'

# #
# Tradepoints headers to create dataframes with relevant points
# @var=dict
# #
POINTS_HEADERS = {
  'buy' : ['buy','trail1','trail2','trail3'],
  'loss': ['loss','trail1','trail2','trail3'],
  'sell': ['out'],
  'flat': ['end']
}

# #
# Classification descriptors for tradepoints
# @var=list
# #
TRADEPOINT_CLASS = ['buy', 'sell', 'buy-loss', 'sell-loss', 'flat']

# #
# Intervals for computing features for classification
# Base indicator is 3m
# Upper indicators are used for price normalization
# Older data has 15m klines, newer data has 1d klines
# @var=list
# #
KLINT_FEATURES = ['3m', '15m', '1d']

# #
# Number of factors (times) a trade can be incremented to reach a better target
# @var=list
# #
TRAIL_FACTOR = [1,2,3,4]

# #
# Trail stop margin for each trail factor, only for buy orders
# @var=list
# #
TRAIL_STOP_MARGIN = [-0.03, -0.03, -0.028, -0.024] #[-0.03, -0.03, -0.025, -0.02] #[-0.03, -0.025, -0.02, -0.018]

# #
# Margin to consider a buy trade in profit
# default 3%
# @var=float
# #
BUY_MARGIN = 0.03

# #
# Margin to consider a sell trade in profit
# default -6%
# @var=float
# #
SELL_MARGIN = -0.06

# #
# Stop margin for sell orders
# default 3%
# @var=float
# #
SELL_STOP_MARGIN = 0.03

# #
# Sell margin reduction factor, needed when not buys are found.
# default 2
# @var=int
# #
SM_REDOX_FACTOR = 2

# #
# Range to consider a market movement flat
# @var=list
# #
FLAT_MARGINS = [-0.01, 0.01]

# #
# Max wait time to get profit
# int->bins->12h (int*bins/60) for kl3m
# default 240, 120 for LVGT
# @var=int
# #
BUY_MAX_WAIT = 240

# #
# Max wait time to get profit
# int->bins->6h (int*bins/60) for kl3m
# @var=int
# #
SELL_MAX_WAIT = 120

# #
# Min size of a window to test if it is flat
# int->bins->3h (int*bins/60) for kl3m
# @var=int
# #
FLAT_MIN_DURATION = 60

# #
# Remove found buy points during high amplitude event
# @var=bool
# #
FILTER_BUYINS_HIGHAMP = True

# #
# Remove buys that are above the reference indicator
# @var=bool
# #
FILTER_BUYINS_ABOVE = True

# #
# Standard deviation factor used to consider a high amplitude event
# between 1 and 2 [1, 2]
# @var=float
# #
AMP_STD_FACTOR = 1.3

# #
# Remove found sell points during high amplitude event
# @var=bool
# #
FILTER_SELLINS_HIGHAMP = False

# #
# Remove sells that are below the reference indicator
# @var=bool
# #
FILTER_SELLINS_BELOW = True

# #
# Min distance between sell loss points and sell points 
# Based on an interval of 3m, total duration is 30min
# default 5
# @var=int
# #
SELL_LOC_DISTANCE = 5

# #
# Names for each file in which merged data will be stored
# var=dict
# #
MERGE_FILES = {'points' : 'tradepoints', 'trade' : 'features', 'trail' : 'trails'}
