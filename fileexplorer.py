import os
import json

import pandas as pd

from formatting import Text

class ExploreDirectory(object):

  def __init__(self):
    pass

  def GetFiles(path):

    try:
    
      files = os.listdir(path)

      return files

    except Exception as e:

      print(Text.RED + str(e) + Text.END)

      return False

class Load(object):

  def __init__(self):
    pass

  def JsonFile(path, fileName):

    completePath = os.getcwd() + '/' + path + '/' + fileName

    try:

        with open(completePath) as f:

            jsonData = json.load(f)

        return jsonData

    except Exception as e:

        print(Text.RED + str(e) + Text.END)

        return False
