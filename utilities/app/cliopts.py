import sys, getopt

from utilities.app.clihelp import usage


def parseOptions(argv, file):
    """
    Parse app's options

    Args:
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns:
        dict
    """
    options = {'mock':False}

    try:
        opts, _ = getopt.getopt(argv, 'hm', ['help','mock'])

    except getopt.GetoptError as err:
        print(err)
        usage(file)
        sys.exit(2)

    for o, _ in opts:
        if o in ('-h', '--help'):
            usage(file)
            sys.exit(2)

        elif o in ('-m', '--mock'):
            options['mock'] = True

    return options
