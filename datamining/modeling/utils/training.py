import sys
from datetime import datetime as dt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from filesystem.io import writePickle

from datamining.modeling.utils.fs import verifyIfFolderExistInModelsPath, createFolderForModel

from config.datamining.directories import MINING_DATA_PATH, FITTED_MODELS
from config.datamining.modeling import TRAIN_TEST_SPLIT

fittedModelPath = MINING_DATA_PATH + '/' + FITTED_MODELS


def splitSummary(columns, category):
    """
    Print split summary

    Parameters
    ----------
        columns (list): Columns representing each feature
        category (str): Name of category column
    """
    print('\nSPLITTING DATASET\n')
    print('FEATURES', '\n')  
    print(columns, '\n')
    print('CATEGORY', '\n')
    print(category, '\n')

def splitTrainTest(df):
    """
    Splits dataset into train and test sets for features and classes

    Parameters
    ----------
        df (pandas DataFrame): dataset to split

    Returns
    ----------
        (pandas DataFrame, pandas DataFrame, pandas DataFrame, pandas DataFrame)
    """
    splitSummary(df.columns[:-1], df.columns[-1])

    X = df[df.columns[:-1]] ; y = df[df.columns[-1]]

    X_array = df.values[:,0:-1] ; y_array = df.values[:,-1]

    X_train, X_validation, y_train, y_validation = train_test_split(X, y, test_size=TRAIN_TEST_SPLIT, random_state=None)

    return (X_train, X_validation, y_train, y_validation, X_array, y_array)

def fitModel(X, y, hp):
    """
    Initialize and fit model

    Parameters
    ----------
        X (pandas DataFrame): Dataset containing features' values
        y (pandas Series): Series with the corresponding classes
        hp (dict): Hyper params for the model

    Returns
    ----------
        sklearn model
    """
    rfc = RandomForestClassifier(
        n_estimators=hp['n_estimators'], max_depth=hp['max_depth'],
        max_features=hp['max_features'], random_state=hp['random_state']
    )
    rfc.fit(X, y)

    return rfc

def dumpModel(folder, model, baseName):
    """
    Creates file name and dump model binary in the corresponding folder

    Parameters
    ----------
        folder (str): Folder in which file will be stored
        model (sklearn model): Current fitted model
        baseName (str): Base name for the binary file
    """
    filename = baseName + dt.now().strftime('_%Y%m%d_%H%M%S')

    if not verifyIfFolderExistInModelsPath(folder) and not createFolderForModel(folder):
        sys.exit('Destination folder not created')

    writePickle(fittedModelPath + '/' + folder, filename, model)

    print('Model "{}" dumped in folder {}'.format(filename, folder))
