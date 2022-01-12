import os
import sys
import json

from formatting import Text

# import pandas as pd

# import time
# from datetime import datetime as dt

from filemanagement import listDir

from config import wrappedSniffFolder


allowedArgs = ('default', 'training')

classes = {
            'default' : ('target', 'stoploss'),
            'training' : ('completed', 'expired')
          }


def getFiles(cl):

  # completedFiles = os.listdir(wrappedSniffFolder + '/' + classes[cl][0])
  completedFiles = listDir(wrappedSniffFolder + '/' + classes[cl][0])

  # expiredFiles = os.listdir(wrappedSniffFolder + '/' + classes[cl][1])
  expiredFiles = listDir(wrappedSniffFolder + '/' + classes[cl][1])

  return completedFiles, expiredFiles

def getMarkets(files):
    
  markets = []
  
  for file in files:
      
    markets.append(file.split(' ')[2])
      
  return markets

def readFile(folder, fileName, classs):
      
  location = classs + '/' + folder + '/'

  path = os.getcwd() + '/' + wrappedSniffFolder + '/' + location

  try:

    with open(path + fileName) as f:  
      
      jsonData = json.load(f)
  
    return jsonData

  except Exception as e:

    print(Text.RED + 'error: Could not open file => ' + fileName + ' on location: ' + location + Text.END)
    
    print(Text.RED + 'error: ' + str(e) + Text.END)

    return False

def loadLog(folder, market, classs):

  logFile = market + '_log.json'

  jsonLog = readFile(folder, logFile, classs) 

  if jsonLog:

    return jsonLog[market]

  else : return False

def countFlags(files, markets, classs):

  counter = {
              'Target' : 0,
              'Flat' : 0,
              'Stop Limit to Target' : 0,
              'Drag Back to Target' : 0,
              'Stop Limit' : 0,
              'Drag Back' : 0
             }

  for f, market in zip(files, markets):
    
    jsonLog = loadLog(f, market, classs)
    
    if jsonLog:
      if jsonLog['label'] == 'Target':
        counter['Target'] += 1
      elif jsonLog['label'] == 'Flat':
        counter['Flat'] += 1
      elif jsonLog['label'] == 'Stop Limit to Target':
        counter['Stop Limit to Target'] += 1
      elif jsonLog['label'] == 'Drag Back to Target':
        counter['Drag Back to Target'] += 1
      elif jsonLog['label'] == 'Stop Limit':
        counter['Stop Limit'] += 1
      elif jsonLog['label'] == 'Drag Back':
        counter['Drag Back'] += 1

  return counter

def printResults(completed, expired):

  print('COMPLETED')
  print(completed)
  print('EXPIRED')
  print(expired)

def main(cl):

  completedFiles, expiredFiles = getFiles(cl)

  completedMarkets = getMarkets(completedFiles)

  expiredMarkets = getMarkets(expiredFiles)

  completed = countFlags(completedFiles, completedMarkets, classes[cl][0])

  expired = countFlags(expiredFiles, expiredMarkets, classes[cl][1])

  printResults(completed, expired)

if __name__ == '__main__':

  if len(sys.argv[1:]) == 0:

    main('default')  
  
  elif len(sys.argv[1:]) > 1:

    print('Error: Only one argument is allowed')

  elif not sys.argv[1:][0] in allowedArgs:

    print('Error: {} is not a valid option'.format(sys.argv[1:][0]))

  else:

    cl = sys.argv[1:][0]

    main(cl)
