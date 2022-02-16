import pandas as pd

from utilities.helpers import Helper

from training_ktheaders import tradePointsHeaders

from training_config import tradingFee, profitMargin
from training_config import stopLossMargin, dragBackMargin
from training_config import fixedTrailStopMargin, dynamicTrailStopMargin


class TrainingTradeParams():

  def Sell(price):

    target = price * (1 + profitMargin + 2 * tradingFee)
    stopLoss = price * (1 - stopLossMargin + 2 * tradingFee)
    dragBack = stopLoss * (1 - dragBackMargin)

    return target, stopLoss, dragBack

  def Trail(reachedTarget, basePrice):

    newTarget = reachedTarget * (1 + profitMargin)
    price = reachedTarget * (1 + 2 * profitMargin)
    stopLimit = basePrice * (1 + fixedTrailStopMargin)

    return newTarget, price, stopLimit, reachedTarget

  def DynamicTrail(reachedTarget, basePrice, register):

    newTarget = reachedTarget * (1 + profitMargin)
    price = reachedTarget * (1 + 2 * profitMargin)

    dynamicTrailIdx = Helper.TransformRegistryForDynamicTrailIdx(register)

    stopLimit = basePrice * (1 + dynamicTrailStopMargin[dynamicTrailIdx])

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

