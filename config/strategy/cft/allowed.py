# #
# Allowed base order execution modes.
# @var=set
# #
ALLOWED_BASE_ORDER_EXE_MODE = {'LIMIT', 'MARKET'}

# #
# Allowed sttlement order execution modes.
# @var=set
# #
ALLOWED_SETTLEMENT_ORDER_EXE_MODE = {'STOP_LIMIT_WAIT', 'LIMIT_WAIT', 'WAIT_MARKET', 'WAIT_LIMIT'}

# #
# Allowed target exit strategies.
# @var=set
# #
ALLOWED_TARGET_EXIT_MODES = {'IMMEDIATE', 'TRAIL', 'PREDICT_TRAIL'}

# #
# Allowed stoploss strategies.
# WHEN_EXPIRE: sells at market if price is between stoploss and dragback ths and trade has expired.
# IMMEDIATE_LIMIT: sets a limit order at stoploss price when trade reaches stoploss th.
# @var=set
# #
ALLOWED_STOPLOSS_EXIT_MODES = {'NEVER', 'WHEN_EXPIRE', 'IMMEDIATE_LIMIT'}

# #
# Allowed dragback strategies.
# LIQUIDATE: sells at market price onces dragback is reached.
# WAIT_FOR_TARGET: does nothing when dragback is reached, waits for price to reach target.
# STAKE_IMMEDIATELY: if possible stake assets when dragback is reached.
# STAKE_WHEN_EXPIRE: if possible stake assets when current price is below dragback th and trade has expired.
# @var=set
# #
ALLOWED_DRAGBACK_EXIT_MODES = {
    'NEVER',
    'LIQUIDATE',
    'STAKE_IMMEDIATELY',
    'STAKE_WHEN_EXPIRE'
}
