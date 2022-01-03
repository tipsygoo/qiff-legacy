import sys

from config import expireByKlCount
from config import tradeMode, bMODE, sMODE
from config import swipingActive, simultaneousSniffers
from config import targetExitMode, stopLossExitMode, dragBackExitMode
from config import targetExitAllowedMode, stopLossExitAllowedMode, dragBackExitAllowedMode


class Validate(object):

  def Config():

    if bMODE not in tradeMode['BUY'] : sys.exit('bMODE not allowed')

    if sMODE not in tradeMode['SELL'] : sys.exit('sMODE not allowed')

    if targetExitMode not in targetExitAllowedMode : sys.exit('targetExitMode not allowed')

    if stopLossExitMode not in stopLossExitAllowedMode : sys.exit('stopLossExitMode not allowed')

    if dragBackExitMode not in dragBackExitAllowedMode : sys.exit('dragBackExitMode not allowed')

    if stopLossExitMode == 'WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for stopLossExitMode')

    if dragBackExitMode == 'HOLD_WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for dragBackExitMode')

    if dragBackExitMode == 'MITIGATE_WHEN_EXPIRE' and not expireByKlCount : sys.exit('Expired by Kl count is off for dragBackExitMode')

    if swipingActive and simultaneousSniffers <= 1 : sys.exit('simultaneousSniffers has to be greater than 1')

