class SignalTradeUpdate():

  def Stage(signalData, increment = 1):

    signalData['trade']['stage'] += increment

    return signalData

  def QuoteAsset(signalData, quoteAsset):

    signalData['trade']['quote_asset'] = quoteAsset

    return signalData

  def Quantity(signalData, quantity):

    signalData['trade']['quantity'] = quantity

    return signalData

  def Label(signalData, label):

    signalData['trade']['label'] = label

    return signalData

  def TestStage(signalData, increment = 1):

    signalData['trade']['test_stage'] += increment

    return signalData


class SignalTradeRead():

  def Stage(signalData):

    status = signalData['trade']['stage']

    return status

  def Quantity(signalData):

    quantity = signalData['trade']['quantity']

    return quantity

  def TestStage(signalData):

    testStage = signalData['trade']['test_stage']

    return testStage
