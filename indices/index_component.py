from time import sleep

import numpy as np
from multiprocessing import Process, Queue

from dataframe import dataframe


class IndexComponent(object):
    """
    Manage the update in realtime of klines stream for an individual market.
    """
    def __init__(self, App, Ind, Cmt, market, interval):
        """
        Initialize class attributes.

        Parameters
        ----------
            App (NamespaceProxy): application's control variables
            Ind (NamespaceProxy): index's control variables.
            Cmt (DictProxy): index components' data storage.
            market (str): name of the market
        """
        self.app = App
        self.ind = Ind
        self.cmt = Cmt

        self.market = market
        self.interval = interval
        self.wsStreamsQ = Queue()

        self.component_p = Process(name=f'p[{self.market}.component]', target=self.component)

    def __str__(self):
        """
        Custom string for an object.
        """
        customStr = f"""
        Index: {self.ind.Name}
        Market: {self.market}
        Interval: {self.interval}
        """

        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'IndexComponent("{self.ind.Name}", "{self.market}", "{self.interval}")'

    @classmethod
    def instantiate(cls, App, Ind, Cmt, markets, interval):
        """
        Create instances from a list of markets.

        Parameters
        ----------
            App (NamespaceProxy): application's control variables
            Ind (NamespaceProxy): index's control variables.
            Cmt (DictProxy): index components' data storage.
            markets (list): names of all markets to instantiate.
            interval (str): time interval of the index ('1h', '1w').

        Returns
        ----------
            dict
        """
        instances = dict((market, None) for market in markets)
        for market in markets:
            instances[market] = cls(
                App,
                Ind,
                Cmt,
                market,
                interval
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

    def component(self):
        """
        Update market element klines with ws server string streams.
        """
        self.initialize()

        # Wait for indicator ws streams and strategy to start.
        while not self.ind.Ws_Active or not self.app.Strategy_Monitor:
            sleep(1)

        while self.app.Strategy_Monitor:
            if not self.wsStreamsQ.empty():
                self.updateKlines()
                self.cmt[self.market] = self.klines[['High Price', 'Low Price', 'Close Price', 'Quote Asset Volume']]

            sleep(1)

        print(f'{self.ind.Name} component terminated -> {self.component_p.name} PID {self.component_p.pid}')

    def initialize(self):
        """
        Initialize klines from server.

        Returns
        ----------
            bool
        """
        self.klines = dataframe.klines(self.market, self.interval)
        if not self.klines.empty:
            self.klines['K Close?'] = int(True)
            print('Initialized => ' + self.market)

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
