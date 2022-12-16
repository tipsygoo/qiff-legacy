import sys, getopt

from datamining.digest.utils.clihelp import tradepointsUsage, featuresUsage 
from datamining.digest.utils.clihelp import cleanupUsage, mergeUsage, backtestUsage

from config.datamining.backtest import BUY_MARGIN_RANGE, BUY_STOP_RANGE, BUY_WAIT_RANGE
from config.datamining.backtest import SELL_MARGIN_RANGE, SELL_STOP_RANGE, SELL_WAIT_RANGE

from config.datamining.directories import TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER

targetFolders = (TRADEPOINTS_DATA_FOLDER, TRADEPOINTS_FEATURES_FOLDER)


def parseTradepoints(argv, file):
    """
    Parse tradepoints script options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns
    ----------
        dict
    """
    options = {'all':False, 'lvgt':False, 'mkts':-1}

    try:
        opts, _ = getopt.getopt(argv, 'halm:', ['help', 'all', 'laveragetoken', 'markets='])

    except getopt.GetoptError as err:
        print(err)
        tradepointsUsage(file)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            tradepointsUsage(file)
            sys.exit(2)

        elif o in ('-a', '--all'):
            options['all'] = True

        elif o in ('-l', '--laveragetoken'):
            options['lvgt'] = True

        elif o in ('-m', '--markets'):
            try:
                options['mkts'] = int(a)

            except:
                print('Markets has to be a positive integer')
                sys.exit(2)

    return options

def parseFeatures(argv, file):
    """
    Parse features script options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns
    ----------
        dict
    """
    options = {'mkts':-1}

    try:
        opts, _ = getopt.getopt(argv, 'hm:', ['help', 'markets='])

    except getopt.GetoptError as err:
        print(err)
        featuresUsage(file)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            featuresUsage(file)
            sys.exit(2)

        elif o in ('-m', '--markets'):
            try:
                options['mkts'] = int(a)

            except:
                print('Markets has to be a positive integer')
                sys.exit(2)

    return options

def parseCleanup(argv, file):
    """
    Parse cleanup script options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns
    ----------
        dict
    """
    options = {'all' : False, 'complete' : False, 'lvgt' : False, 'folder' : None}

    try:
        opts, _ = getopt.getopt(argv, 'haclf:', ['help', 'all', 'complete', 'laveragetoken', 'folder='])

    except getopt.GetoptError as err:
        print(err)
        cleanupUsage(file)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            cleanupUsage(file)
            sys.exit(2)

        elif o in ('-a', '--all'):
            options['all'] = True

        elif o in ('-c', '--complete'):
            options['complete'] = True

        elif o in ('-l', '--laveragetoken'):
            options['lvgt'] = True

        elif o in ('-f', '--folder'):
            if a in targetFolders:
                options['folder'] = a
            else:
                print('Folder is not valid, use -h for help')
                sys.exit(2)

    if not options['folder'] and not options['all']:
        print('Either a folder or -a option needs to be specified')
        sys.exit(2)

    return options

def parseMerge(argv, file):
    """
    Parse merge script options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file
    
    Returns
    ----------
        dict
    """
    options = {}

    try:
        opts, _ = getopt.getopt(argv, 'h', ['help'])

    except getopt.GetoptError as err:
        print(err)
        mergeUsage(file)
        sys.exit(2)

    for o, _ in opts:
        if o in ('-h', '--help'):
            mergeUsage(file)
            sys.exit(2)

    return options

def parseBacktest(argv, file):
    """
    Parse backtest script options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns
    ----------
        dict
    """
    options = {
        'expire' : False, 'buy-trail' : False, 'progressive-trail' : False,
        'buymargin' : None, 'buystop' : None, 'buywait' : None,
        'sellmargin' : None, 'sellstop' : None, 'sellwait' : None
        }

    try:
        opts, _ = getopt.getopt(argv, 'hetp', ['help', 'expire', 'trail', 'progressivetrail','buymargin=', 'buystop=', 'buywait=', 'sellmargin=', 'sellstop=', 'sellwait='])

    except getopt.GetoptError as err:
        print(err)
        backtestUsage(file)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            backtestUsage(file)
            sys.exit(2)

        elif o in ('-e', '--expire'):
            options['expire'] = True

        elif o in ('-t', '--trail'):
            options['buy-trail'] = True

        elif o in ('-p', '--progressivetrail'):
            options['progressive-trail'] = True

        elif o in ('--buymargin'):
            try:
                if BUY_MARGIN_RANGE[0] >= float(a) <= BUY_MARGIN_RANGE[0]:
                    options['buymargin'] = float(a)
                else:
                    sys.exit('buymargin has to be a float between {} and {}'.format(BUY_MARGIN_RANGE[0], BUY_MARGIN_RANGE[1]))    
            except:
                sys.exit('buymargin has to be a float between {} and {}'.format(BUY_MARGIN_RANGE[0], BUY_MARGIN_RANGE[1]))

        elif o in ('--buystop'):
            try:
                if BUY_STOP_RANGE[0] >= float(a) >= BUY_STOP_RANGE[1]:
                    options['buystop'] = float(a)
                else:
                    sys.exit('buystop has to be a float between {} and {}'.format(BUY_STOP_RANGE[0], BUY_STOP_RANGE[1]))
            except:
                sys.exit('buystop has to be a float between {} and {}'.format(BUY_STOP_RANGE[0], BUY_STOP_RANGE[1]))

        elif o in ('--buywait'):
            try:
                if BUY_WAIT_RANGE[0] <= int(a) <= BUY_WAIT_RANGE[1]:
                    options['buywait'] = int(a)
                else:
                    sys.exit('buywait has to be an integer between {} and {}'.format(BUY_WAIT_RANGE[0], BUY_WAIT_RANGE[1]))
            except:
                sys.exit('buywait has to be an integer between {} and {}'.format(BUY_WAIT_RANGE[0], BUY_WAIT_RANGE[1]))

        elif o in ('--sellmargin'):
            try:
                if SELL_MARGIN_RANGE[0] >= float(a) >= SELL_MARGIN_RANGE[1]:
                    options['sellmargin'] = float(a)
                else:
                    sys.exit('sellmargin has to be a float between {} and {}'.format(SELL_MARGIN_RANGE[0], SELL_MARGIN_RANGE[1]))
            except:
                sys.exit('sellmargin has to be a float between {} and {}'.format(SELL_MARGIN_RANGE[0], SELL_MARGIN_RANGE[1]))

        elif o in ('--sellstop'):
            try:
                if SELL_STOP_RANGE[0] <= float(a) <= SELL_STOP_RANGE[1]:
                    options['sellstop'] = float(a)
                else:
                    sys.exit('sellstop has to be a float between {} and {}'.format(SELL_STOP_RANGE[0], SELL_STOP_RANGE[1]))
            except:
                sys.exit('sellstop has to be a float between {} and {}'.format(SELL_STOP_RANGE[0], SELL_STOP_RANGE[1]))

        elif o in ('--sellwait'):
            try:
                if SELL_WAIT_RANGE[0] <= int(a) <= SELL_WAIT_RANGE[1]:
                    options['sellwait'] = int(a)
                else:
                    sys.exit('sellwait has to be an integer between {} and {}'.format(SELL_WAIT_RANGE[0], SELL_WAIT_RANGE[1]))
            except:
                sys.exit('sellwait has to be an integer between {} and {}'.format(SELL_WAIT_RANGE[0], SELL_WAIT_RANGE[1]))

    return options
