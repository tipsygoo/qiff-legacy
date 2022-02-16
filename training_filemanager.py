from utilities.helpers import Stamp
from cmdfunctions import CMD

from training_config import csniffersFolder, csniffActiveFolder


class TrainingFolderHandling(object):

  def CreateCSniffFolder(market):

    cmd = ['mkdir', market]

    if not CMD.Call([cmd], csniffActiveFolder):

      return False

    return market

  def RelocateCSniffFolder(market, dest):

    sourceDir = csniffActiveFolder + '/' + market

    newName = newName = str(Stamp.CurrentISO()) + ' ' + market

    destDir = csniffersFolder + '/' + dest + '/' + newName

    cmd = ['mv', sourceDir, destDir]

    return True if CMD.Call([cmd]) else False

