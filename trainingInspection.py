from utilities.helpers import Time

from indicatorsdigest import Digest

from training_klines import TrainingKlines
from training_filemanager import TrainingFolderHandling
from training_csniff import CompactSniff, CompactSniffRead, CompactSniffUpdate, CompactSniffSet

from config.training.strategy import KLINES_TH
from config.training.indicators import TRAINING_INTERVALS


def inspection(self, ns): 

  status = CompactSniffRead.Status(self.data)

  if status == 1:

    sniffLogging(self, ns)

  elif status == 2:

    countdown(self, ns)

  elif status == 3:

    logKlines(self, ns)

def sniffLogging(self, ns):

  totalClosedKl, self.lastKl = TrainingKlines.TotalClosedCSniff(
                                                                self.market,
                                                                self.data,
                                                                self.lastKl,
                                                                ns.rt_df
                                                               )

  print('Sniffing... ' + self.market, totalClosedKl)

  if totalClosedKl < KLINES_TH:

    target, stopLoss, dragBack = CompactSniffRead.Thresholds(self.data)

    price = Digest.RealTimeDFLastPrice(ns.rt_df)

    if price >= target:

      CompactSniffSet.TargetFlag(self.data)

      CompactSniffUpdate.Status(self.data)

      if not CompactSniffRead.StopLossFlag(self.data):

        CompactSniffUpdate.Label(self.data, 'Target')

      else:

        CompactSniffUpdate.Label(self.data, 'SL Target')

      CompactSniff.SaveUpdate(self.market, self.data)

      print(self.market + ' target reached')

      inspection(self, ns)

    elif dragBack < price <= stopLoss:

      if not CompactSniffRead.StopLossFlag(self.data):

        CompactSniffSet.StopLossFlag(self.data)

        CompactSniff.SaveUpdate(self.market, self.data)

    elif price <= dragBack:

      CompactSniffSet.DragBackFlag(self.data)

      CompactSniffUpdate.Label(self.data, 'Drag Back')

      CompactSniffSet.BaseData(self.data)

      CompactSniffSet.EndTime(self.data)

      CompactSniff.SaveUpdate(self.market, self.data)

      TrainingFolderHandling.RelocateCSniffFolder(self.market, 'stoploss')

      print(self.market + ' reached to drag back threshold')

      self.imAlive = False

  else: 

    CompactSniffUpdate.Label(self.data, 'Expired')

    CompactSniffSet.BaseData(self.data)

    CompactSniffSet.EndTime(self.data)

    CompactSniff.SaveUpdate(self.market, self.data)

    TrainingFolderHandling.RelocateCSniffFolder(self.market, 'expired')

    print(self.market + ' expired')

    self.imAlive = False

def countdown(self, ns):

  print(self.market + ' in standby')

  startTimeStamp = CompactSniffRead.TargetTime(self.data)

  if Time.CountDown(startTimeStamp, 1800):

    CompactSniffUpdate.Status(self.data)

    CompactSniff.SaveUpdate(self.market, self.data)

    inspection(self, ns)

def logKlines(self, ns):

  Err = False

  for interval in TRAINING_INTERVALS:

    if not TrainingKlines.SaveToDF(self.market, interval):

      print('error: Kline ' + interval + ' not saved')

      Err = True

  if not Err:

    CompactSniffSet.BaseData(self.data)

    CompactSniffSet.EndTime(self.data)

    CompactSniff.SaveUpdate(self.market, self.data)

    print(self.market + ' target')

    TrainingFolderHandling.RelocateCSniffFolder(self.market, 'target')

    self.imAlive = False

