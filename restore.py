from formatting import Text
from filemanagement import listDir, FolderHandling

from config import tempBinSniffDataFolder


class CleanUp(object):

  def TempSniffData():

    folderList = listDir(tempBinSniffDataFolder)

    if folderList:

      print(Text.PURPLE + 'Removing temporary data...' + Text.END)

      for f in folderList:

        FolderHandling.RemoveFolderRecursively(f, tempBinSniffDataFolder)

    else:

      print(Text.PURPLE + 'No temporary data found' + Text.END)

