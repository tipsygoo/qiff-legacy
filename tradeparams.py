from common.helpers import Helper

from config.exchange.binance import TRADING_FEE

from config.datamining.tradeparams import PROFIT_MARGIN
from config.datamining.tradeparams import STOP_LOSS_MARGIN, DRAG_BACK_MARGIN
from config.datamining.tradeparams import FIXED_TRAIL_STOP_MARGIN, DYNAMIC_TRAIL_STOP_MARGIN


class ModelingParams():

  def Sell(price):

    target = price * (1 + PROFIT_MARGIN + 2 * TRADING_FEE)
    stopLoss = price * (1 - STOP_LOSS_MARGIN + 2 * TRADING_FEE)
    dragBack = stopLoss * (1 - DRAG_BACK_MARGIN)

    return target, stopLoss, dragBack

  def Trail(reachedTarget, basePrice):

    newTarget = reachedTarget * (1 + PROFIT_MARGIN)
    price = reachedTarget * (1 + 2 * PROFIT_MARGIN)
    stopLimit = basePrice * (1 + FIXED_TRAIL_STOP_MARGIN)

    return newTarget, price, stopLimit, reachedTarget

  def DynamicTrail(reachedTarget, basePrice, register):

    newTarget = reachedTarget * (1 + PROFIT_MARGIN)
    price = reachedTarget * (1 + 2 * PROFIT_MARGIN)

    dynamicTrailIdx = Helper.TransformRegistryForDynamicTrailIdx(register)

    stopLimit = basePrice * (1 + DYNAMIC_TRAIL_STOP_MARGIN[dynamicTrailIdx])

    return newTarget, price, stopLimit, reachedTarget
