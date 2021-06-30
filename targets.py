from orderparams import SellOrderParams

from snifftradeFunctions import SniffTradeUpdate


class SellTargets(object):

  def Compute(sniffData):

    target, stopLoss, limit, dragBack = SellOrderParams.ComputeThresholds(sniffData)

    sniffData = SniffTradeUpdate.TargetValue(sniffData, target)
    
    sniffData = SniffTradeUpdate.StopLoss(sniffData, stopLoss)
    
    sniffData = SniffTradeUpdate.StopLimit(sniffData, limit)
    
    sniffData = SniffTradeUpdate.DragBackThreshold(sniffData, dragBack)
    
    return sniffData

