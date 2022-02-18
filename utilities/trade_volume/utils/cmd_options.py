import sys
from getopt import getopt


class Report():

  def parseOptions(argv):

    try:

      opts, _ = getopt(argv, 'hd:v', ['help','days='])

    except Exception as e:

      sys.exit('[-h | --help][-d <days to process> | --days=<days to process>]')

    return opts

  def evaluateOptions(opts):

    if not opts:

      sys.exit('Amount of days to process is missing [-d <days to process> | --days=<days to process>]')

    elif opts[0][0] == '-h' or opts[0][0] == '--help':

      sys.exit('[-h | --help][-d <days to process> | --days=<days to process>]')

    elif opts[0][0] == '-d' or opts[0][0] == '--days':

      try:

        days = int(opts[0][1])

        return days

      except:

        sys.exit('Amount of days to process has to be an integer')
