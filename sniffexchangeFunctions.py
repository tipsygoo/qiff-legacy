class SniffExchangeUpdate(object):

  def Filters(sniffData, filters):

    sniffData['exchange']['filters'] = filters

    return sniffData

  def Precisions(sniffData, precisions):

    sniffData['exchange']['precisions']['baseAsset'] = precisions[0]
    
    sniffData['exchange']['precisions']['quoteAsset'] = precisions[1]
    
    sniffData['exchange']['precisions']['baseCommission'] = precisions[2]
    
    sniffData['exchange']['precisions']['quoteCommission'] = precisions[3]

    return sniffData

class SniffExchangeRead(object):

  def Filters(sniffData, f):

    filters = sniffData['exchange']['filters']

    return filters[f]

