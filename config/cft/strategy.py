##
# Time to wait for next top markets exploration, in seconds
# @var=int
##
TOP_FINDER_WAIT_TIME = 3600  # quick test 300

##
# Sniffer swiping strategy activation
# @var=bool
##
SWIPING_ACTIVE = True

##
# Total amount of simultaneous sniffers to analyze at the same time. Dependant of computer power
# @var=int
##
SIMULTANEOUS_SNIFFERS = 3

##
# Indicates if an active trade expires by kline count
# @var=Bool
##
EXPIRE_BY_KLINES = False

##
# Threshold for number of klines before expiration
# base interval * klTh (30m * 12 = 360m => 6h)
# @var=int
##
KLINES_TH = 500

##
# Mode configuration to buy and sell
# @var=string
##
BUY_MODE = 'MARKET'
SELL_MODE = 'WAIT_LIMIT' #'WAIT_MARKET'

##
# Exit mode for each threshold
# @var=string
##
TARGET_EXIT_MODE = 'IMMEDIATE'
STOP_LOSS_EXIT_MODE = 'NEVER'
DRAG_BACK_EXIT_MODE = 'HOLD_IMMEDIATELY'

##
# Allowed trade modes
# @var=dict
##
ALLOWED_TRADE_MODES = {
                       'BUY' : ('LIMIT', 'MARKET'),
                       'SELL' : ('LIMIT_WAIT', 'WAIT_MARKET', 'WAIT_LIMIT')
                      }

##
# Allowed take profit modes
# @var=tuple
##
ALLOWED_TARGET_EXIT_MODES = ('IMMEDIATE', 'TRAIL', 'PREDICT_TRAIL')

##
# Allowed stop loss modes
# @var=tuple
##
ALLOWED_STOPLOSS_EXIT_MODES = ('WHEN_EXPIRE', 'NEVER')

##
# Allowed drag back modes
# LIQUIDATE sells at market price onces drag back is reached
# WAIT_FOR_TARGET does nothing when drag back is reached
# HOLD opens a limit order to sell at target price when it is reached
# MITIGATE opens an OCO order to try to sell at a higher pricer but could sell at lower price if price is dropping
# @var=tuple
##
ALLOWED_DRAG_BACK_EXIT_MODES = (
                                'LIQUIDATE',
                                'WAIT_FOR_TARGET',
                                'HOLD_IMMEDIATELY',
                                'HOLD_WHEN_EXPIRE',
                                'MITIGATE_IMMEDIATELY',
                                'MITIGATE_WHEN_EXPIRE'
                               )

##
# Buy and sell orders stage reference
# @var=tuple
##
BUY_ORDER_STAGE = (
                    'NOT_SET',
                    'PREDICTED',
                    'PARAMS_SET',
                    'OPENED',
                    'FILLED',
                    'REJECTED/EXPIRED'
                  )

SELL_ORDER_STAGE = (
                    'NOT_SET',
                    'TARGET_SET',
                    'OPENED/SNIFFING',
                    'FILLED',
                    'REJECTED/EXPIRED',
                    'CANCEL_SUBMITTED',
                    'CANCEL_CONFIRMED',
                    'TRADE_INFO_LOGGED',
                    'PARAMS_RESET',
                    'REOPENED'
                  )

##
# Trade stage reference
# @var=tuple
##
TRADE_STAGE = (
                'INSPECTING',
                'PREDICTED',
                'LOGGING',
                'FINISHED'
              )
