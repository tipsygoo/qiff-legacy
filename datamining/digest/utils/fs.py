import sys
import pandas as pd

from filesystem.interface import listDir, makeDirectory, removeFolderRecursively

from config.datamining.directories import TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER
from config.datamining.directories import MINING_DATA_PATH, TRADEPOINTS_FOLDER, MERGED_INFO_FOLDER

from config.datamining.digest import TRADEPOINT_CLASS

tradepointsPath = MINING_DATA_PATH + '/' + TRADEPOINTS_FOLDER
mergedDataPath = MINING_DATA_PATH + '/' + MERGED_INFO_FOLDER


def pathVerification(window, market, folder):
    """
    Verify if subfolders for tradepoints exist, otherwise create them

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        folder (str): name of subfolder inside market directory

    Returns
    ----------
        str: complete path to 'folder'
    """
    folders = listDir(tradepointsPath)
    if not window in folders:
        if not makeDirectory(window, tradepointsPath):
            sys.exit(window + ' folder not created')

    folders = listDir(tradepointsPath + '/' + window)
    if market not in folders:
        if not makeDirectory(market, tradepointsPath + '/' + window):
            sys.exit('{} folder in {} not created'.format(market, window))

    folders = listDir(tradepointsPath + '/' + window + '/' + market)
    if folder not in folders:
        if not makeDirectory(folder, tradepointsPath + '/' + window + '/' + market):
            sys.exit('{} folder in {} not created'.format(folder, window + '/' + market))

    return tradepointsPath + '/' + window + '/' + market + '/' + folder

def dataPathVerification(window, market):
    """
    Calls pathVerification function passing TRADEPOINTS_DATA_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        str
    """
    path = pathVerification(window, market, TRADEPOINTS_DATA_FOLDER)

    return path

def featuresPathVerification(window, market):
    """
    Calls pathVerification function passing TRADEPOINTS_FEATURES_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        str
    """
    path = pathVerification(window, market, TRADEPOINTS_FEATURES_FOLDER)

    return path

def folderVerification(window, market, folder):
    """
    Verify if subfolders for tradepoints exist and return a flag
    
    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        folder (str): name of subfolder inside market directory

    Returns
    ----------
        bool
    """
    folders = listDir(tradepointsPath)

    if window in folders:
        folders = listDir(tradepointsPath + '/' + window)
        if market in folders:
            folders = listDir(tradepointsPath + '/' + window + '/' + market)
            if folder in folders:
                return True

    return False

def dataFolderVerification(window, market):
    """
    Calls folderVerification functions passing TRADEPOINTS_DATA_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        bool
    """
    return folderVerification(window, market, TRADEPOINTS_DATA_FOLDER)

def featuresFolderVerification(window, market):
    """
    Calls folderVerification functions passing TRADEPOINTS_FEATURES_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        bool
    """
    return folderVerification(window, market, TRADEPOINTS_FEATURES_FOLDER)

def filesExist(window, market, folder):
    """
    Verify if digested files for tradepoints exist

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        folder (str): name of subfolder inside market directory

    Returns
    ----------
        bool
    """
    folders = listDir(tradepointsPath + '/' + window)

    if market in folders:
        folders = listDir(tradepointsPath + '/' + window + '/' + market)
        if folder in folders:
            files = listDir(tradepointsPath + '/' + window + '/' + market + '/' + folder)
            for clss in TRADEPOINT_CLASS:
                if clss not in files:
                    print('{} in {} tradepoints {} directory incomplete'.format(market, window, folder))
                    return False

            return True

    return False

def tradepointsExist(window, market):
    """
    Calls filesExist function with TRADEPOINTS_DATA_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        bool
    """
    return filesExist(window, market, TRADEPOINTS_DATA_FOLDER)

def featuresExist(window, market):
    """
    Calls filesExist fucntion with TRADEPOINTS_FEATURES_FOLDER

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name

    Returns
    ----------
        bool
    """
    return filesExist(window, market, TRADEPOINTS_FEATURES_FOLDER)

def windowFolderVerification(window):
    """
    Verification if a window folder exists in tradepoints

    Parameters
    ----------
        window (str): Folder name corresponding to the window

    Returns
    ----------
        bool
    """
    windows = listDir(tradepointsPath)

    return True if window in windows else False

def loadTradepoints(window, market, clss, folder):
    """
    Loads tradepoints digested information

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        clss (str): name of the classification of tradepoints to be loaded
        folder (str): name of subfolder inside market directory

    Returns
    ----------
        pandas DataFrame
    """
    path = tradepointsPath + '/' + window + '/' + market + '/' + folder
    df = pd.read_csv(path + '/' + clss)

    return df    

def loadTradepointsData(window, market, clss):
    """
    Calls loadTradepoints function for digested data

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        clss (str): name of the classification of tradepoints to be loaded

    Returns
    ----------
        pandas DataFrame
    """
    df = loadTradepoints(window, market, clss, TRADEPOINTS_DATA_FOLDER)

    return df

def loadTradepointsFeatures(window, market, clss):
    """
    Calls loadTradepoints function digested features

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        clss (str): name of the classification of tradepoints to be loaded

    Returns
    ----------
        pandas DataFrame  
    """
    df = loadTradepoints(window, market, clss, TRADEPOINTS_FEATURES_FOLDER)

    return df

def deleteFolder(window, market, folder):
    """
    Delete tradepoints market subdirectory (folder)

    Parameters
    ----------
        window (str): directory name of the window
        market (str): market name
        folder (str): name of subfolder inside market directory

    Returns
    ----------
        bool
    """
    cwd = tradepointsPath + '/' + window + '/' + market

    return removeFolderRecursively(folder, cwd)

def createMergedDataFolder(destFolder):
    """
    Creates folder to store dataset with all merged information.

    Parameters
    ----------
        destFolder (str): The name of the folder that is going to be created

    Returns
    ----------
        bool
    """
    return makeDirectory(destFolder, mergedDataPath)
