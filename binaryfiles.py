import pickle


def saveBinary(data, path, fileName):

  completePath = path + '/' + fileName
  
  try:

    with open(completePath, 'wb') as f:

      pickle.dump(data, f)

  except Exception as e:

    print(e)

def readBinary(path, fileName):

  completePath = path + '/' + fileName

  try:

    with open(completePath, 'rb') as f:

      data = pickle.load(f)

      return data

  except Exception as e:

    print(e)
