import sys, getopt


def usage():
  print('merge_traindata.py [-h | --help][-s | --split]')
  print('-h Print this help')
  print('-s Split data in dataframes per quote asset. All data in one dataframe otherwise')

def parseOptions(argv):
  options = {'split':False}

  try:
    opts, _ = getopt.getopt(argv, 'hs', ['help','split'])

  except getopt.GetoptError as err:
    print(err)
    usage()
    sys.exit(2)

  for o, _ in opts:
    if o in ('-h', '--help'):
      usage()
      sys.exit(2)

    elif o in ('-s', '--split'):
      options['split'] = True

  return options
