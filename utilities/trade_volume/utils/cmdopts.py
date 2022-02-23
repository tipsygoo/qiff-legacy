import sys, getopt


def usage():
  print('[-h | --help][-d <days to process> | --days=<days to process>]')


class ReportOpts():

  def parseOptions(argv):
    options = {}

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
          print('Amount of days has to be an integer')
          sys.exit(2)

    return options
