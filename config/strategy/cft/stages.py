# #
# Trade stages.
# @var=tuple
# #
TRADE_STAGE = (
    'FORCASTING',
    'PREDICTED',
    'VERIFIED',
    'INITIATED',
    'TRACING',
    'FINISHED'
)

# #
# Base order stages.
# @var=tuple
# #
BASE_ORDER_STAGE = (
    'SET_ORDER',
    'QUERY_ORDER',
    'FILLED',
    'REJECTED/EXPIRED'
)

# #
# Settlement order stages.
# @var=tuple
# #
SETTLEMENT_ORDER_STAGE = (
    'SETTLEMENT_ORDER',
    'TRACE',
    'QUERY_ORDER',
    'CANCEL_ORDER',
    'FILLED',
    'REJECTED/EXPIRED'
)

# #
# Stack mitigation stages. (DRAFT)
# @var=tuple
# #
MITTIGATION_STAKING = (
    'STAKE_AVAILABILITY',
    'CANCEL_ACTIVE_ORDER',
    'STAKE',
    'TRACE_RECOVERY',
    'REDEEM_STAKE'
)
