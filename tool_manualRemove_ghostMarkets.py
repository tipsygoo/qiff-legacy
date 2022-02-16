from utilities.formatting import Text

from filemanager import FileHandling

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead


def main():

  markets = Sniff.GetList()

  for market in markets:

    sniffData = Sniff.Load(market)

    if SniffTradeRead.Status(sniffData) == 0:

      FileHandling.RemoveActiveSniff(market) and print(Text.CYAN + 'Ghost market eliminated ' + market + Text.END)

if __name__ == "__main__":

  main()
