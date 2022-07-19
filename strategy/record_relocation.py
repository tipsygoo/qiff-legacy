from common.helpers import Stamp

from filesystem.interface import moveFile, makeDirectory


def relocateFile(basename, filename, source, destPath):
    """
    Prepend current date to destination folder and move file there.

    Args:
        basename (str): basename of the file or folder to create relocation folder name
        filename (str): complete name of the file (with extension) or folder to be relocated
        source (str): source path where the file is stored
        destPath (str): destination path

    Returns:
        bool
    """
    folder = str(Stamp.CurrentISO()) + ' ' + basename

    if makeDirectory(folder, destPath):
        return moveFile(filename, destPath + '/' + folder, source)

    return False
