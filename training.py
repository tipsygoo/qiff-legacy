import sys
import pandas as pd

from time import sleep
from multiprocessing import Process, Manager

from helpers import Stamp
from formatting import Text

from strategy import Strategy

from topassets import TopObject

from notify import Notify

from wsfunctions import WSFunction
from subprocesses import SubProcess

from connectiontest import ConnTest

from sniffFunctions import Sniff

from connectiontest import reConnectionAttempts
from ktheaders import klinesWSCustomHeaders, klinesRtDFHeaders

from training_csniff import CompactSniff
from trainingCSniffClass import CSniff


def createCSniffObjects(markets):

  objDict = dict((market, 'NaN') for market in markets)

  for market in markets:

    csniffData = CompactSniff.Load(market)

    if csniffData:

      objDict[market] = CSniff(
                               market,
                               csniffData,
                               pd.DataFrame(columns = klinesWSCustomHeaders), 
                               pd.DataFrame(columns = klinesRtDFHeaders)
                              )

  return objDict

def saveOnlyNewMarkets():

  markets = TopObject.GetMarketsList()

  percents = TopObject.GetMarketsPercentChange()

  activeMarkets = CompactSniff.ListActive()

  for market, percent in zip(markets, percents):

    if market not in activeMarkets:

      saveCSniffers(market, percent)

def saveCSniffers(market, percent):

  csniff = CompactSniff.Construct(market, percent)

  CompactSniff.SaveNew(market, csniff)


class TradeBotSubProcess(object):

  def CheckForNewSniff(nsMain):

    while nsMain.newSniffCheck:

      checkNewSniffersFlag = Strategy.CompareTimeStamps()

      if checkNewSniffersFlag and not nsMain.initFlag:

        indicatorsInProgress = Strategy.ReadIndicatorsProgressFlag()

        while indicatorsInProgress: 

          indicatorsInProgress = Strategy.ReadIndicatorsProgressFlag()

          sleep(1)

        newSniffers = Sniff.GetList()

        print(Text.BLUE + 'debug: New Sniffers =>' + Text.END, newSniffers)

        newSnifferNotRunning = False

        for sniff in newSniffers:

          if sniff not in nsMain.runningSniffers:

            newSnifferNotRunning = True

            print(Text.BLUE + 'debug: newSnifferNotRunnint set to TRUE' + Text.END)

            break

        if newSnifferNotRunning:

          if nsMain.wsActive:

            nsMain.wsActive = False

            print(Text.BLUE + 'debug: nsMain.wsActive: ' + str(nsMain.wsActive) + Text.END)

          else:

            nsMain.strategyBypassed = True

            print(Text.BLUE + 'debug: nsMain.strategyBypassed: ' + str(nsMain.strategyBypassed) + Text.END)

      if nsMain.initFlag:

        nsMain.initFlag = False

      sleep(0.5)

  def Strategy(nsMain):

    strategyRestart = False

    saveOnlyNewMarkets()

    markets = CompactSniff.ListActive()

    sniffsDict = createCSniffObjects(markets)

    stream = WSFunction.CreateStream(markets)

    ws_p = SubProcess.GetStream([stream, sniffsDict, nsMain])  # Don't run as deamon

    print(Text.BLUE + 'debug: Strategy executing' + Text.END)
    print(Text.BLUE + 'debug: Sniff Dict len => ' + str(len(sniffsDict)) + Text.END)

    ## Strategy Start
    for market in markets:

      sniffsDict[market].sniffing_p.start()

    if markets:

      ws_p.start()

    nsMain.strategyMonitor = True

    print(Text.BLUE + 'debug: ws_p PID =>' + Text.END, ws_p.pid)
    print(Text.BLUE + 'debug: Setting Strategy Monitor to TRUE' + Text.END)

    ## Strategy Monitor
    while nsMain.strategyMonitor:

      retries = 0

      nsMain.runningSniffers = []

      for market in markets:

        if sniffsDict[market].sniffing_p.is_alive():

          nsMain.runningSniffers.append(sniffsDict[market].market)

      ## 
      #  If new market is found terminate current ws_p and restart stategy
      ##
      if nsMain.strategyBypassed and not nsMain.wsConnErr:           

        if ws_p.is_alive():

          ws_p.terminate()
          ws_p.join()

        for market in markets:

          sniffsDict[market].sniffing_p.terminate()

        for market in markets:

          sniffsDict[market].sniffing_p.join()

        nsMain.strategyBypassed = False

        strategyRestart = True

      if strategyRestart:

        markets = Sniff.GetList()
        sniffsDict = createCSniffObjects(markets)

        stream = WSFunction.CreateStream(markets)
        ws_p = SubProcess.GetStream([stream, sniffsDict, nsMain])

        print(Text.BLUE + 'debug: ' + Text.BOLD + str(Stamp.ToISO(current=True)) + Text.END)
        print(Text.BLUE + 'debug: Strategy executing' + Text.END)
        print(Text.BLUE + 'debug: Sniff Dict len => ' + str(len(sniffsDict)) + Text.END)

        for market in markets:

          sniffsDict[market].sniffing_p.start()

        ws_p.start()
        print(Text.BLUE + 'debug: ws_p PID =>' + Text.END, ws_p.pid)

        strategyRestart = False

      if nsMain.wsConnErr:

        nsMain.strategyBypassed = False
        print(Text.BLUE + 'debug: Inside disconnection cycle...' + Text.END)

        while retries <= reConnectionAttempts:

          print(Text.BLUE + 'debug: Retry to test connection => %a' %retries + Text.END)

          if ConnTest.Sequence():

            sleep(60)

            ws_p = SubProcess.GetStream([stream, sniffsDict, nsMain])
            ws_p.start()

            print(Text.BLUE + 'debug: ws_p Reconnection PID =>' + Text.END, ws_p.pid)

            nsMain.wsConnErr = False

            print(Text.BLUE + 'debug: Breaking out retry cycle' + Text.END)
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

      sniffsDict[market].sniffing_p.terminate()

    ws_p.terminate()

    nsMain.newSniffCheck = False

    terminatedMessage = Notify.SetMessage(['Training Tool Terminated'])

    Notify.Send(terminatedMessage)

def main(arg):

  nsMain = Manager().Namespace() 

  nsMain.newSniffCheck = True
  nsMain.strategyMonitor = False
  nsMain.strategyBypassed = False
  nsMain.wsActive = False
  nsMain.wsConnErr = False
  nsMain.initFlag = True
  nsMain.runningSniffers = []

  # strategy_p = Process(name = 'p[strategy]', target = strategy, args = [nsMain])
  strategy_p = Process(name = 'p[strategy]', target = TradeBotSubProcess.Strategy, args = [nsMain])
  strategy_p.start()

  print(Text.PURPLE + 'log: Starting Strategy' + Text.END)

#   checkNewSniff_p = Process(name = 'p[checkForNewSniff]', target = checkForNewSniff, args = [nsMain])
#   checkNewSniff_p = Process(name = 'p[checkForNewSniff]', target = TradeBotSubProcess.CheckForNewSniff, args = [nsMain])
#   checkNewSniff_p.start()
  
#   print(Text.PURPLE + 'log: Starting Check New Sniff' + Text.END)

  strategy_p.join()
#   checkNewSniff_p.join()

  print(Text.PURPLE + 'log: MAIN finished {}'.format(Stamp.ToISO(current=True)) + Text.END)

if __name__ == "__main__":

  main(sys.argv[1:])

