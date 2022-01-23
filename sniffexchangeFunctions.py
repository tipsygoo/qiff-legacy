class SniffExchangeUpdate(object):

  def Filters(sniffData, filters):

    sniffData['exchange']['filters'] = filters

    return sniffData

  def Precisions(sniffData, precisions):

    sniffData['exchange']['precisions'] = precisions

    return sniffData


class SniffExchangeRead(object):

  def Filters(sniffData, filter):

    filters = sniffData['exchange']['filters']

    return filters[filter]

