from datetime import datetime as dt

from config.system.datetime import FILE_STRING

from filesystem.interface import moveFile, makeDirectory


def relocateFile(basename, filename, source, destPath):
    """
    Prepend current date to destination folder and move file there.

    Parameters
    ----------
        basename (str): basename of the file or folder to create relocation folder name
        filename (str): complete name of the file (with extension) or folder to be relocated
        source (str): source path where the file is stored
        destPath (str): destination path

    Returns
    ----------
        bool
    """
    folder = str(dt.now().strftime(FILE_STRING)) + ' ' + basename
    category = destPath.split('/')[-1]

    if makeDirectory(folder, destPath):
        return moveFile(filename, f'../{category}/{folder}', source)

    return False
