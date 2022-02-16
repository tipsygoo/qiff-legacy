from config.indicators.cft import MACD_FLAG_LEVELS, RSI_FLAG_LEVELS


class Normalize():

  def Cicle(cicle):

    if cicle == 'positive':

      return 1

    elif cicle == 'negative':

      return 0

    else:

      return -1

  def Sentiment(sentiment):

    if sentiment == 'bear--':

      return 0.11

    elif sentiment == 'bear-':

      return 0.33

    elif sentiment == 'bull+':

      return 0.66

    elif sentiment == 'bull++':

      return 0.99

    else:

      return 0

  def FeatureScaling(X, Xmin, Xmax):

    normX = round((X - Xmin) / (Xmax - Xmin), 2)

    return normX


class NormalizeIndicator():

  def TradeSentiment(movement, level):

    movement = Normalize.Sentiment(movement)
    level = Normalize.FeatureScaling(level, 0, 5)

    return movement, level

  def RSI(rsi, rsiLevel):

    rsi = rsi/100
    rsiLevel = Normalize.FeatureScaling(rsiLevel, 0, len(RSI_FLAG_LEVELS))

    return rsi, rsiLevel

  def MACD(cicle, crossLevel, macdLevel):

    cicle = Normalize.Cicle(cicle)
    crossLevel = crossLevel
    macdLevel = Normalize.FeatureScaling(macdLevel, 0, len(MACD_FLAG_LEVELS))

    return cicle, crossLevel, macdLevel

  def Price(price, Max, Min):

    price = Normalize.FeatureScaling(price, Min, Max)

    return price

