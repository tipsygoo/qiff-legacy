##
# Buy and sell orders stage reference
# @var=tuple
##
ORDER_STAGE = (
              'NOT_SET',
              'PARAMS_SET',
              'OPENED',
              'FILLED',
              'REJECTED/EXPIRED',
              'CANCEL_ORDER',
              'CANCEL_CONFIRMED',
              )

##
# Test stage reference
# @var=tuple
##
TEST_STAGE = (
              'BUY_PARAMS',
              'SELL_PARAMS',
              'SWAP_PARAMS',
              'COMPLETE'
              )

##
# Trade stage reference
# @var=tuple
##
TRADE_STAGE = (
               'TEST_PARAMS',
               'SWAP',
               'BUY',
               'SELL',
               'MERGE',
               'COMPLETE'
               )
