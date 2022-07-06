# #
# Price-related indicators
# var=dict
# #
PRICE_INDI = {'Close Price' : 'nCPRICE', 'BBAND UP' : 'nBBUP', 'BBAND MID' : 'nBBMID', 'BBAND LOW' : 'nBBLOW'}

# #
# Non zero-centered indicators
# var=dict
# #
INDEX_INDI = {'RSI7' : 'nRSI7', 'TRANGE' : 'nTRANGE'}

# #
# Zero-centered indicators
# var=dict
# #
CYCLIC_INDI = {'MACD' : 'nMACD', 'MACD SIGNAL' : 'nMACD SIG', 'MOM' : 'nMOM', 'ADOSC' : 'nADOSC'}

# #
# Helpful patterns
# var=dict
# #
PATTERNS = {
    # 'DOJI':'DOJI', 'LONGLEGGEDDOJI':'LONGLEGGEDDOJI', 'BELTHOLD':'BELTHOLD',
    # 'CLOSINGMARUBOZU':'CLOSINGMARUBOZU', 'SHORTLINE':'SHORTLINE', 'MARUBOZU':'MARUBOZU',
    # 'SPINNINGTOP':'SPINNINGTOP'
    }

# #
# Alternative metrics trace back n. The amount of points used to calculate the alternative metrics
# var=dict
# #
ALT_METRICS_TBN = {'nMOM STD' : 96, 'nMOM MEAN' : 96}

# #
# Alternative Standard Deviation metrics to explore as features
# var=dict
# #
ALT_STD_METRICS = {'MOM' : 'nMOM STD'}

# #
# Alternative Standard Deviation metrics to explore as features
# var=dict
# #
ALT_MEAN_METRICS = {'MOM' : 'nMOM MEAN'}

# #
# Price-related indicators to track trails
# var=dict
# #
TRAIL_PRICE = {'Close Price' : 'nCPRICE'}

# #
# Non zero-centered indicators to track trails
# var=dict
# #
TRAIL_INDEX = {'RSI7' : 'nRSI7'}

# #
# Zero-centered indicators to track trails
# var=dict
# #
TRAIL_CYCLIC = {'MACD' : 'nMACD'}

# #
# Number of datapoints to trace-back before a specific tradepoint
# var=int
# #
TRAIL_TIMES = 8

# #
# Features' values below this threashold are considered Nan values.
# var=int
# #
NORM_TRAILPNT_HEADROOM = 40
