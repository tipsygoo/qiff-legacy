import sys, getopt


def usage():
  print('backtesting.py [-h | --help][-t | --trail][-e | --expire]')
  print('-h Print this help')
  print('-t Test with trail prediction')
  print('-e Do not close trade when reaching stop loss, let it expire')

def parseOptions(argv):
  options = {'trailing':False, 'expire':False}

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

    elif o in ('-e', '--expire'):
      options['expire'] = True

    elif o in ('-t', '--trail'):
      options['trailing'] = True

  return options
