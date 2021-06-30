from config import sMODE

from trade import Trade

from snifftradeFunctions import SniffTradeRead

from apinotifications import FilterNotification, RejectionNotification, SubmitFailureNotification


class Handle(object):

  def TradeParams(sniff, ns):

    buyStatus, sellStatus = Trade.BuySellStatus(sniff.data)

    if buyStatus == 1:

      FilterNotification.BuyOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'cancelled')

  def OrderRejection(sniff, ns): 

    buyStatus, sellStatus = Trade.BuySellStatus(sniff.data)

    if buyStatus == 5:
        
      RejectionNotification.BuyOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'apirejected')

    elif sellStatus == 4:

      RejectionNotification.SellOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'pending')

  def SubmitFailure(sniff, ns):
    
    buyStatus, sellStatus = Trade.BuySellStatus(sniff.data)

    if buyStatus == 2:
        
      SubmitFailureNotification.BuyOrder(sniff.market, sniff.data)
      
      Trade.WrapUp(sniff, ns, 'cancelled')
        
    elif buyStatus == 3:
        
      SubmitFailureNotification.BuyQuery(sniff.market, sniff.data)

    elif sellStatus == 1:  ## TARGET SET WHEN LIMIT_WAIT

      SubmitFailureNotification.SellOrder(sniff.market, sniff.data)
    
    elif sellStatus == 2:  ## OPENED FOR LIMIT_WAIT || TARGET SET FOR WAIT_MARKET [LOGGING]

      if sMODE == 'LIMIT_WAIT':

        if not SniffTradeRead.TargetReached(sniff.data):

          SubmitFailureNotification.CancelSellOrder(sniff.market, sniff.data)

        else:

          SubmitFailureNotification.SellQuery(sniff.market, sniff.data)

      else:

        SubmitFailureNotification.SellOrder(sniff.market, sniff.data)

    elif sellStatus == 5:

      SubmitFailureNotification.SellQuery(sniff.market, sniff.data)

    elif sellStatus == 8:

      SubmitFailureNotification.SellOrder(sniff.market, sniff.data)

