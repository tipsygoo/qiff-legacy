class Normalize(object):

  def __init__(self):
    pass
  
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
