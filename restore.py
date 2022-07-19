from common.formatting import Text
from filesystem.interface import listDir, removeFolderRecursively

from config.cft.directories import TEMP_SNIFF_DATA_PATH


class CleanUp(object):

  def TempSniffData():

    folders = listDir(TEMP_SNIFF_DATA_PATH)

    if folders:

      print(Text.PURPLE + 'Removing temporary data...' + Text.END)

      for f in folders:

        removeFolderRecursively(f, TEMP_SNIFF_DATA_PATH)

    else:

      print(Text.PURPLE + 'No temporary data found' + Text.END)
