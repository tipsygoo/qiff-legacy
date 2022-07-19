from filesystem.files_io import readPickle

from config.cft.directories import MODELS_PATH

tradeModel = readPickle(MODELS_PATH, 'trade')
trailModel = readPickle(MODELS_PATH, 'trail')


class Oracle(object):

  def PredictTrade(data):

    prediction = tradeModel.predict([data])[0]

    return prediction

  def PredictTrail(data):

    prediction = trailModel.predict([data])[0]

    return prediction

