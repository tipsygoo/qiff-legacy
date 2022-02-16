import os
import json

from utilities.helpers import Stamp
from utilities.formatting import Text
from cmdfunctions import CMD

from config.directories.cft import ACTIVE_SNIFF_PATH, WRAPPED_SNIFF_PATH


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

  cmdFlag = CMD.Call([cmd], WRAPPED_SNIFF_PATH + '/' + destFolder)

  return cmdFlag, newFolderName


class SystemCommand():

  def RemoveFile(filename, sourcePath):

    cmd = ['rm', filename]

    cmdFlag = CMD.Call([cmd], sourcePath)

    return cmdFlag

  def MoveFile(filename, sourceFolder, destPath):

    cmd = ['mv', '-f', filename, destPath]

    cmdFlag = CMD.Call([cmd], sourceFolder)

    return cmdFlag

  def MakeDirectory(file, destinationPath, destFolder):

    relocTimeStamp = Stamp.CurrentISO()

    newFolderName = str(relocTimeStamp) + ' ' + file

    cmd = ['mkdir', newFolderName]

    cmdFlag = CMD.Call([cmd], destinationPath + '/' + destFolder)

    return newFolderName, cmdFlag

class FileHandling(object):

  def RelocateFile(file, sourcePath, destPath, destFolder):

    if verifyIfFileExists(destFolder, destPath):

      newFolder, cmdFlag = SystemCommand.MakeDirectory(file, destPath, destFolder)

      if cmdFlag:

        fileName = file + '.json'

        completeDestPath = '../../' + destPath + '/' + destFolder + '/' + newFolder

        return True if SystemCommand.MoveFile(fileName, sourcePath, completeDestPath) else False

    else:

      print('Location on disk: ' + destFolder + ' does not exist' )

    return False

  def RemoveFile(file, sourcePath):

    fileName = file + '.json'

    if verifyIfFileExists(fileName, sourcePath):

      return True if removeFile(fileName, sourcePath) else False

    print('File not deleted: ' + file)

    return False

  def RemoveSwapData(file, sourcePath):

    fileName = file + '.swap'

    if verifyIfFileExists(fileName, sourcePath):

      return True if removeFile(fileName, sourcePath) else False

    print('File not deleted: ' + file)

    return False

  def RelocateActiveSniff(market, destFolder):

    if verifyIfFileExists(destFolder, WRAPPED_SNIFF_PATH):

      createdFlag, newFolder = createRelocationFolder(market, destFolder)

      if createdFlag:

        destPath = '../../' + WRAPPED_SNIFF_PATH + '/' + destFolder + '/' + newFolder

        sniffFile = market + '.json'

        if moveFile(sniffFile, ACTIVE_SNIFF_PATH, destPath):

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

    if verifyIfFileExists(fileName, ACTIVE_SNIFF_PATH):

      if removeFile(fileName, ACTIVE_SNIFF_PATH):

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

