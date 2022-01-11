from helpers import Stamp
from cmdfunctions import CMD

from configfortraining import csniffersPath, activeCSniffPath


class TrainingFolderHandling(object):

  def CreateCSniffFolder(market):

    cmd = ['mkdir', market]

    if not CMD.Call([cmd], activeCSniffPath):

      return False

    return market

  def RelocateCSniffFolder(market, dest):

    sourceDir = activeCSniffPath + '/' + market

    newName = newName = str(Stamp.CurrentISO()) + ' ' + market

    destDir = csniffersPath + '/' + dest + '/' + newName

    cmd = ['mv', sourceDir, destDir]

    return True if CMD.Call([cmd]) else False

