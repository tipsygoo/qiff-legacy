import ssl
import json
import websocket

from utilities.formatting import Text
from notify import Notify

from connections import binanceSocket

from config.cft.indicators import TRADE_INTERVAL


class WSFunction(object):

  def CreateStream(markets):

    stream = ''

    totalMarkets = len(markets)

    if totalMarkets > 1 :

      for n in range(0, totalMarkets):

        market = markets[n].lower()

        if n < totalMarkets - 1:

          stream = stream + market + '@kline_' + TRADE_INTERVAL + '/'

        else:

          stream = stream + market + '@kline_' + TRADE_INTERVAL

    elif totalMarkets:

      stream = markets[0].lower() + '@kline_' + TRADE_INTERVAL

    return stream

  def GetStream(stream, sniffers, nsMain):

    nsMain.wsActive = True

    markets = len(stream.split('/'))

    url = binanceSocket + '/stream?streams=' + stream if markets > 1 else binanceSocket + '/ws/' + stream

    ws = websocket.create_connection(url, sslopt = {'cert_reqs': ssl.CERT_NONE})    

    while nsMain.wsActive: 

      try:

        stream_result = ws.recv()

        json_stream = json.loads(stream_result)['data'] if markets > 1 else json.loads(stream_result)

        market = json_stream['s']           

        sniffers[market].jsonQ.put(json_stream)
 
      except Exception as e: 

        print(Text.RED + 'error: ' + Text.BOLD + str(e) + Text.END)

        if str(e) != '[Errno 110] Connection timed out':

          message = Notify.SetMessage(['Web Socket Disconnected', '<b>' + str(e) + '</b>'])

          Notify.Send(message)

        nsMain.wsActive = False

        nsMain.wsConnErr = True

    ws.close()

    print(Text.BLUE + 'Websocket closed' + Text.END)

    nsMain.strategyRestart = True if not nsMain.wsConnErr else False

