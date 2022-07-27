import json
import pickle

from common.logging import LogAgent


def readJson(path, filename):
    """
    Read json file from disk.

    Args:
        path (str): complete path to directory where file is stored
        filename (str): name of the file to read

    Returns:
        dict
    """
    try:
        with open(path + '/' + filename, 'r') as f:
            data = json.load(f)

        return data

    except Exception as e:
        LogAgent.append('FS', __file__, 'readJson', str(e))

def writeJson(path, filename, data):
    """
    Dump dict object as json file.

    Args:
        path (str): complete path to directory where file will be stored
        filename (str): name of the file to write
        data (dict): dict object to dump as json file
    """
    try:
        with open(path + '/' + filename, 'w') as f:
            f.write(json.dumps(data))

    except Exception as e:
        LogAgent.append('FS', __file__, 'writeJson', str(e))

def readPickle(path, filename):
    """
    Read binary pickle file from disk.

    Args:
        path (str): complete path to directory where file is stored
        filename (str): name of the file to read

    Returns:
        obj: object stored as binary pickle file  
    """
    try:
        with open(path + '/' + filename, 'rb') as f:
            data = pickle.load(f)

        return data

    except Exception as e:
        LogAgent.append('FS', __file__, 'readPickle', str(e))

def writePickle(path, filename, object):
    """
    Dump object as binary pickle file.

    Args:
        path (str): complete path to directory where file will be stored
        filename (str): name for the binary file
        object (obj): object to dump as binary pickle file
    """
    try:
        with open(path + '/' + filename, 'wb') as f:
            pickle.dump(object, f)

    except Exception as e:
        LogAgent.append('FS', __file__, 'writePickle', str(e))
