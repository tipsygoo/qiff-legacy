import sys

from config.strategy.cft.scheme import TRADE_EXPIRES
from config.strategy.cft.scheme import SWEEP_ANALYSIS, SIMULTANEOUS_SNIFFERS
from config.strategy.cft.scheme import BASE_ORDER_EXE_MODE
from config.strategy.cft.scheme import TARGET_EXIT_MODE, STOPLOSS_EXIT_MODE, DRAGBACK_EXIT_MODE

from config.strategy.cft.allowed import ALLOWED_BASE_ORDER_EXE_MODE, ALLOWED_SETTLEMENT_ORDER_EXE_MODE
from config.strategy.cft.allowed import ALLOWED_TARGET_EXIT_MODES, ALLOWED_STOPLOSS_EXIT_MODES, ALLOWED_DRAGBACK_EXIT_MODES


def cftglobals():
    """
    Validate that strategy-related global configurations are correct.
    """
    if BASE_ORDER_EXE_MODE not in ALLOWED_BASE_ORDER_EXE_MODE:
        sys.exit('BASE_ORDER_EXE_MODE not allowed')
    # if SELL_MODE not in ALLOWED_SETTLEMENT_ORDER_EXE_MODE:
    #     sys.exit('SELL_MODE not allowed')
    if TARGET_EXIT_MODE not in ALLOWED_TARGET_EXIT_MODES:
        sys.exit('TARGET_EXIT_MODE not allowed')
    if STOPLOSS_EXIT_MODE not in ALLOWED_STOPLOSS_EXIT_MODES:
        sys.exit('STOP_LOSS_EXIT_MODE not allowed')
    if DRAGBACK_EXIT_MODE not in ALLOWED_DRAGBACK_EXIT_MODES:
        sys.exit('DRAG_BACK_EXIT_MODE not allowed')
    if STOPLOSS_EXIT_MODE == 'WHEN_EXPIRE' and not TRADE_EXPIRES:
        sys.exit('Trade expiration is off for STOPLOSS_EXIT_MODE')
    if DRAGBACK_EXIT_MODE == 'STAKE_WHEN_EXPIRE' and not TRADE_EXPIRES:
        sys.exit('Trade expiration is off for DRAGBACK_EXIT_MODE')
    if SWEEP_ANALYSIS and SIMULTANEOUS_SNIFFERS <= 1:
        sys.exit('SIMULTANEOUS_SNIFFERS has to be greater than 1')
