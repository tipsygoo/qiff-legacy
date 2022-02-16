import json
import urllib3, certifi

from urllib.parse import urlencode

from utilities.formatting import Text
from utilities.helpers import Stamp

from system import VERSION

from providers import TICKETS_BOT_TOKEN, TICKETS_CHAT_ID
from providers import DVG_TICKETS_BOT_TOKEN, DVG_TICKETS_CHAT_ID
from providers import NOTIFICATION_BOT_TOKEN, NOTIFICATION_CHAT_ID

from connections import telegramAPI, parseMode, readTimeOut, connectTimeOut


def footer(datetime):

  footer = Text.NEWLINE + \
           Text.NEWLINE + '<i>' + 'v' + VERSION + '</i>' + \
           Text.NEWLINE + '<i>' + datetime + '</i>'

  return footer

class Message():

  def Submit(message, token, chatId):

    http = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs = certifi.where())

    url = telegramAPI + '/bot' + token + '/'
    sendUrl = url + 'sendMessage?'
    encoded_args = urlencode({'chat_id': chatId, 'parse_mode' : parseMode, 'text' : message})
    url = sendUrl + encoded_args

    try:

      timeout = urllib3.Timeout(connect = connectTimeOut, read = readTimeOut)

      response = http.request('POST', url, timeout = timeout)

      if response.status != 200: 

        responseData = json.loads(response.data.decode('utf-8'))

        print('error: Telegram API error: ' + responseData)

    except Exception as e:

      print(str(e), message)

  def Compile(lines):

    message = ''

    for l in lines:

      if l < len(lines) - 1:

        message = message + lines[l] + Text.NEWLINE

      else:

        message = message + lines[l]

    message = message + footer(Stamp.ToNotify())

    return message

  def CreateSniffTicket(market, percent, duration):

    message = 'Market: ' + market + Text.NEWLINE + \
              'Percent: ' + percent + '%' + Text.NEWLINE + \
              'Duration: ' + duration + \
              footer(Stamp.ToNotify())

    return message

  def CreateSignalTicket(signalPair, profit, duration):

    message = 'Signal: ' + signalPair + Text.NEWLINE + \
              'Duration: ' + duration + Text.NEWLINE + \
              'Profit: ' + profit + '%' + \
              footer(Stamp.ToNotify())

    return message


class Notify(object):

  def Send(message):

    Message.Submit(message, NOTIFICATION_BOT_TOKEN, NOTIFICATION_CHAT_ID)

  def Ticket(market, percent, duration):

    message = Message.CreateSniffTicket(market, percent, duration)

    Message.Submit(message, TICKETS_BOT_TOKEN, TICKETS_CHAT_ID)

  def SignalTicket(signalPair, percent, duration):

    message = Message.CreateSignalTicket(signalPair, percent, duration)

    Message.Submit(message, DVG_TICKETS_BOT_TOKEN, DVG_TICKETS_CHAT_ID)

  def SetMessage(lines):

    message = ''

    if lines:

      for n in range(0, len(lines)) :

        if n < len(lines) - 1:

          message = message + lines[n] + Text.NEWLINE

        else:

          message = message + lines[n]

    message = message + footer(Stamp.ToNotify())

    return message
