##
# Asset to use to get market prices for all quote assets
# @var=string
##
DVG_PRICE_REF_QUOTE_ASSET = 'USDT'

##
# Assets to inspect for divergence. Must have free balance in wallet to trade
# @var=list
##
DVG_QUOTE_ASSETS = ['BTC', 'BNB', 'ETH', 'BUSD', 'USDT']

##
# Assets wich don't need to be converted to compare prices.
# They must be included in DVG_QUOTE_ASSETS list as well.
# @var=list
##
DVG_STABLE_COINS = ['BUSD', 'USDT']
