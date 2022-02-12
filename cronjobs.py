from time import sleep
from datetime import datetime as dt

from notify import Notify

from blacklisting import Listings
from exchangeinfo import Exchange

# from baseindicator import init

##
# 5 min wait
# @var=int
##
waitTime = 60 * 5

def checkNow():

  now = dt.today()

  if now.hour == 0:

    return True

  return False

def main():

  while True:

    if checkNow():

      updateMsg1 = Listings.RunUpdates()

      updateMsg2 = Exchange.UpdateInfo()

      # updateMsg3 = init()

      # message = Notify.SetMessage([updateMsg1, updateMsg2, updateMsg3])
      message = Notify.SetMessage([updateMsg1, updateMsg2])

      Notify.Send(message)

      sleep(waitTime * 24)

    else:

      sleep(waitTime)

if __name__ == "__main__":

  main()
