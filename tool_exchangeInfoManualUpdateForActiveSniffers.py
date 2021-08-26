from exchangeinfo import Exchange

from sniffFunctions import Sniff
from sniffexchangeFunctions import SniffExchangeUpdate


def main():

  exInfo = Exchange.ReadInfo()

  markets = Sniff.GetList()

  for market in markets:

    filters = Exchange.ParseFilters(market, exInfo)

    precisions = Exchange.ParsePrecisions(market, exInfo)

    sniffData = Sniff.Load(market)

    sniffData = SniffExchangeUpdate.Filters(sniffData, filters)

    sniffData = SniffExchangeUpdate.Precisions(sniffData, precisions)

    Sniff.SaveData(sniffData, market)

  print('Exchange information manually updated for active sniffers')

if __name__ == "__main__":

  main()
