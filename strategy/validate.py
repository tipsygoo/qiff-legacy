import sys

from config.cft.strategy import EXPIRE_BY_KLINES
from config.cft.strategy import SWEEP_ANALYSIS, SIMULTANEOUS_SNIFFERS
from config.cft.strategy import ALLOWED_TRADE_MODES, BUY_MODE, SELL_MODE
from config.cft.strategy import TARGET_EXIT_MODE, STOP_LOSS_EXIT_MODE, DRAG_BACK_EXIT_MODE
from config.cft.strategy import ALLOWED_TARGET_EXIT_MODES, ALLOWED_STOPLOSS_EXIT_MODES, ALLOWED_DRAG_BACK_EXIT_MODES


def cftglobals():
    """
    Validate that strategy-related global configurations are correct.
    """
    if BUY_MODE not in ALLOWED_TRADE_MODES['BUY']:
        sys.exit('BUY_MODE not allowed')
    if SELL_MODE not in ALLOWED_TRADE_MODES['SELL']:
        sys.exit('SELL_MODE not allowed')
    if TARGET_EXIT_MODE not in ALLOWED_TARGET_EXIT_MODES:
        sys.exit('TARGET_EXIT_MODE not allowed')
    if STOP_LOSS_EXIT_MODE not in ALLOWED_STOPLOSS_EXIT_MODES:
        sys.exit('STOP_LOSS_EXIT_MODE not allowed')
    if DRAG_BACK_EXIT_MODE not in ALLOWED_DRAG_BACK_EXIT_MODES:
        sys.exit('DRAG_BACK_EXIT_MODE not allowed')
    if STOP_LOSS_EXIT_MODE == 'WHEN_EXPIRE' and not EXPIRE_BY_KLINES:
        sys.exit('Expired by Kl count is off for STOP_LOSS_EXIT_MODE')
    if DRAG_BACK_EXIT_MODE == 'HOLD_WHEN_EXPIRE' and not EXPIRE_BY_KLINES:
        sys.exit('Expired by Kl count is off for DRAG_BACK_EXIT_MODE')
    if DRAG_BACK_EXIT_MODE == 'MITIGATE_WHEN_EXPIRE' and not EXPIRE_BY_KLINES:
        sys.exit('Expired by Kl count is off for DRAG_BACK_EXIT_MODE')
    if SWEEP_ANALYSIS and SIMULTANEOUS_SNIFFERS <= 1:
        sys.exit('SIMULTANEOUS_SNIFFERS has to be greater than 1')
