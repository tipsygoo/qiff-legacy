import os
import json

from common.helpers import Stamp
from cmdfunctions import CMD

# from config.cft.directories import ACTIVE_SNIFF_PATH, WRAPPED_SNIFF_PATH


def listDir(directoryPath):

  try:

    files = os.listdir(directoryPath)
    '.DS_Store' in files and files.remove('.DS_Store')  #Remove OSX hidden file

    return files

  except Exception as e:

    print(e)
    return []

def verifyIfFileExists(fileName, directory):

  fileList = listDir(directory)

  if fileList:

    return fileName in fileList

  return False

# def moveFile(filename, sourceFolder, destPath):

#   cmd = ['mv', '-f', filename, destPath]

#   cmdFlag = CMD.Call([cmd], sourceFolder)

#   return cmdFlag

# def removeFile(filename, sourceFolder):

#   cmd = ['rm', filename]

#   cmdFlag = CMD.Call([cmd], sourceFolder)

#   return cmdFlag

# def createRelocationFolder(market, destFolder):

#   relocTimeStamp = Stamp.CurrentISO()

#   newFolderName = str(relocTimeStamp) + ' ' + market

#   cmd = ['mkdir', newFolderName]

#   cmdFlag = CMD.Call([cmd], WRAPPED_SNIFF_PATH + '/' + destFolder)

#   return cmdFlag, newFolderName


class SystemCommand():

  def RemoveFile(filename, cwd):

    cmd = ['rm', filename]
    cmdFlag = CMD.Call([cmd], cwd)

    return cmdFlag

  def RemoveFolderRecursively(folderName, cwd):

    cmd = ['rm', '-r', folderName]
    cmdFlag = CMD.Call([cmd], cwd)

    return cmdFlag

  def MoveFile(filename, destPath, cwd):

    cmd = ['mv', '-f', filename, destPath]
    cmdFlag = CMD.Call([cmd], cwd)

    return cmdFlag

  def MakeDirectory(dirName, cwd):

    cmd = ['mkdir', dirName]
    cmdFlag = CMD.Call([cmd], cwd)

    return cmdFlag


class FileHandling(object):

  def RelocateFolder(folderName, sourcePath, destPath):

    if verifyIfFileExists(folderName, sourcePath):

      newFolder = str(Stamp.CurrentISO()) + ' ' + folderName
      completeDest = os.getcwd() + '/' + destPath + '/' + newFolder

      return True if SystemCommand.MoveFile(folderName, completeDest, sourcePath) else False

    print('Location on disk: ' + folderName + ' does not exist' )
    return False

  def RelocateJsonFile(file, sourcePath, destPath, destFolder):

    if verifyIfFileExists(destFolder, destPath):

      newFolder = str(Stamp.CurrentISO()) + ' ' + file

      if SystemCommand.MakeDirectory(newFolder, destPath + '/' + destFolder):

        fileName = file + '.json'
        completeDest = os.getcwd() + '/' + destPath + '/' + destFolder + '/' + newFolder

        return True if SystemCommand.MoveFile(fileName, completeDest, sourcePath) else False

    print('Location on disk: ' + destFolder + ' does not exist' )
    return False

  def RemoveJsonFile(file, sourcePath):

    fileName = file + '.json'

    if verifyIfFileExists(fileName, sourcePath):

      return True if SystemCommand.RemoveFile(fileName, sourcePath) else False

    print('File not deleted: ' + file)
    return False

  def RemoveSwapFile(file, sourcePath):

    fileName = file + '.swap'

    if verifyIfFileExists(fileName, sourcePath):

      return True if SystemCommand.RemoveFile(fileName, sourcePath) else False

    print('File not deleted: ' + file)
    return False

  # def RelocateActiveSniff(market, destFolder):

  #   if verifyIfFileExists(destFolder, WRAPPED_SNIFF_PATH):

  #     newFolder = str(Stamp.CurrentISO()) + ' ' + market

  #     if SystemCommand.MakeDirectory(newFolder, WRAPPED_SNIFF_PATH + '/' + destFolder):

  #       sniffFile = market + '.json'
  #       destPath = os.getcwd() + '/' + WRAPPED_SNIFF_PATH + '/' + destFolder + '/' + newFolder

  #       return True if SystemCommand.MoveFile(sniffFile, destPath, ACTIVE_SNIFF_PATH) else False

  #     print(Text.RED + 'error: New folder not created: ' + newFolder + Text.END)
  #     return False

  #   print(Text.RED + 'error: Location on disk: ' + destFolder + ' does not exist' + Text.END)
  #   return False

  # def RemoveActiveSniff(market):

  #   fileName = market + '.json'

  #   if verifyIfFileExists(fileName, ACTIVE_SNIFF_PATH):

  #     if SystemCommand.RemoveFile(fileName, ACTIVE_SNIFF_PATH):

  #       return True

  #     print(Text.RED + 'error: Sniff file not deleted ' + market + Text.END)

  #   return False


# class FolderHandling(object):

  # def CreateNewFolder(folderName, destPath):

  #   cmd = ['mkdir', folderName]

  #   cmdFlag = CMD.Call([cmd], destPath)

  #   return cmdFlag

  # def RemoveFolderRecursively(folderName, pathToFolder):

  #   cmd = ['rm', '-r', folderName]

  #   cmdFlag = CMD.Call([cmd], pathToFolder)

  #   return cmdFlag


class JsonFile(object):

  def Load(fileName, pathToFile):

    completePath = pathToFile + '/' + fileName

    try:

      with open(completePath) as f:

        jsonData = json.load(f)

      return jsonData

    except Exception as e:

      print(e)

  def Save(objectData, path):

    filename = objectData + '.json'    

    try:

      dump = json.dumps(objectData)

      with open(path + '/' + filename, "w") as f:

        f.write(dump)  

    except Exception as e:

      print(e)
