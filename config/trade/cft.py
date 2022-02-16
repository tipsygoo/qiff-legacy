##
# Amount to trade per quote asset
# @var=dict
##
TRADE_AMOUNT = {
               'BTC' : 0.00417, #0.00393, 0.00370  0.00339  0.00329  0.00301
               'BNB' : 1.41454, #1.33333, #1.29450, 1.25679  1.22019  1.18465
               'ETH' : 0.12319, #0.11612, #0.11274, 0.10946  0.10627  0.10317
               'USDT': 156,     #152  143  139  135
               'BUSD': 50 #215      #209  203  197  175  164
              }

##
# Minimun margin to consider taking a profit
# @2.8%
# @var=float
# 0.028 works great for fast trading, holding up to 3 days in average -> keep this as the default
# 0.030 testing 3% to increase profit, holding time still unkown
# 0.035 -> 0.038 took too much time to complete, also test was during bearish market
##
PROFIT_MARGIN = 0.025

##
# Increment during recursive target calculation in orderparams
# @0.2%
# @var=float
##
STD_PROFIT_INC = 0.002

##
# Stop Loss increment for each time the trade reaches a new target
# @3.0%
# @var=float
##
FIXED_TRAIL_STOP_MARGIN = 0.03

##
# Dynamic trailing stop margin, it increments each time the trade reaches a new target
# to give margin to continue trailing.
# @var=list
##
DYNAMIC_TRAIL_STOP_MARGIN = [0, 0.018, 0.025, 0.03, 0.035] # [0, 0.02,0.025,0.03,0.035]

##
# Percent to set a stoploss for the trade, bought price as reference
# @3.0%
# @var=float
##
STOP_LOSS_MARGIN = 0.03

##
# Percent to set dragback limit for the trade, stoploss as reference
# @3.0%
# @var=float
##
DRAG_BACK_MARGIN = 0.03
