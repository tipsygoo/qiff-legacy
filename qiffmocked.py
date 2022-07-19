import sys

import pandas as pd

from time import sleep

import multiprocessing as mp
from multiprocessing import Process, Manager

from common.formatting import Text
from common.helpers import Stamp

from topfinder import TopFinder
from topassets import TopObject, Tops
from dataframes import DataFrame, CreateDataFrame

from notify import Notify

from swiping import Swiping

from wsfunctions import WSFunction

from subprocesses import SubProcess

from network import conntest

from sniffFunctions import Sniff

from restore import CleanUp
from validations import Validate

from ktheaders import klinesWSCustomHeaders, klinesRtDFHeaders

from config.network import CONN_ATTEMPTS
from config.cft.strategy import TOP_FINDER_WAIT_TIME, SWIPING_ACTIVE

from sniffClassmocked import SniffClass


def createSniffObjects(markets, nsMain):

  objDict = dict((market, 'NaN') for market in markets)

  for market in markets:

    sniffData = Sniff.Load(market)

    if sniffData:

      objDict[market] = SniffClass(
                                    nsMain,
                                    market,
                                    sniffData,
                                    pd.DataFrame(columns = klinesWSCustomHeaders),
                                    pd.DataFrame(columns = klinesRtDFHeaders)
                                  )

    else:

      print(Text.RED + 'error: Sniff for ' + market + ' not found, @qiffmocked/createSniffObjects' + Text.END)

  return objDict

def strategyBootstrap(nsMain):

  nsMain.runningSniffers = []

  previousMarkets = Sniff.GetList()

  removedMarkets = Tops.RemoveGhostMarkets(previousMarkets, nsMain)

  markets = Tops.RemainingMarkets(previousMarkets, removedMarkets)

  SWIPING_ACTIVE and Swiping.AssignPositions(markets, nsMain)

  sniffersDict = createSniffObjects(markets, nsMain)

  print(Text.CYAN + '{}'.format(Stamp.CurrentISO()) + Text.END)

  for market in markets:

    sniffersDict[market].sniffer_p.start()

  print(Text.CYAN + 'Total sniffers started => {}'.format(len(sniffersDict)) + Text.END)

  stream = WSFunction.CreateStream(markets)

  ws_p = SubProcess.GetStream([stream, sniffersDict, nsMain])  ## DO NOT RUN AS DEAMON

  if markets:

    ws_p.start()

  print(Text.CYAN + 'Websocket process started, ws_p PID => {}'.format(ws_p.pid) + Text.END)

  return markets, sniffersDict, ws_p


class Qiff(object):

  def ExploreNewMarkets(nsMain):

    while nsMain.exploreNewMarkets:

      nsMain.topsTimeStamp, elapsedSeconds = Tops.TimeStampAndElapsedSeconds()

      if elapsedSeconds >= TOP_FINDER_WAIT_TIME and not nsMain.wsConnErr:

        df, submit = CreateDataFrame.Tickers24()

        if submit:

          ## Divergence Trading Sub Process Here
          df = DataFrame.NormPrices(df)
          TopFinder.Explore(df)

          nsMain.topMarkets = TopObject.GetMarketsList()

          allSniffers = Sniff.GetList()

          for sniff in allSniffers:

            if sniff not in nsMain.runningSniffers:

              if nsMain.wsActive:

                nsMain.wsActive = False

              else:

                nsMain.strategyRestart = True

              break

      elif False:

        pass ## Divergence Trading Sub Process Here

      explorationDelta = TOP_FINDER_WAIT_TIME - elapsedSeconds

      sleepTime = explorationDelta if explorationDelta > 0 else TOP_FINDER_WAIT_TIME

      sleep(sleepTime)

  def Strategy(nsMain):

    nsMain.topMarkets = TopObject.GetMarketsList()

    markets, sniffersDict, ws_p = strategyBootstrap(nsMain)

    nsMain.strategyMonitor = True

    while nsMain.strategyMonitor:

      retries = 0

      for market in markets:

        sniff = sniffersDict[market]

        if sniff.sniffer_p.is_alive() and sniff.market not in nsMain.runningSniffers:

          nsMain.runningSniffers += [sniff.market]

      if nsMain.strategyRestart and not nsMain.wsConnErr:  ## NEW MARKET FOUND, TERMINATE WS AND RESTART STRATEGY

        print(Text.PURPLE + 'Restarting strategy...' + Text.END)

        nsMain.wsActive = False

        for market in markets:

          sniffersDict[market].sniffer_p.is_alive() and sniffersDict[market].sniffer_p.join()

        print(Text.PURPLE + 'Sniffers joined' + Text.END)

        if ws_p.is_alive():

          ws_p.terminate()

          ws_p.join()

        print(Text.PURPLE + 'Bootstrapping strategy...' + Text.END)

        markets, sniffersDict, ws_p = strategyBootstrap(nsMain)

        nsMain.strategyRestart = False

      if nsMain.wsConnErr:

        startTime = Stamp.ToNotify()

        faultyLayer = 'WebSocket'

        print(Text.PURPLE + 'Inside disconnection cycle...' + Text.END)

        while retries <= CONN_ATTEMPTS:

          attempt = retries + 1

          print(Text.RED + 'Connection test #%a' %attempt + Text.END)

          layer = conntest.sequence()

          if not layer:

            connMsg = Notify.SetMessage(['Disconnection Cycle Ended',
                                         'Start: ' + startTime,
                                         'Layer: ' + faultyLayer])

            Notify.Send(connMsg)

            stream = WSFunction.CreateStream(markets)

            ws_p = SubProcess.GetStream([stream, sniffersDict, nsMain])

            ws_p.start()

            print(Text.GREEN + 'Reconnecting websocket, ws_p PID =>  {}'.format(ws_p.pid) + Text.END)

            nsMain.wsConnErr = False

            break

          elif retries == CONN_ATTEMPTS:

            nsMain.wsConnErr = False

            nsMain.strategyMonitor = False

            break

          else:

            sleep(300 + 300 * retries)

            faultyLayer = layer

            retries += 1

      sleep(1)

    for market in markets:

      sniffersDict[market].sniffer_p.terminate()

    ws_p.terminate()

    nsMain.exploreNewMarkets = False

    terminatedMessage = Notify.SetMessage(['Qiff Backtesting Terminated'])

    Notify.Send(terminatedMessage)

def main(arg):

  Validate.Config()

  CleanUp.TempSniffData()

  nsMain = Manager().Namespace()

  nsMain.exploreNewMarkets = True
  nsMain.strategyMonitor = False
  nsMain.strategyRestart = False
  nsMain.wsActive = False
  nsMain.wsConnErr = False
  nsMain.initFlag = True
  nsMain.runningSniffers = []

  nsMain.topMarkets = []
  nsMain.topsTimeStamp = -1
  nsMain.swipingPositions = -1

  exploreNewMarkets_p = Process(name = 'p[Qiff.ExploreNewMarkets]', target = Qiff.ExploreNewMarkets, args = [nsMain])
  exploreNewMarkets_p.start()

  print(Text.PURPLE + 'Explore New Markets started, PID => {}'.format(exploreNewMarkets_p.pid) + Text.END)

  print(Text.PURPLE + 'Bootstrapping strategy...' + Text.END)

  Qiff.Strategy(nsMain)

  print(Text.PURPLE + 'Strategy terminated' + Text.END)

  exploreNewMarkets_p.join()

  print(Text.PURPLE + 'QIFF ended @ {}'.format(Stamp.CurrentISO()) + Text.END)

if __name__ == "__main__":

  mp.set_start_method('fork')
  main(sys.argv[1:])

