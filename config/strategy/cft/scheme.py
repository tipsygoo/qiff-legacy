# #
# Activate sweep analysis
# @var=bool
# #
SWEEP_ANALYSIS = True

# #
# Total amount of simultaneous sniffers to analyze when sweep analysis is active
# @var=int
# #
SIMULTANEOUS_SNIFFERS = 3

# #
# Duration in seconds for each frame when sweep analysis is active
# @var=int
# #
SWEEP_FRAME_DURATION = 10

# #
# Indicates if an active trade expires
# @var=Bool
# #
TRADE_EXPIRES = False

# #
# Number of hours to wait before an active trade is considered expired.
# @var=int
# #
EXPIRATION_TH = 6

# #
# Execution mode for base orders.
# @var=string
# #
BASE_ORDER_EXE_MODE = 'MARKET'

# #
# Execution mode for settlement orders.
# @var=string
# #
# SETTLEMENT_ORDER_EXE_MODE =  'LIMIT_WAIT'

# #
# Target exit mode.
# @var=string
# #
TARGET_EXIT_MODE = 'IMMEDIATE'

# #
# Stoploss exit mode.
# @var=string
# #
STOPLOSS_EXIT_MODE = 'NEVER'

# #
# Dragback exit mode.
# @var=string
# #
DRAGBACK_EXIT_MODE = 'NEVER'
