from utilities.formatting import Text
from filemanager import listDir, FolderHandling

from config.directories.cft import TEMP_SNIFF_DATA_PATH


class CleanUp(object):

  def TempSniffData():

    folderList = listDir(TEMP_SNIFF_DATA_PATH)

    if folderList:

      print(Text.PURPLE + 'Removing temporary data...' + Text.END)

      for f in folderList:

        FolderHandling.RemoveFolderRecursively(f, TEMP_SNIFF_DATA_PATH)

    else:

      print(Text.PURPLE + 'No temporary data found' + Text.END)

