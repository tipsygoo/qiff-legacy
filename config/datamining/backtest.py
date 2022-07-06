# #
# Number of markets for backtesting
# @var=int
# #
AMOUNT_OF_BACKTEST_MARKETS = 500

# #
# Number of backtest points for each market
# @var=int
# #
AMOUNT_OF_BACKTEST_POINTS = 10

# #
# Lower index to randomly choose backtest points
# @var=int
# #
BACKTEST_LOWER_IDX = 120

# #
# Upper index differential to randomly choose backtest points
# @var=int
# #
BACKTEST_UPPER_IDX_DIFF = 150

# #
# Features needed to feed trade model
# @var=list
# #
TRADE_MODEL_FEATURES = [
    'nCPRICE', 'nBBUP', 'nBBMID', 'nBBLOW', 'nRSI7', 'nTRANGE',
    'nMACD SIG','nMOM', 'nADOSC', 'nMOM STD', 'nMOM MEAN',
    'nMACD-0', 'nMACD-1', 'nMACD-2', 'nMACD-3', 'nMACD-4',
    'nMACD-5', 'nMACD-6', 'nMACD-7', 'nMACD-8'
    ]

# #
# Features needed to feed trail model
# @var=list
# #
TRAIL_MODEL_FEATURES = [
    'nCPRICE-0', 'nCPRICE-1', 'nCPRICE-2', 'nCPRICE-3', 'nCPRICE-4', 'nCPRICE-5', 'nCPRICE-6', 'nCPRICE-7', 'nCPRICE-8',
    'nRSI7-0', 'nRSI7-1', 'nRSI7-2', 'nRSI7-3', 'nRSI7-4', 'nRSI7-5', 'nRSI7-6', 'nRSI7-7', 'nRSI7-8',
    'nMACD-0', 'nMACD-1', 'nMACD-2', 'nMACD-3', 'nMACD-4', 'nMACD-5', 'nMACD-6', 'nMACD-7', 'nMACD-8',
    'nTRANGE', 'nMOM', 'nMOM STD', 'nMOM MEAN'
    ]

# #
# Folder containing dumped models
# @var=str
# #
MODEL_DUMP = '20220621 234900'

# #
# File name for the trade model to test
# @var=str
# #
TRADE_MODEL = 'trade_rfc_20220630_165933'

# #
# File name for the trail model to test
# @var=str
# #
TRAIL_MODEL = 'trail_rfc_20220630_171020'

# #
# Buy margin limits to config backtest script
# @var=tuple
# #
BUY_MARGIN_RANGE = (0.01, 0.035)

# #
# Buy stoploss limits to config backtest script
# @var=tuple
# #
BUY_STOP_RANGE = (-0.01, -0.04)

# #
# Buy max wait limits to config backtest script
# @var=tuple
# #
BUY_WAIT_RANGE = (240, 480)

# #
# Sell margin limits to config backtest script
# @var=tuple
# #
SELL_MARGIN_RANGE = (-0.01, -0.06)

# #
# Sell stoploss limits to config backtest script
# @var=tuple
# #
SELL_STOP_RANGE = (0.01, 0.04)

# #
# Sell max wait limits to config backtest script
# @var=tuple
# #
SELL_WAIT_RANGE = (240, 480)
