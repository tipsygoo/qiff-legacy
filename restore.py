import os

from text import Text
from filemanagement import FolderHandling
#from filemanagement import getListOfFilesInDirectory, FolderHandling

from config import tempBinSniffDataFolder


class CleanUp(object):

  def TempSniffData():

    folderList = os.listdir(tempBinSniffDataFolder)
    # folderList = getListOfFilesInDirectory(tempBinSniffDataFolder)

    # while '' in folderList:

    #   folderList.remove('')

    if folderList:

      print(Text.PURPLE + 'Removing temporary data...' + Text.END)

      for f in folderList:

        FolderHandling.RemoveFolderRecursively(f, tempBinSniffDataFolder)

    else:

      print(Text.PURPLE + 'No temporary data found' + Text.END)

