import pandas as pd

from training.params.trade import ModelingParams
from config.training.headers import tradePointsHeaders


class TradePoints():

  def Discover(kl, dynamicTrail=False):

    tradePointsDF = pd.DataFrame(columns = tradePointsHeaders)

    for x in range(kl.shape[0] - 1):

      price = kl.iloc[x]['Open Price']

      target, stopLoss, dragBack = ModelingParams.Sell(price)

      previousTarget = target

      trail = 0

      for idx, row in kl.iterrows():

        if idx >= x:

          if row['High Price'] >= target:

            basePrice = price if not trail else previousTarget

            if not dynamicTrail:

              target, limitPrice, stopLoss, previousTarget = ModelingParams.Trail(target, basePrice)

            else:

              target, limitPrice, stopLoss, previousTarget = ModelingParams.DynamicTrail(target, basePrice, trail)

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
