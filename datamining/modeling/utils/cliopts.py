import sys, getopt

from datamining.modeling.utils.clihelp import usage
from config.datamining.digest import MERGE_FILES

datasets = (MERGE_FILES['trade'], MERGE_FILES['trail'])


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
    options = {'dir' : None, 'basename' : None, 'dataset' : None}

    try:
        opts, _ = getopt.getopt(argv, 'hd:b:D:', ['help', 'dir=', 'basename=', 'dataset='])

    except getopt.GetoptError as err:
        print(err)
        usage(file, MERGE_FILES)
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            usage(file, MERGE_FILES)
            sys.exit(2)

        elif o in ('-d', '--dir'):
            options['dir'] = str(a)

        elif o in ('-b', '--basename'):
            options['basename'] = str(a)

        elif o in ('-D', '--dataset'):
            options['dataset'] = str(a)

    if not options['basename']:
        sys.exit('Basename for binary dump is required')

    if options['dataset'] not in datasets:
        sys.exit('A data set must be specified, -h for help')

    return options
