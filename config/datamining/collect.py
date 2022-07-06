# #
# Number of ticker-frames to complete one analysis window
# default 6
# @var=int
# #
WINDOW_FRAMES_QTY = 3

# #
# Time in seconds for the duration of each frame. New ticker data every x amount of seconds
# default 3600 (1hrs)
# @var=int
# #
FRAME_DURATION =  3600

# #
# Threashold to consider a buy position
# default 0.03 (3%)
# @var=float
# #
BUY_MOVE_TH = 0.03

# #
# Threashold to consider a sell position
# default -0.06 (-6%)
# @var=float
# #
SELL_MOVE_TH = -0.06

# #
# Range to consider a flat move.
# default (-3%, 2%)
# @var=list
# #
FLAT_MOVE_TH = [-0.03, 0.02]

# #
# Movements to detect to store market's klines data
# default ['buy', 'sell', 'flat']
# @var=list
# #
MARKET_MOVES = ['buy', 'sell']

# #
# Intervals to store for further analysis. [interval, limit (amount of records)]
# default [3m, 1000], [1d, 1000]
# @var=nested lists
# #
COLLECT_INTERVALS = [['3m', 1000], ['1d', 1000]]

# #
# Reduce the amount of klines stored for flat markets by randomly choosing some of them
# @var=int
# #
FLAT_MARKETS_QTY = 15
