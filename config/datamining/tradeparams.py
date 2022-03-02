##
# Minimun margin to consider taking a profit
# @2.8%
# @var=float
# (0.028, 0.30, 0.35)
##
PROFIT_MARGIN = 0.028

##
# Percent to set a stoploss for the trade, bought price as reference
# @3.0%
# @var=float
##
STOP_LOSS_MARGIN = 0.03

##
# Percent to set dragback limit for the trade, stoploss as reference
# @6.0%
# @var=float
##
DRAG_BACK_MARGIN = 0.06

##
# Stop loss margin increment for each time a trailing trade reaches a new target
# @3.0%
# @var=float
##
FIXED_TRAIL_STOP_MARGIN = 0.03

##
# Dynamic trailing stop margin increments each time a trade reaches a new target
# It gives margin to continue trailing
# @var=list
##
DYNAMIC_TRAIL_STOP_MARGIN = [0, 0.018, 0.025, 0.03, 0.035] # [0, 0.02,0.025,0.03,0.035]
