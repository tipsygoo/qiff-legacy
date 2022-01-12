import os
import json

from helpers import Stamp
from formatting import Text
from cmdfunctions import CMD

from config import activeSniffFolder, wrappedSniffFolder


def listDir(directoryPath):

  try:
  
    files = os.listdir(directoryPath)

    return files

  except Exception as e:

    print(Text.RED + str(e) + Text.END)

    return []

def verifyIfFileExists(fileName, directory):

  fileList = listDir(directory)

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

    if verifyIfFileExists(destFolder, wrappedSniffFolder):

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


class JsonFile(object):

  def Load(fileName, pathToFile):

    completePath = pathToFile + '/' + fileName

    try:

      with open(completePath) as f:

        jsonData = json.load(f)

      return jsonData

    except Exception as e:

      print(Text.RED + str(e) + Text.END)

