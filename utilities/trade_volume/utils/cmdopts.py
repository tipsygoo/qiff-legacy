import sys, getopt


def usage():
  print('[-h | --help][-d <days to process> | --days=<days to process>]')

def parseOptions(argv):
  options = {'days': 30}

  try:
    opts, _ = getopt.getopt(argv, 'hd:', ['help','days='])

  except getopt.GetoptError as err:
    print(err)
    usage()
    sys.exit(2)

  for o, a in opts:
    if o in ('-h', '--help'):
      usage()
      sys.exit(2)

    elif o in ('-d', '--days'):
      try:
        days = int(a)
        options['days'] = days

      except:
        print('Days has to be an integer')
        sys.exit(2)

  return options
