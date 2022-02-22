import pandas as pd

from common.helpers import Helper

from config.training.headers import tradePointsHeaders

from config.exchange.binance import TRADING_FEE

from config.training.trade import PROFIT_MARGIN
from config.training.trade import STOP_LOSS_MARGIN, DRAG_BACK_MARGIN
from config.training.trade import FIXED_TRAIL_STOP_MARGIN, DYNAMIC_TRAIL_STOP_MARGIN


class TrainingTradeParams():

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


class TradePoints():

  def Discover(kl, dynamicTrail=False):

    tradePointsDF = pd.DataFrame(columns = tradePointsHeaders)

    for x in range(kl.shape[0] - 1):

      price = kl.iloc[x]['Open Price']

      target, stopLoss, dragBack = TrainingTradeParams.Sell(price)

      previousTarget = target

      trail = 0

      for idx, row in kl.iterrows():

        if idx >= x:

          if row['High Price'] >= target:

            basePrice = price if not trail else previousTarget

            if not dynamicTrail:

              target, limitPrice, stopLoss, previousTarget = TrainingTradeParams.Trail(target, basePrice)

            else:

              target, limitPrice, stopLoss, previousTarget = TrainingTradeParams.DynamicTrail(target, basePrice, trail)

            if row['High Price'] >= limitPrice:

              sellPrice = row['High Price']

              percent = 100 * (sellPrice/price - 1)

              tradePointsDF.loc[tradePointsDF.shape[0]] = [x, price, idx, sellPrice, trail, 'limitPrice', percent]

              break

            elif row['Low Price'] <= stopLoss:

              sellPrice = row['Low Price']

              percent = 100 * (sellPrice/price - 1)

              tradePointsDF.loc[tradePointsDF.shape[0]] = [x, price, idx, sellPrice, trail, 'stopLoss', percent]

              break

            trail += 1

          elif row['Low Price'] <= stopLoss:

            sellPrice = row['Low Price']

            percent = 100 * (sellPrice/price - 1)

            if not trail:

              tradePointsDF.loc[tradePointsDF.shape[0]] = [x, price, idx, sellPrice, trail, 'stopLoss', percent]

            else:

              tradePointsDF.loc[tradePointsDF.shape[0]] = [x, price, idx, sellPrice, trail, 'stopLoss', percent]

            break

    return tradePointsDF

