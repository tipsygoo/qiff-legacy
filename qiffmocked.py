import sys

import pandas as pd

from time import sleep

from multiprocessing import Process, Manager

from text import Text
from helpers import Stamp

from topfinder import TopFinder
from topassets import TopObject, Tops

from notify import Notify

from wsfunctions import WSFunction

from swipingtechnic import Swiping

from filemanagement import FileHandling

from subprocesses import SubProcess
from connectiontest import reConnectionAttempts, ConnTest

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead

from ktheaders import klinesWSCustomHeaders, klinesRtDFHeaders

from validations import Validate

from config import topFinderWaitTime
# from config import expireByKlCount
# from config import tradeMode, bMODE, sMODE
from config import swipingActive #, simultaneousSniffers
# from config import targetExitMode, stopLossExitMode, dragBackExitMode
# from config import targetExitAllowedMode, stopLossExitAllowedMode, dragBackExitAllowedMode


from sniffClassmocked import SniffClass


# def configValidation():

#   if bMODE not in tradeMode['BUY'] : sys.exit('bMODE not allowed')

#   if sMODE not in tradeMode['SELL'] : sys.exit('sMODE not allowed')

#   if targetExitMode not in targetExitAllowedMode : sys.exit('targetExitMode not allowed')

#   if stopLossExitMode not in stopLossExitAllowedMode : sys.exit('stopLossExitMode not allowed')

#   if dragBackExitMode not in dragBackExitAllowedMode : sys.exit('dragBackExitMode not allowed')

#   if stopLossExitMode == 'WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for stopLossExitMode')

#   if dragBackExitMode == 'HOLD_WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for dragBackExitMode')

#   if dragBackExitMode == 'MITIGATE_WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for dragBackExitMode')

#   if swipingActive and simultaneousSniffers <= 1 : sys.exit('simultaneousSniffers has to be greater than 1')

def removeGhostMarkets(markets, nsMain):

  removedMarkets = []

  for market in markets:

    sniffData = Sniff.Load(market)

    if market not in nsMain.topMarkets and SniffTradeRead.Status(sniffData) == 0:

      if FileHandling.RemoveActiveSniff(market):

        removedMarkets.append(market)

        print(Text.CYAN + 'Ghost market eliminated ' + market + Text.END)

  return removedMarkets

def remainingTopMarkets(nsMain):

  markets = Sniff.GetList()

  removedMarkets = removeGhostMarkets(markets, nsMain)

  if removedMarkets:

    for market in removedMarkets:

      markets.remove(market)

  return markets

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

  markets = remainingTopMarkets(nsMain)

  swipingActive and Swiping.AssignSwipingPositions(markets, nsMain)

  sniffersDict = createSniffObjects(markets, nsMain)

  print(Text.CYAN + '{}'.format(Stamp.ToISO(current=True)) + Text.END)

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

      if elapsedSeconds >= topFinderWaitTime and not nsMain.wsConnErr:

        TopFinder.Explore()

        nsMain.topMarkets = TopObject.GetMarketsList()

        allSniffers = Sniff.GetList()

        for sniff in allSniffers:

          if sniff not in nsMain.runningSniffers:

            if nsMain.wsActive:

              nsMain.wsActive = False

            else:

              nsMain.strategyRestart = True

            break

      explorationDelta = topFinderWaitTime - elapsedSeconds

      sleepTime = explorationDelta if explorationDelta > 0 else topFinderWaitTime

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

        print(Text.PURPLE + 'Inside disconnection cycle...' + Text.END)

        while retries <= reConnectionAttempts:

          attempt = retries + 1

          print(Text.RED + 'Connection test #%a' %attempt + Text.END)

          if ConnTest.Sequence():

            stream = WSFunction.CreateStream(markets)

            ws_p = SubProcess.GetStream([stream, sniffersDict, nsMain])

            ws_p.start()

            print(Text.GREEN + 'Reconnecting websocket, ws_p PID =>  {}'.format(ws_p.pid) + Text.END)

            nsMain.wsConnErr = False

            break

          elif retries == reConnectionAttempts:

            nsMain.wsConnErr = False

            nsMain.strategyMonitor = False

            break

          else:

            retries += 1
            sleep(300)

      sleep(1)

    for market in markets:

      sniffersDict[market].sniffer_p.terminate()

    ws_p.terminate()

    nsMain.exploreNewMarkets = False

    terminatedMessage = Notify.SetMessage(['Qiff Backtesting Terminated'])

    Notify.Send(terminatedMessage)

def main(arg):

  # configValidation()
  Validate.Config()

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

  print(Text.PURPLE + 'QIFF ended @ {}'.format(Stamp.ToISO(current=True)) + Text.END)

if __name__ == "__main__":

  main(sys.argv[1:])

