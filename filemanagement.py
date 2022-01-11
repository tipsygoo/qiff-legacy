import os

from text import Text
from helpers import Stamp
from cmdfunctions import CMD

from config import activeSniffFolder, wrappedSniffFolder


# def getListOfFilesInDirectory(wd):

#   cmd = ['ls']

#   try:

#     response, returnCode = CMD.Popen(cmd, wd)

#     if returnCode == 0:

#       fileList = response[0].decode("utf-8").split('\n')

#       return fileList

#   except Exception as e:

#     print(e)

def verifyIfFileExists(fileName, directory):

  # cmd = ['ls']

  # response, returnCode = CMD.Popen(cmd, wd)

  # if returnCode == 0:

  #   fileList = response[0].decode("utf-8").split('\n')

  # fileList = getListOfFilesInDirectory(wd)
  fileList = os.listdir(directory)

  if fileList:

    return fileName in fileList

  return False

  # for f in fileList:

  #   if f == filename:

  #     return True

  # return False

def moveFile(filename, sourceFolder, destPath):

  # if verifyIfFileExists(filename, sourceFolder):

  cmd = ['mv', '-f', filename, destPath]

  cmdFlag = CMD.Call([cmd], sourceFolder)

  return cmdFlag

  # return False

def removeFile(filename, sourceFolder):

  # if verifyIfFileExists(filename, sourceFolder):

  cmd = ['rm', filename]

  cmdFlag = CMD.Call([cmd], sourceFolder)

  return cmdFlag

  # return False

def createRelocationFolder(market, destFolder):

  relocTimeStamp = Stamp.CurrentISO()

  newFolderName = str(relocTimeStamp) + ' ' + market

  cmd = ['mkdir', newFolderName]

  cmdFlag = CMD.Call([cmd], wrappedSniffFolder + '/' + destFolder)

  return cmdFlag, newFolderName


class FileHandling(object):

  def __init__(self):
    pass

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

  def __init__():
    pass

  def CreateNewFolder(folderName, destPath):

    cmd = ['mkdir', folderName]

    cmdFlag = CMD.Call([cmd], destPath)

    return cmdFlag

  def RemoveFolderRecursively(folderName, pathToFolder):

    cmd = ['rm', '-r', folderName]

    cmdFlag = CMD.Call([cmd], pathToFolder)

    return cmdFlag

  # def CreateCSniffFolder(market):

  #   cmd = ['mkdir', market]

  #   if not CMD.Call([cmd], 'training/csniffers'):

  #     return False

  #   return market

  # def RelocateCSniffFolder(market, dest):

  #   if verifyIfFileExists(market, 'training/csniffers'):

  #     sourceDir = 'training/csniffers/' + market

  #     newName = newName = str(Stamp.CurrentISO()) + ' ' + market

  #     destDir = 'training/' + dest + '/' + newName

  #     cmd = ['mv', sourceDir, destDir]

  #     if CMD.Call([cmd]):

  #       return True

  #   return False

