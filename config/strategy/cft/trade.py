# #
# Interval used to calculate market's features to predict trades.
# @var=string
# #
TRADE_INTERVAL = '3m'

# #
# Minimun margin to consider taking a profit.
# @var=float
# #
PROFIT_MARGIN = 0.028

# #
# Maximun amount of profit for a trail order.
# @var=float
# #
MAX_TRAIL_PROFIT_MARGIN = 0.12

# #
# Percent to set stoploss threshold.
# @var=float
# #
STOPLOSS_MARGIN = 0.03

# #
# Percent to set dragback threshold.
# @var=float
# #
DRAGBACK_MARGIN = 0.06

# #
# Increment during recursive target calculation in orderparams
# Default 0.2%
# @var=float
# #
STD_PROFIT_INC = 0.002

# #
# Stop Loss increment for each time the trade reaches a new target
# @3.0%
# @var=float
# #
FIXED_TRAIL_STOP_MARGIN = 0.03

# #
# Max trail factor to compute stop losses and trail target.
# @var=int
# #
MAX_TRAIL_FACTOR = 3

# #
# Dynamic trailing stop margin, it increments each time the trade reaches
# a new target to give margin to continue trailing.
# @var=list
# #
DYNAMIC_TRAIL_STOP_MARGIN = [0.03, 0.025, 0.02, 0.018]
