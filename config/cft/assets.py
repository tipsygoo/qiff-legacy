##
# Reference market use to help predict trade
# @var=string
##
BASE_MARKET = 'BTCUSDT'

##
# Quote assets to include for trading
# @var=list
##
QUOTE_ASSETS = ['BTC','BNB','ETH','BUSD']

##
# Price limit per quoteAsset to  filter them below this price when finding top assets
# @var=dict
##
MINIMUN_ASSET_PRICE = {
                        'BTC' : 0.00000079,
                        'BNB' : 0.000007,
                        'ETH' : 0.000001, # 0.0000007
                        'USDT': 0.009,    # 0.0007
                        'BUSD': 0.0004    # 0.0007
                      }
