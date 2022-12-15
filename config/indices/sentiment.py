# #
# Interval used to calculate sentiment index.
# @var=str
# #
SENTIMENT_INTERVAL = '1w'

# #
# Markets used to construct the index.
# @var=list
# #
PRIME_MARKETS = ['BNBUSDT', 'BTCUSDT', 'ETHUSDT']

# #
# Weight used to compute index for each prime market.
# @var=dict
# #
PRIME_WEIGHT = {
    'BNBUSDT': 0.25,
    'BTCUSDT': 0.50,
    'ETHUSDT': 0.25
}
