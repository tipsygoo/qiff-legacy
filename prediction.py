# import pickle

# from text import Text
from binaryfiles import readBinary

from config import modelsFolder


# tradeModelPath = modelsFolder + '/' + 'trade'

# trailModelPath = modelsFolder + '/' + 'trail'

# def loadModel(path):

#   try:

#     with open(path, 'rb') as f:

#       model = pickle.load(f)

#       return model
          
#   except Exception as e:
      
#     print(Text.RED + 'error: File not found @prediction.loadModel ' + str(e) + Text.END)

# tradeModel = loadModel(tradeModelPath)

# trailModel = loadModel(trailModelPath)

tradeModel = readBinary(modelsFolder, 'trade')

trailModel = readBinary(modelsFolder, 'trail')


class Oracle(object):

  def PredictTrade(data):

    prediction = tradeModel.predict([data])[0]

    return prediction

  def PredictTrail(data):

    prediction = trailModel.predict([data])[0]

    return prediction

