from config.datamining.backtest import BUY_MARGIN_RANGE, BUY_STOP_RANGE, BUY_WAIT_RANGE
from config.datamining.backtest import SELL_MARGIN_RANGE, SELL_STOP_RANGE, SELL_WAIT_RANGE

from config.datamining.directories import TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER


def tradepointsUsage(file):
    """
    Print the correspoing script's help

    Parameters
    ----------
        file (str): name of the file
    """
    print(file)
    print('[-h | --help] prints this help')
    print('[-a | --all] process all markets, when not indicated laverage tokens are not processed')
    print('[-l | --laveragetoken] process only laverage tokens')
    print('[-m <number of markets to process> | --markets=<number of markets to process>]')

def featuresUsage(file):
    """
    Print the correspoing script's help

    Parameters
    ----------
        file (str): name of the file
    """
    print(file)
    print('[-h | --help] prints this help')
    print('[-m <number of markets to process> | --markets=<number of markets to process>]')

def cleanupUsage(file):
    """
    Print the correspoing script's help

    Parameters
    ----------
        file (str): name of the file
    """
    print(file)
    print(f'{file} -f <folder> [-a, -c]')
    print('[-h | --help] prints this help')
    print('[-a | --all] cleanup all folders, this options overrides -f option')
    print('[-c | --complete] delete directories and the content even if all features exist')
    print('[-f <{0} or {1}> | --folder=<{0} or {1}>]'.format(TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER))
    print('[-l | --laveragetoken] process only laverage tokens')

def mergeUsage(file):
    """
    Print the correspoing script's help

    Parameters
    ----------
        file (str): name of the file
    """
    print(file)
    print('[-h | --help] prints this help')

def backtestUsage(file):
    """
    Print the correspoing script's help

    Parameters
    ----------
        file (str): name of the file
    """
    print(file)
    print('[-h | --help] prints this help')
    print('[-e | --expire] trade until expire, if not specified trade will end at stoploss')
    print('[-t | --trail] test with trail predictions for buy category')
    print('[-p | --progessivetrail] trail simulates oco orders stoplosses')
    print('[--buymargin=<float between {}>]'.format(BUY_MARGIN_RANGE))
    print('[--buystop=<float between {}>]'.format(BUY_STOP_RANGE))
    print('[--buywait=<int between {}>]'.format(BUY_WAIT_RANGE))
    print('[--sellmargin=<float between {}>]'.format(SELL_MARGIN_RANGE))
    print('[--sellstop=<float between {}>]'.format(SELL_STOP_RANGE))
    print('[--sellwait=<int between {}>]'.format(SELL_WAIT_RANGE))
