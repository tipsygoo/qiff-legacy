import sys, getopt

from datamining.collect.utils.clihelp import usage


def parseOptions(argv, file):
    """
    Parse script's options

    Parameters
    ----------
        argv (list): contains script's arguments to parse
        file (str): name of the file

    Returns
    ----------
        dict
    """
    options = {'sec': 86400}

    try:
        opts, _ = getopt.getopt(argv, 'hd:', ['help','duration='])

    except getopt.GetoptError as err:
        print(err)
        usage(file)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            usage(file)
            sys.exit(2)

        elif o in ('-d', '--duration'):
            try:
                options['sec'] = int(a)

            except:
                sys.exit('Duration has to be an integer')

    return options
