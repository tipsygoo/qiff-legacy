from text import Text
from helpers import Stamp
from cmdfunctions import CMD

from config import activeSniffFolder, wrappedSniffFolder


def verifyIfFileExists(filename, wd = False):

  cmd = ['ls']

  response, returnCode = CMD.Popen(cmd, wd)

  if returnCode == 0:

    fileList = response[0].decode("utf-8").split('\n')

    for f in fileList:

      if f == filename:

        return True

  return False

def moveFile(sourceFolder, filename, destPath):

  if verifyIfFileExists(filename, sourceFolder):

    cmd = ['mv', '-f', filename, destPath]
    # cmd = ['mv', '-f', filename, '../../' + destPath]

    cmdFlag = CMD.Call([cmd], sourceFolder)

    return cmdFlag

  return False

def removeFile(sourceFolder, filename):

  if verifyIfFileExists(filename, sourceFolder):

    cmd = ['rm', filename]

    cmdFlag = CMD.Call([cmd], sourceFolder)

    return cmdFlag

  return False

def createNewRelocationFolder(market, destFolder):

  relocTimeStamp = Stamp.CurrentISO()

  newFolderName = str(relocTimeStamp) + ' ' + market

  cmd = ['mkdir', newFolderName]

  cmdFlag = CMD.Call([cmd], wrappedSniffFolder + '/' + destFolder)

  return cmdFlag, newFolderName


class FileHandling(object):

  def __init__(self):
    pass

  def Relocate(market, destFolder):

    structureFlag = verifyIfFileExists(destFolder, wrappedSniffFolder)

    if structureFlag:

      createdFlag, newFolder = createNewRelocationFolder(market, destFolder)

      if createdFlag:

        destPath = '../../' + wrappedSniffFolder + '/' + destFolder + '/' + newFolder

        sniffFile = market + '.json'

        if moveFile(activeSniffFolder, sniffFile, destPath):
        # if relocateSniff(market, destPath):

          return True 

        else:

          print(Text.RED + 'error: File not relocated to ' + newFolder + ': ' + market + Text.END)
          return False

      print(Text.RED + 'error: New folder not created: ' + newFolder + Text.END)
      return False

    print(Text.RED + 'error: Location on disk: ' + destFolder + ' does not exist' + Text.END)
    return False

  def Remove(market):

    fileName = market + '.json'

    if removeFile(activeSniffFolder, fileName):
    # if deleteSniff(market):

      return True

    print(Text.RED + 'error: Sniff file not deleted correctly ' + market + Text.END)
    return False

class FolderHandling(object):

  def __init__():
    pass

  def CreateCSniffFolder(market):

    cmd = ['mkdir', market]

    if not CMD.Call([cmd], 'training/csniffers'):

      return False

    return market

  def RelocateCSniffFolder(market, dest):

    if verifyIfFileExists(market, 'training/csniffers'):

      sourceDir = 'training/csniffers/' + market

      newName = newName = str(Stamp.CurrentISO()) + ' ' + market

      destDir = 'training/' + dest + '/' + newName

      cmd = ['mv', sourceDir, destDir]

      if CMD.Call([cmd]):

        return True

    return False

# def verifyFile(name, wd = False):

#   cmd = ['ls']

#   response, rtnCode = CMD.Popen(cmd, wd)

#   if rtnCode == 0:

#     fileList = response[0].decode("utf-8").split('\n')

#     for f in fileList:

#         if f == name:

#           return True

#   return False

# def relocateSniff(market, destPath):

#   sniffFile = market + '.json' 

#   mvFlag = moveFile(activeSniffFolder, sniffFile, destPath)

#   return mvFlag

# def deleteSniff(market):

#   fileName = market + '.json'

#   removeFlag = removeFile(activeSniffFolder, fileName)

#   return removeFlag

