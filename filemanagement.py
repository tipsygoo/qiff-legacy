import os

from text import Text
from helpers import Stamp
from cmdfunctions import CMD

from config import activeSniffFolder, wrappedSniffFolder


def verifyIfFileExists(fileName, directory):

  fileList = os.listdir(directory)

  if fileList:

    return fileName in fileList

  return False

def moveFile(filename, sourceFolder, destPath):

  cmd = ['mv', '-f', filename, destPath]

  cmdFlag = CMD.Call([cmd], sourceFolder)

  return cmdFlag

def removeFile(filename, sourceFolder):

  cmd = ['rm', filename]

  cmdFlag = CMD.Call([cmd], sourceFolder)

  return cmdFlag

def createRelocationFolder(market, destFolder):

  relocTimeStamp = Stamp.CurrentISO()

  newFolderName = str(relocTimeStamp) + ' ' + market

  cmd = ['mkdir', newFolderName]

  cmdFlag = CMD.Call([cmd], wrappedSniffFolder + '/' + destFolder)

  return cmdFlag, newFolderName


class FileHandling(object):

  def RelocateActiveSniff(market, destFolder):

    structureFlag = verifyIfFileExists(destFolder, wrappedSniffFolder)

    if structureFlag:

      createdFlag, newFolder = createRelocationFolder(market, destFolder)

      if createdFlag:

        destPath = '../../' + wrappedSniffFolder + '/' + destFolder + '/' + newFolder

        sniffFile = market + '.json'

        if moveFile(sniffFile, activeSniffFolder, destPath):

          return True 

        else:

          print(Text.RED + 'error: File not relocated to ' + newFolder + ': ' + market + Text.END)
          return False

      print(Text.RED + 'error: New folder not created: ' + newFolder + Text.END)
      return False

    print(Text.RED + 'error: Location on disk: ' + destFolder + ' does not exist' + Text.END)
    return False

  def RemoveActiveSniff(market):

    fileName = market + '.json'

    if verifyIfFileExists(fileName, activeSniffFolder):

      if removeFile(fileName, activeSniffFolder):

        return True

      print(Text.RED + 'error: Sniff file not deleted ' + market + Text.END)

    return False


class FolderHandling(object):

  def CreateNewFolder(folderName, destPath):

    cmd = ['mkdir', folderName]

    cmdFlag = CMD.Call([cmd], destPath)

    return cmdFlag

  def RemoveFolderRecursively(folderName, pathToFolder):

    cmd = ['rm', '-r', folderName]

    cmdFlag = CMD.Call([cmd], pathToFolder)

    return cmdFlag

