import os
from dotenv import load_dotenv

import json
import urllib3, certifi
from urllib.parse import urlencode

from datetime import datetime as dt

from common.formatting import Text
from common.logging import LogAgent

from config.system.datetime import NOTIFY_STRING
from config.system.network import URL_CONNECT_TIMEOUT, URL_READ_TIMEOUT

load_dotenv()
TELEGRAM_PARSE_MODE = os.getenv('TELEGRAM_PARSE_MODE')
TELEGRAM_API_ENDPOINT = os.getenv('TELEGRAM_API_ENDPOINT')
APP_VERSION = os.getenv('APP_VERSION')


class Notify(object):
    """
    Create notification messages or ticket to send to corresponding telegram channel.
    """
    PARSE_MODE = TELEGRAM_PARSE_MODE
    BOT_ENDPOINT = TELEGRAM_API_ENDPOINT + '/bot'

    HTTP = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs=certifi.where())
    TIMEOUT = urllib3.Timeout(connect=URL_CONNECT_TIMEOUT, read=URL_READ_TIMEOUT)

    def __init__(self, text=None, sniff=None, signal=None, profit=None, duration=None):
        """
        Initialize class attributes.

        Parameters
        ----------
            text (list): a list containing the message line by line
            sniff (str): name of the market
            signal (str): the pair of markets
            profit (str): the percentage value of the trade profit
            duration (str): trade total duration

        Raises
        ---------
            ValueError
        """
        self.text = text
        self.sniff = sniff
        self.signal = signal
        self.profit = profit
        self.duration = duration

        self._message = ''

        if text:
            self.constructMessage()
            self.constructUrl()
        elif sniff:
            self.sniffTicket()
            self.constructUrl()
        elif signal:
            self.signalTicket()
            self.constructUrl()
        else:
            raise ValueError('Text, sniff or signal must be specified.')

    def __str__(self):
        """
        Custom string for an object.
        """
        if self.text:
            customStr = f"""
            Text: {self.text}
            """
        elif self.sniff:
            customStr = f"""
            Sniff: {self.sniff}
            Profit: {self.profit}
            Duration: {self.duration}
            """
        elif self.signal:
            customStr = f"""
            Signal: {self.signal}
            Profit: {self.profit}
            Duration: {self.duration}
            """

        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'Notify("{self.text}", "{self.sniff}", "{self.signal}", "{self.profit}", "{self.duration}")'

    @property
    def message(self):
        return self._message

    @property
    def url(self):
        return self._url

    @staticmethod
    def footer(date):
        """
        Create string that conforms a standard footer for all messages.

        Returns
        ----------
            str
        """
        footer = Text.NEWLINE + \
                 Text.NEWLINE + '<i>' + 'v' + APP_VERSION + '</i>' + \
                 Text.NEWLINE + '<i>' + date + '</i>'

        return footer

    @classmethod
    def notify(cls, **kargs):
        """
        Create notification instance and submit message.
        """
        notifyInst = cls(**kargs)
        notifyInst.submit()        

    def updateMessage(self, text):
        """
        Create a new message from text array.

        Parameters
        ----------
            text (list): a list containing the message line by line
        """
        self.text = text

        self._message = ''
        self.constructMessage()
        self.constructUrl()

    def constructMessage(self):
        """
        Parse text array to construct readable message and add footer at the end.
        """
        for n in range(len(self.text)):
            if n < len(self.text) - 1:
                self._message = self._message + self.text[n] + Text.NEWLINE
            else:
                self._message = self._message + self.text[n]

        self._message = self._message + self.footer(dt.now().strftime(NOTIFY_STRING))

        self.__chatid = os.getenv('TELEGRAM_NTF_CHAT_ID')
        self.__token = os.getenv('TELEGRAM_NTF_BOT_TOKEN')

    def sniffTicket(self):
        """
        Create sniff ticket for completion notification.
        """
        if not self.sniff or not self.profit or not self.duration:
            raise ValueError('Sniff, profit and duration must be specified')

        self._message = 'Market: ' + self.sniff + Text.NEWLINE + \
                        'Profit: ' + self.profit + '%' + Text.NEWLINE + \
                        'Duration: ' + self.duration + \
                        self.footer(dt.now().strftime(NOTIFY_STRING))

        self.__chatid = os.getenv('TELEGRAM_CFT_CHAT_ID')
        self.__token = os.getenv('TELEGRAM_CFT_BOT_TOKEN')

    def signalTicket(self):
        """
        Create signal ticket for completion notification.
        """
        if not self.signal or not self.profit or not self.duration:
            raise ValueError('Signal, profit and duration must be specified')

        self._message = 'Signal: ' + self.signal + Text.NEWLINE + \
                        'Profit: ' + self.profit + '%' + Text.NEWLINE + \
                        'Duration: ' + self.duration + \
                        self.footer(dt.now().strftime(NOTIFY_STRING))

        self.__chatid = os.getenv('TELEGRAM_PDT_CHAT_ID')
        self.__token = os.getenv('TELEGRAM_PDT_BOT_TOKEN')

    def constructUrl(self):
        """
        Create complete url with message and proper notification channel.
        """
        baseUrl = Notify.BOT_ENDPOINT + self.__token + '/' + 'sendMessage?'
        encodedArgs = urlencode({'chat_id': self.__chatid, 'parse_mode': Notify.PARSE_MODE, 'text': self._message})

        self._url = baseUrl + encodedArgs

    def submit(self):
        """
        Post request to chatbot api endpoint.
        """
        try:
            response = Notify.HTTP.request('POST', self._url, timeout=Notify.TIMEOUT)

            if response.status != 200:
                data = json.loads(response.data.decode('utf-8'))
                errMsg = str(data['error_code']) + ' ' + data['description']
                LogAgent.append('API', __file__, 'Notify.submit', errMsg)

        except Exception as e:
            LogAgent.append('NETWORK', __file__, 'Notify.submit', str(e))
