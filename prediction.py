from binaryfiles import readBinary

from config import modelsFolder


tradeModel = readBinary(modelsFolder, 'trade')

trailModel = readBinary(modelsFolder, 'trail')


class Oracle(object):

  def PredictTrade(data):

    prediction = tradeModel.predict([data])[0]

    return prediction

  def PredictTrail(data):

    prediction = trailModel.predict([data])[0]

    return prediction

