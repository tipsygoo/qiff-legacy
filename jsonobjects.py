import os
import json

from config.cft.directories import JSON_OBJECTS_FOLDER

objectsList = ['top', 'blk', 'wht', 'strategy', 'exInfo']


class JsonObjects(object):

  def Load(objectName):

    if objectName in objectsList:  

      fileName = objectName + '.json'

      path = os.getcwd() + '/' + JSON_OBJECTS_FOLDER + '/' + fileName

      try: 

        with open(path) as f: 

          data = json.load(f)

          return data

      except Exception as e: 

        return JsonObjects.SaveTemplate(objectName)

    else:   

      print('error: ' + objectName + ' is not a valid file name')

      return False

  def Save(objectData, objectName):        

    if objectName in objectsList:

      filename = objectName + '.json'    

      path = os.getcwd() + '/' + JSON_OBJECTS_FOLDER +'/'

      dump = json.dumps(objectData)

      try:
  
        with open(path + filename, "w") as f:

          f.write(dump)  

          return True

      except Exception as e:
    
        print('error: Could not save file, ' + filename + ', please check')
        print('error: ' + str(e))
  
        return False
  
    else: 
    
      print('error: File type is not correct, please check')
  
      return False

  def SaveTemplate(objectName):  

    if objectName in objectsList:
      
      templates = {
                   'top' : {'top_assets' : []},
                   'blk' : {'blk' : {'revised_at' : 'NaN', 'assets' : []}},
                   'wht' : {'wht' : []},
                   'strategy' : {
                                  'last_tops': {'time_stamp' : 'NaN'},
                                  'market_indi_in_progress' : False},
                   'exInfo' : {}
                  }
  
      path = os.getcwd() + '/' + JSON_OBJECTS_FOLDER + '/'

      filename = objectName + '.json'

      jsonObject = templates[objectName]

      dump = json.dumps(jsonObject)

      try:

        with open(path + filename, "w") as f:

          f.write(dump)

          print('log: template file created for: ' + objectName + '.json')

          return jsonObject

      except Exception as e:

        print("error: Couldn't create template file, " + objectName + ".json, please check" )
        print('error: ' + str(e))

        return False

    else: 

      print('error: ' + objectName + ' is not a valid file name')

      return False

