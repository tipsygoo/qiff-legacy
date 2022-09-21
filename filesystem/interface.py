import os
import subprocess

from common.logging import LogAgent


def listDir(path):
    """
    List files in directory

    Args:
        path (str): complete directory path

    Returns:
        list
    """
    try:
        files = os.listdir(path)
        #Remove OSX hidden file
        '.DS_Store' in files and files.remove('.DS_Store')

        return files

    except Exception as e:
        LogAgent.append('FS', __file__, 'listDir', e)

        return []

def removeFile(filename, cwd = None):
    """
    Remove file from directory

    Args:
        filename (str): file to be removed
        cwd (str): current working directory

    Returns:
        bool
    """
    cmd = ['rm', filename]
    response = subprocess.run(cmd, cwd=cwd, capture_output = True, text = True)

    if response.returncode != 0:
        LogAgent.append('FS', __file__, 'removeFile', response.stderr)

        return False

    return True

def removeFolderRecursively(folder, cwd = None):
    """
    Remove folder with all the content

    Args:
        folder (str): folder to be removed
        cwd (str): current working directory

    Returns:
        bool
    """
    cmd = ['rm', '-r', folder]
    response = subprocess.run(cmd, cwd=cwd, capture_output = True, text = True)

    if response.returncode != 0:
        LogAgent.append('FS', __file__, 'removeFolderRecursively', response.stderr)

        return False

    return True

def moveFile(filename, dest, cwd = None):
    """
    Move file to new destination

    Args:
        filename (str): file to be moved
        dest (str): destination path for the file
        cwd (str): current working directory

    Returns:
        bool
    """
    cmd = ['mv', '-f', filename, dest]
    response = subprocess.run(cmd, cwd=cwd, capture_output = True, text = True)

    if response.returncode != 0:
        LogAgent.append('FS', __file__, 'moveFile', response.stderr)

        return False

    return True

def makeDirectory(directory, cwd = None):
    """
    Create a new directory

    Args:
        directory (str): directory name
        cwd (str): current working directory

    Returns:
        bool
    """
    cmd = ['mkdir', directory]
    response = subprocess.run(cmd, cwd=cwd, capture_output = True, text = True)

    if response.returncode != 0:
        LogAgent.append('FS', __file__, 'makeDirectory', response.stderr)

        return False

    return True
