from filesystem.interface import listDir, makeDirectory

from config.datamining.directories import MINING_DATA_PATH, MERGED_INFO_FOLDER, FITTED_MODELS

fittedModelPath = MINING_DATA_PATH + '/' + FITTED_MODELS
mergedDataPath = MINING_DATA_PATH + '/' + MERGED_INFO_FOLDER


def mergedFiles():
    """
    Returns a list containing the sorted folder found in merged data path

    Returns
    ----------
        list
    """
    files = listDir(mergedDataPath)
    files.sort()

    return files

def getDirectory(dir):
    """
    Retrieves the folder in which data files are contained, if folder given in opts is found
    the script will work with files on that folder if not the last folder will be returned.

    Parameters
    ----------
        folder (str): Name of the folder for merged data

    Returns
    ----------
        str
    """
    mergedFolders = mergedFiles()
    if dir in mergedFolders:
        return dir

    return mergedFolders[-1]

def verifyIfFolderExistInModelsPath(folder):
    """
    Veify folder exists in fitted models path

    Parameters
    ----------
        folder (str): Name of the folder for verification

    Returns
    ----------
        bool
    """
    folders = listDir(fittedModelPath)

    return True if folder in folders else False

def createFolderForModel(destFolder):
    """
    Creates folder to store binary fitted model

    Parameters
    ----------
        destFolder (str): The name of the folder that is going to be created

    Returns
    ----------
        bool
    """
    return makeDirectory(destFolder, fittedModelPath)
