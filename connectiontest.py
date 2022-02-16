from time import sleep

from utilities.formatting import Text
from cmdfunctions import CMD

##
# Reconnection attempts after connection fails
# @var=int
##
reConnectionAttempts = 3

availableNetworkAdapters = ('enp2s0', 'enp3s0', 'wlp1s0')

networkAdaptersInUse = ['enp3s0']


class ConnTest(object):

  def Sequence():

    layer = 'Physical Adapters'

    if ConnTest.PhysicalAdapters():

      layer = 'Network'

      if ConnTest.Internet():

        layer = 'Binance API'

        if ConnTest.BinanceApi():

          return True, ''

    return False, layer

  def PhysicalAdapters():

    print(Text.BLUE + 'Testing physical adapters' + Text.END)

    states = verifyAllAdaptersState()

    if not states:

      return False

    for adapter in networkAdaptersInUse:

      if states[adapter] != 100:

        print('Reseting {} network interface'.format(adapter))

        resetStatus = adapterReset(adapter)

        if not resetStatus:

          return False

    return True

  def Internet():
    
    print(Text.BLUE + 'Testing internet connection' + Text.END)

    if internetPingTest():

      return True

    return False

  def BinanceApi():
    
    print(Text.BLUE + 'Testing Binance API connection' + Text.END)

    if binaceApiPingTest():

      return True
    
    return False

def verifyAllAdaptersState():

  states = {}

  for adapter in networkAdaptersInUse:

    runScript = ['./conntest/adapterstate.sh', adapter]

    cmdResponse, returnCode = CMD.Popen([runScript])

    if returnCode != 0:

      response = cmdResponse[1].decode("utf-8")

      print(Text.RED + str(response) + Text.END)

      return False

    response = cmdResponse[0].decode("utf-8").split(':')

    state = int(response[1].strip().split(' ')[0])

    states[adapter] = state

  return states

def verifyAdapterState(adapter):

  runScript = ['./conntest/adapterstate.sh', adapter]

  cmdResponse, returnCode = CMD.Popen([runScript])

  if returnCode != 0:

    response = cmdResponse[1].decode("utf-8")

    print(Text.RED + str(response) + Text.END)

    return False

  response = cmdResponse[0].decode("utf-8").split(':')

  state = int(response[1].strip().split(' ')[0])

  return state

def disconnectAdapter(adapter):
  
  disconnectCMD = ['nmcli', 'device', 'disconnect', adapter]

  cmdResponse, returnCode = CMD.Popen([disconnectCMD])

  if returnCode != 0:

    response = cmdResponse[1].decode("utf-8")

    print(Text.RED + str(response) + Text.END)

    return False

  return True

def connectAdapter(adapter):

  connectCMD = ['nmcli', 'device', 'connect', adapter]

  cmdResponse, returnCode = CMD.Popen([connectCMD])

  if returnCode != 0:

    response = cmdResponse[1].decode("utf-8")

    print(Text.RED + str(response) + Text.END)

    return False

  return True

def adapterReset(adapter):

  connected = connectAdapter(adapter)

  if connected:

    sleep(60)

    state = verifyAdapterState(adapter)

    if state == 100:

      return True

  return False

def internetPingTest():

  runScript = ['./conntest/pinginternet.sh']

  cmdResponse, returnCode = CMD.Popen([runScript])

  if returnCode != 0:

    response = cmdResponse[1].decode("utf-8")

    print(Text.RED + str(response) + Text.END)

    return False

  return True

def binaceApiPingTest():

  runScript = ['./conntest/pingapi.sh']

  cmdResponse, returnCode = CMD.Popen([runScript])

  if returnCode != 0:

    response = cmdResponse[1].decode("utf-8")

    print(Text.RED + str(response) + Text.END)

    return False

  return True

