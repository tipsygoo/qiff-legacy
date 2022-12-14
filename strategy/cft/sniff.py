import numpy as np
import pandas as pd

from time import sleep
from multiprocessing import Process, Queue, Manager

from common.logging import LogAgent

from dataframe import dataframe

from strategy.cft.analysis import events, sweep, features

from filesystem.io import writePickle, readPickle
from filesystem.interface import listDir, makeDirectory, removeFolderRecursively

from strategy.cft.trade.inspection import tradeInspection
from strategy.cft.trade.inspection_mocked import tradeInspection as mockedInspection

from exchange import exinfo
from controllers.exinfo_controllers import exinfo_read

from controllers.sniff_controllers.trade import sniffdata_trade_read
from controllers.sniff_controllers.exchange import sniffdata_exchange_update
from controllers.sniff_controllers.sniff import sniff_api, sniffdata, sniffdata_read

from dataframe.headers.klines import KLS_HEADERS

from config.strategy.cft.stages import TRADE_STAGE
from config.strategy.cft.trade import TRADE_INTERVAL
from config.strategy.cft.scheme import SWEEP_ANALYSIS
from config.strategy.cft.directories import MARKET_TEMPDATA_DIR


class Sniff(object):
    """
    Manage the update in realtime of klines stream for an individual market.
    Compute features and extract forecast data to fit model.
    """
    def __init__(self, App, market, data):
        """
        Initialize class attributes.

        Parameters
        ----------
            App (NamespaceProxy): application's control variables
            market (str): market name
            data (dict): sniff information
        """
        self.app = App

        self.market = market
        self.data = data

        self.QWait = True
        self.imAlive = True

        self.wsStreamsQ = Queue()
        self.klines = pd.DataFrame(columns=KLS_HEADERS)

        self.sniffer_p = Process(name=f'p[{market}.sniffer]', target=self.sniffer)

    def __str__(self):
        """
        Custom string for an object.
        """
        customStr = f"""
        Sniff: {self.market}
        """

        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'Sniff("{self.market}")'

    @classmethod
    def instantiate(cls, App, markets, active):
        """
        Create instances from a list of markets.
        Sniff data is loaded from records if market is already active.
        Sniff data is constructed in memory if market is recently new-found.

        Parameters
        ----------
            App (NamespaceProxy): application's control variables.
            markets (list): names of all markets to instantiate.
            active (list): sniffers that are already active.

        Returns
        ----------
            dict
        """
        exSymbols = exinfo_read.binanceSymbols()
        instances = dict((market, None) for market in markets)
        for market in markets:
            # Retrieve sniff data or construct sniff in memory.
            if market in active:
                sniffData = sniff_api.load(market)
            else:
                sniffData = sniffdata.construct(market)

            filters = exinfo.marketFilters(market, exSymbols)
            precisions = exinfo.marketPrecision(market, exSymbols)

            sniffdata.exchangefield(sniffData)
            sniffdata_exchange_update.filters(sniffData, filters)
            sniffdata_exchange_update.precisions(sniffData, precisions)

            instances[market] = cls(
                App,
                market,
                sniffData
            )

        return instances

    @staticmethod
    def klineArray(stream):
        """
        Arange streamed kline information into a 1d array.

        Parameters
        ----------
            stream (dict): raw wss kline stream

        Returns
        ----------
            numpy.ndarray
        """
        kline = stream['k']
        return np.array([
            kline['t'],
            float(kline['o']),
            float(kline['h']),
            float(kline['l']),
            float(kline['c']),
            float(kline['v']),
            kline['T'],
            float(kline['q']),
            float(kline['n']),
            float(kline['V']),
            float(kline['Q']),
            int(kline['x'])
        ])

    def sniffer(self):
        """
        While app is running and not restarting wait for stream string from
        server to updated klines.

        Compute features and forecast data while trade stage is 0, inspect
        market otherwise.
        """
        Sff = Manager().Namespace()

        if sniffdata_trade_read.stage(self.data) == 0 and not self.initialize():
            self.imAlive = False

            LogAgent.append('ERROR', __file__, 'Sniff.sniffer', f'Could not retrieve klines {self.market}', verbose=True)

        # Wait for ws streams.
        while not self.app.Ws_Active:
            sleep(1)

        while self.imAlive and self.app.Strategy_Monitor and not self.app.Strategy_Restart:
            if not self.wsStreamsQ.empty() or not self.QWait:
                inspect = True
                self.updateKlines()

                stage = sniffdata_trade_read.stage(self.data)
                if TRADE_STAGE[stage] == 'FORCASTING':
                    inspect = False
                    highamp = events.highamp(self.klines)

                    if SWEEP_ANALYSIS and not highamp:
                        if sniffdata_read.sweepframe(self.data) == sweep.currentframe(self.app.Tops_UpdateTime, self.app.Sweep_Frames):
                            inspect = True
                            features.compute(self.klines, Sff)
                            self.forecastTrade, self.forecastTrail = features.forecast(Sff)
                    elif not highamp:
                        inspect = True
                        features.compute(self.klines, Sff)
                        self.forecastTrade, self.forecastTrail = features.forecast(Sff)

                if self.imAlive and inspect:
                    if not self.app.Mocked_Trading:
                        tradeInspection(self)
                        # print('DEBUG: not mocked inspection')
                    else:
                        mockedInspection(self)
                elif self.imAlive and not inspect:
                    sleep(1)
            else:
                sleep(1)

        self.wsStreamsQ.close()
        stage = sniffdata_trade_read.stage(self.data)
        if self.app.Strategy_Restart and  TRADE_STAGE[stage] == 'FORCASTING':
            self.__storeKlines()

        print(f'Sniffer terminated -> {self.sniffer_p.name} PID {self.sniffer_p.pid}')

    def initialize(self):
        """
        Initialize sniff klines data either from server or from temporary file.

        Returns
        ----------
            bool
        """
        if self.market not in listDir(MARKET_TEMPDATA_DIR):
            self.klines = dataframe.klines(self.market, TRADE_INTERVAL)
            if not self.klines.empty:
                self.klines['K Close?'] = int(True)
                print('Initialized => ' + self.market)
        else:
            self.__loadKlines()
            not self.klines.empty and print('Loaded => ' + self.market)

        return not self.klines.empty

    def updateKlines(self):
        """
        Get stream from queue while there are pending streams.
        Update klines according to 'K Close?' flag.
        """
        # while self.wsStreamsQ.qsize() > 0:   # qsize() not supported by macos
        stream = self.wsStreamsQ.get()
        n = self.klines.shape[0]
        m = n-1 if n > 0 else 0
        if not self.klines.empty and not self.klines.iloc[m]['K Close?']:
            self.klines.loc[m] = self.klineArray(stream)
        else:
            self.klines.loc[n] = self.klineArray(stream)

    def __loadKlines(self):
        """
        Load sniff's klines from temporary data storage.
        """
        klines = readPickle(MARKET_TEMPDATA_DIR + '/' + self.market, 'klines')
        removeFolderRecursively(self.market, MARKET_TEMPDATA_DIR)

        self.klines = klines if isinstance(klines, pd.DataFrame) else pd.DataFrame()

    def __storeKlines(self):
        """
        Store sniff's klines information in temporay data storage.
        """
        if makeDirectory(self.market, MARKET_TEMPDATA_DIR):
            writePickle(MARKET_TEMPDATA_DIR + '/' + self.market, 'klines', self.klines)

    def killme(self):
        """
        Manually terminate sniff's process.
        """
        self.imAlive = False

    def bypassQWait(self):
        """
        Don't wait for stream to be in Q to execute next analysis cycle.
        """
        self.QWait = False

    def setQWait(self):
        """
        Set waiting for Q.
        """
        self.QWait = True
