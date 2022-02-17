from binaryfiles import readBinary

from config.cft.directories import MODELS_PATH


tradeModel = readBinary(MODELS_PATH, 'trade')

trailModel = readBinary(MODELS_PATH, 'trail')


class Oracle(object):

  def PredictTrade(data):

    prediction = tradeModel.predict([data])[0]

    return prediction

  def PredictTrail(data):

    prediction = trailModel.predict([data])[0]

    return prediction

