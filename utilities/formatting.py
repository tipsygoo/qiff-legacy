class Text(object):

  PURPLE = '\033[95m'
  CYAN = '\033[96m'
  DARKCYAN = '\033[36m'
  BLUE = '\033[94m'
  GREEN = '\033[92m'
  YELLOW = '\033[93m'
  RED = '\033[91m'
  GRAY = '\033[90m'
  BOLD = '\033[1m'
  UNDERLINE = '\033[4m'
  END = '\033[0m'
  NEWLINE = '&#10;'


class FormatString():

  def DeltaPercent(deltaPercent):

    color = Text.GREEN if deltaPercent > 0 else Text.RED

    formatedString = color + '{:.2f}%'.format(deltaPercent) + Text.END

    return formatedString

