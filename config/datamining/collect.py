##
# Number of ticker-frames to complete one analysis window
# Default 3
# @var=int
##
WINDOW_FRAMES_QTY = 3

##
# Time in seconds for the duration of each frame. New ticker data every x amount of seconds
# Default 3600 (1hrs)
# @var=int
##
FRAME_DURATION =  3600

##
# Threashold to consider a buy position
# Default 0.03 (3%)
# @var=float
##
BUY_POSITION_TH = 0.03

##
# Threashold to consider a sell position
# Default -0.06 (-6%)
# @var=float
##
SELL_POSITION_TH = -0.06

##
# Range to consider a flat move
# Default (-3%, 2%)
# @var=tuple
##
FLAT_MOVE_TH = [-0.03, 0.02]

##
# Intervals to store for further analysis. [interval, limit (amount of records)]
# Default [3m, 100], [1d, 500]
# @var=nested lists
##
COLLECT_INTERVALS = [['3m', 1000], ['1d', 500]]

##
# Categories to store klines depending on the trade type detected
# @var=tuple
##
KLINES_CAT = ['buy', 'sell', 'flat']

##
# Reduce the amount of klines stored for flat markets by randomly choosing some of them
# @var=int
##
FLAT_MARKETS_QTY = 15
