from utilities.helpers import Stamp
from cmdfunctions import CMD

from config.training.directories import CSNIFF_PATH, ACTIVE_CSNIFF_PATH


class TrainingFolderHandling(object):

  def CreateCSniffFolder(market):

    cmd = ['mkdir', market]

    if not CMD.Call([cmd], ACTIVE_CSNIFF_PATH):

      return False

    return market

  def RelocateCSniffFolder(market, dest):

    sourceDir = ACTIVE_CSNIFF_PATH + '/' + market

    newName = newName = str(Stamp.CurrentISO()) + ' ' + market

    destDir = CSNIFF_PATH + '/' + dest + '/' + newName

    cmd = ['mv', sourceDir, destDir]

    return True if CMD.Call([cmd]) else False
