import urllib3, certifi
from urllib.parse import urlencode

from text import Text
from helpers import Stamp

from system import NAME, VERSION

from providers import NOTIFICATION_BOT_TOKEN, NOTIFICATION_CHAT_ID
from providers import TICKETS_BOT_TOKEN, TICKETS_CHAT_ID

from connections import telegramAPI, parseMode, readTimeOut, connectTimeOut


class Notify(object):

  def __init__(self):
    pass

  def Send(message):
      
    http = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs = certifi.where())
  
    url = telegramAPI + '/bot' + NOTIFICATION_BOT_TOKEN + '/'
    sendUrl = url + 'sendMessage?'
    encoded_args = urlencode({'chat_id': NOTIFICATION_CHAT_ID, 'parse_mode' : parseMode, 'text' : message})
    url = sendUrl + encoded_args
    
    try:

      timeout = urllib3.Timeout(connect = connectTimeOut, read = readTimeOut)
    
      requestResponse = http.request('POST', url, timeout = timeout)
      
      if requestResponse.status != 200: 

        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))
          
        print('error: Telegram API error: ' + jsonRequestResponse)
            
    except Exception as e:

      print(str(e))
      print(message)

  def Ticket(market, percent, duration):

    message = setTicketMessage(market, percent, duration)

    http = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs = certifi.where())
  
    url = telegramAPI + '/bot' + TICKETS_BOT_TOKEN + '/'
    sendUrl = url + 'sendMessage?'
    encoded_args = urlencode({'chat_id': TICKETS_CHAT_ID, 'parse_mode' : parseMode, 'text' : message})
    url = sendUrl + encoded_args
    
    try:

      timeout = urllib3.Timeout(connect = connectTimeOut, read = readTimeOut)
    
      requestResponse = http.request('POST', url, timeout = timeout)
      
      if requestResponse.status != 200: 

        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))
          
        print('error: Telegram API error: ' + jsonRequestResponse)
            
    except Exception as e:

      print(str(e))
      print(message)

  def SetMessage(lines): 
      
    header = '<b>{} v{}</b>'.format(NAME, VERSION) + Text.NEWLINE + \
             '<b>' + Stamp.ToNotify() + '</b>' + Text.NEWLINE

    footer = Text.NEWLINE + \
             Text.NEWLINE + '<i>' + 'v' + VERSION + '</i>' + \
             Text.NEWLINE + '<i>' + Stamp.ToNotify() + '</i>'

    message = ''
    
    if lines :
        
      for n in range(0, len(lines)) :
          
        if n < len(lines) - 1:
          
          message = message + lines[n] + Text.NEWLINE

        else:
          
          message = message + lines[n]
  
    message = message + footer

    return message

def setTicketMessage(market, percent, duration):

  header = '<b>TICKET</b>' + Text.NEWLINE + \
            Text.NEWLINE 

  footer =  Text.NEWLINE + \
            Text.NEWLINE + '<i>' + 'v' + VERSION + '</i>' + \
            Text.NEWLINE + '<i>' + Stamp.ToNotify() + '</i>'

  message = 'Market: ' + market + Text.NEWLINE + \
            'Percent: ' + percent + '%' + Text.NEWLINE + \
            'Duration: ' + duration + \
            footer

  return message
