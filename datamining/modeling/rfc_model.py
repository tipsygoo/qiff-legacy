#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import math
import pandas as pd
from sklearn.metrics import classification_report

from datamining.modeling.utils.fs import getDirectory
from datamining.modeling.utils.cliopts import parseOptions

from datamining.modeling.utils.dataset import preprocessing
from datamining.modeling.utils.training import splitTrainTest, fitModel, dumpModel

from datamining.modeling.utils.plots import plotConfusionMatrix, plotImportances
from datamining.modeling.utils.roc_curve import rocOneVsRest, printScores

from config.datamining.digest import MERGE_FILES
from config.datamining.directories import MINING_DATA_PATH, MERGED_INFO_FOLDER

from config.datamining.modeling import RFC_TRADE_HPARAMS, RFC_TRAIL_HPARAMS

mergedDataPath = MINING_DATA_PATH + '/' + MERGED_INFO_FOLDER


def loadDataFrames(directory):
    """
    Load features and trails datasets for further processing

    Parameters
    ----------
        directory (str): Directory were datasets are stored

    Returns
    ----------
        (pandas DataFrame, pandasDataFrame)
    """
    features = pd.read_csv(mergedDataPath + '/' + directory + '/' + MERGE_FILES['trade'])
    trails = pd.read_csv(mergedDataPath + '/' + directory + '/' + MERGE_FILES['trail'])

    return (features, trails)

def displayInformation(folder, dataset, df):
    """
    Display information about the dataset to be used.

    Parameters
    ----------
        folder (str): Folder name
        dataset (str): Name of the dataset to analyze
        df (pandas DataFrame): Dataset to analyze
    """
    print('Analyzing {} dataset in {}'.format(dataset, folder), '\n')

    print('SHAPE ', df.shape)
    print('-' * 20, '\n')
    print('COLUMNS \n')
    for col in df.columns.values:
        print(col)
    print('-' * 20, '\n')
    print('CLASSES \n')
    print(df.groupby('class').size())
    print('-' * 20, '\n')
    print('SUMMARY \n')
    print(df.head(), '\n')

def main(opts):
    """
    Read merged dataset and fit a model to classify a trade based on selected features

    Parameters
    ----------
        opts (dict): Script options
    """
    isTrade = opts['dataset'] == MERGE_FILES['trade']

    directory = getDirectory(opts['dir'])
    features, trails = loadDataFrames(directory)

    df = preprocessing(opts['dataset'], features, trails)

    displayInformation(directory, opts['dataset'], df)

    userInput = input('Continue? yes/no \n')
    if userInput != 'yes':
        sys.exit('Aborted by user')

    X_train, X_validation, y_train, y_validation, X_array, y_array = splitTrainTest(df)

    userInput = input('Fit model with train and validation subsets? yes/no \n')
    if userInput == 'yes':
        print('Fitting model with train and validation subsets...', '\n')
        rfc = fitModel(X_train, y_train, RFC_TRADE_HPARAMS) if isTrade else fitModel(X_train, y_train, RFC_TRAIL_HPARAMS)

        predictions = rfc.predict(X_validation)
        probabilities = rfc.predict_proba(X_validation)

        print('Accuracy: ', rfc.score(X_validation, y_validation), '\n')

        print('Classification Report', '\n')
        print(classification_report(y_validation, predictions), '\n')

        userInput = input('Display Confussion Matrix? yes/no \n')
        if userInput == 'yes':
            plotConfusionMatrix(y_validation, predictions, rfc)

        userInput = input('Display Importances? yes/no \n')
        if userInput == 'yes':
            plotImportances(df, rfc)

        userInput = input('ROC Curves One vs Rest? yes/no \n')
        if userInput == 'yes':
            rows = math.ceil(rfc.classes_.size/3)
            scores = rocOneVsRest(rfc, X_validation, y_validation, probabilities, height=rows*4, rows=rows)
            printScores(rfc, scores)

    userInput = input('Finalize model and dump pickle files? yes/no \n')
    if userInput == 'yes':
        print('Fitting model with complete data array...', '\n')

        rfc = fitModel(X_array, y_array, RFC_TRADE_HPARAMS) if isTrade else fitModel(X_array, y_array, RFC_TRAIL_HPARAMS)
        dumpModel(directory, rfc, opts['basename'])

if __name__ == "__main__":
    opts = parseOptions(sys.argv[1:], basename(__file__))

    main(opts)
