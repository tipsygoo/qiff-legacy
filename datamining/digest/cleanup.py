#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from common.helper import lvgt

from datamining.digest.utils.cliopts import parseCleanup
from datamining.digest.utils import window

from datamining.digest.utils.fs import dataFolderVerification, featuresFolderVerification
from datamining.digest.utils.fs import tradepointsExist, featuresExist
from datamining.digest.utils.fs import deleteFolder

from config.datamining.directories import TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER


def settingsConfirmation(opts):
    """
    Ask user to confirm execution of the script

    Parameters
    ----------
        opts (dict): Script's options
    """
    folder = 'all' if opts['all'] else opts['folder']

    if not opts['complete']:
        opts['lvgt'] and print('Processing only laverage tokens...')
        userInput = input(f'{folder} folder(s) will be removed if information is incomplete. Continue? yes/no \n')
    else:
        opts['lvgt'] and print('Processing only laverage tokens...')
        userInput = input(f'All information from {folder} folder(s) will be deleted. Continue? yes/no \n')

    if userInput != 'yes':
        sys.exit(2)

def cleanDataFolders(win, mkt, complete=False):
    """
    Erase data folder in tradepoints either if folder is empty or not according to complete option

    Parameters
    ----------
        win (str): window name
        mkt (str): market name
        complete (bool): If True delete folder and all features (default=False)
    """
    if dataFolderVerification(win, mkt):
        if complete:
            if deleteFolder(win, mkt, TRADEPOINTS_DATA_FOLDER):
                print(f'{mkt} in {win}')
                print('...deleted')
        elif not tradepointsExist(win, mkt):
            if deleteFolder(win, mkt, TRADEPOINTS_DATA_FOLDER):
                print(f'{mkt} in {win}')
                print('...deleted')

def cleanFeaturesFolders(win, mkt, complete=False):
    """
    Erase features folder in tradepoints either if folder is empty or not according to complete option

    Parameters
    ----------
        win (str): window name
        mkt (str): market name
        complete (bool): If True delete folder and all features (default=False)
    """
    if featuresFolderVerification(win, mkt):
        if complete:
            if deleteFolder(win, mkt, TRADEPOINTS_FEATURES_FOLDER):
                print(f'{mkt} in {win}')
                print('...deleted')
        elif not featuresExist(win, mkt):
            if deleteFolder(win, mkt, TRADEPOINTS_FEATURES_FOLDER):
                print(f'{mkt} in {win}')
                print('...deleted')

def cleanAll(win, mkt, complete=False):
    """
    Calls both functions to erase both folders

    Parameters
    ----------
        win (str): window name
        mkt (str): market name
        complete (bool): If True delete folder and all features (default=False)
    """
    cleanDataFolders(win, mkt, complete)
    cleanFeaturesFolders(win, mkt, complete)

def main(opts):
    """
    Iterates over windows and markets and erase their tradepoints information according to script options

    Parameters
    ----------
        opts (dict): Contains the cmd options set by user to run the script
    """
    windows = window.listAll()

    for win in windows:
        markets = window.markets(win)

        for mkt in markets:
            if not opts['lvgt'] or (opts['lvgt'] and lvgt(mkt)):
                if opts['all']:
                    cleanAll(win, mkt, opts['complete'])
                elif opts['folder'] == TRADEPOINTS_DATA_FOLDER:
                    cleanDataFolders(win, mkt, opts['complete'])
                elif opts['folder'] == TRADEPOINTS_FEATURES_FOLDER:
                    cleanFeaturesFolders(win, mkt, opts['complete'])

if __name__ == "__main__":
    opts = parseCleanup(sys.argv[1:], basename(__file__))
    settingsConfirmation(opts)

    main(opts)
