import urllib3, certifi

from time import sleep
from multiprocessing import Process, Queue, Manager

from digestindicators import Digest

from training_dataframes import TrainingDataFrames
from training_csniff import CompactSniff, CompactSniffRead, CompactSniffUpdate

from trainingInspection import inspection


class CSniff(object):

  def __init__(self, market, csniffData, rt_df):  ## rt_df -> RealTime_DataFrame

    self.market = market

    self.data = csniffData

    self.rt_df = rt_df

    self.jsonQ = Queue()

    self.imAlive = True

    self.lastKl = 0

    self.http = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs = certifi.where()) 

    self.sniffing_p = Process(name= 'p[' + self.market + '@sniffing]' , target = self.sniffing)

  def sniffing(self):

    ns = Manager().Namespace()

    ns.rt_df = self.rt_df

    # initCounter = 0

    while self.imAlive:  

      if not self.jsonQ.empty():

        # Klines = self.jsonQ.get()

        ns.rt_df = TrainingDataFrames.UpdateRtDfKlines(self, ns.rt_df)

        status = CompactSniffRead.Status(self.data)

        if status == 0:

          CompactSniffUpdate.Price(self.data, Digest.RealTimeDFLastPrice(ns.rt_df))

          target, stopLoss, limit, dragBack = CompactSniff.ComputeThresholds(self.data)

          CompactSniffUpdate.Thresholds(self.data, target, stopLoss, limit, dragBack)

          CompactSniffUpdate.Status(self.data)

          CompactSniff.SaveUpdate(self.market, self.data)

        inspection(self, ns)

      else:

        sleep(1)

    self.jsonQ.close()

