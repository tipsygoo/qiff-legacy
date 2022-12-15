# #
# Interval used to calculate sentiment index.
# @var=str
# #
LOOKAHEAD_INTERVAL = '1h'

# #
# Markets used to construct the index.
# @var=list
# #
UP_LVGT_MARKETS = ['ADAUPUSDT', 'DOTUPUSDT', 'LINKUPUSDT',  'XRPUPUSDT']

# #
# Markets used to construct the index.
# @var=list
# #
DOWN_LVGT_MARKETS = ['ADADOWNUSDT', 'DOTDOWNUSDT', 'LINKDOWNUSDT', 'XRPDOWNUSDT']

# #
# Weight used to compute index for each laveraged up token.
# @var=dict
# #
UP_LVGT_WEIGHT = {
    'ADAUPUSDT': 0.25,
    'DOTUPUSDT': 0.25,
    'LINKUPUSDT': 0.25,
    'XRPUPUSDT': 0.25
}

# #
# Weight used to compute index for each laveraged down token.
# @var=dict
# #
DOWN_LVGT_WEIGHT = {
    'ADADOWNUSDT': 0.25,
    'DOTDOWNUSDT': 0.25,
    'LINKDOWNUSDT': 0.25,
    'XRPDOWNUSDT': 0.25
}

# #
# Number of points to trace back and compute prime markets' VOL ADOSC std.
# @var=int
# #
ADOSC_STD_BACKTRACE = 72

# #
# Threashold to filter out disruption points according to prime markets' VOL ADOSC std.
# @var=float
# #
ADOSC_STD_TH = 0.09

# #
# When true index dataframes per market type will be dumped as csv files.
# @var=bool
# #
LOG_DISRUPTION = False
