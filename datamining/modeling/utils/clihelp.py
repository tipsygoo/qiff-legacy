def usage(file, mergeFiles):
    """
    Print script's help.

    Parameters
    ----------
        file (str): name of the file
        mergeFiles (dict): file names for each type of merged data
    """
    print(file)
    print('[-h | --help] prints this help')
    print('[-d <merged data dirname> | --dir=<merged data dirname>]')
    print('[-D <{0} or {1}> | --dataset=<{0} or {1}>]'.format(mergeFiles['trade'], mergeFiles['trail']))
    print('[-b <model basename> | --basename=<model basename>]')
