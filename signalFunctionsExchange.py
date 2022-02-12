class SignalExchangeUpdate(object):

  def AddMarket(signalData, market):

    signalData['exchange'][market] = {}

    return signalData

  def Filters(signalData, market, filters):

    signalData['exchange'][market]['filters'] = filters

    return signalData

  def Precisions(signalData, market, precisions):

    signalData['exchange'][market]['precisions'] = precisions

    return signalData


class SignalExchangeRead(object):

  def Filters(signalData, market, filter):

    filters = signalData['exchange'][market]['filters']

    return filters[filter]

