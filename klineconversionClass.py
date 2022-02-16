import pandas as pd

from utilities.helpers import Stamp

from config.indicators.cft import RESAMPLE_TIME


def setTimeIndex(tradeDf):

  datetimeIndex = pd.DatetimeIndex(tradeDf['Open Time'].apply(lambda x: Stamp.ToDateTimeIndex(x)))
  
  timeIndexedKlines = tradeDf.set_index(datetimeIndex)

  return timeIndexedKlines


class KlineConvertion(object):
    
  def __init__(self, tradeDf, sampleTime):
    
    self.tradeDf = tradeDf
    self.sampleTime = sampleTime

  def Convert(self):

    self.tradeDf = setTimeIndex(self.tradeDf)

    convertedKlines = self.tradeDf.resample(self.sampleTime).agg({
                                                                  'Open Time':'first',
                                                                  'Open Price':'first',
                                                                  'High Price':'max',
                                                                  'Low Price':'min',
                                                                  'Close Price': 'last',
                                                                  'Base Asset Volume':'sum',
                                                                  'Close Time':'last',
                                                                  'Quote Asset Volume':'sum',
                                                                  'Number Of Trades':'sum',
                                                                  'Taker Buy Base Asset Volume':'sum',
                                                                  'Taker Buy Quote Asset Volume':'sum'
                                                                })

    return convertedKlines.reset_index(drop = True)

  def ConvertTo15M(tradeDf):

    tradeDf = setTimeIndex(tradeDf)

    convertedKlines = tradeDf.resample(RESAMPLE_TIME).agg({
                                                          'Open Time':'first',
                                                          'Open Price':'first',
                                                          'High Price':'max',
                                                          'Low Price':'min',
                                                          'Close Price': 'last',
                                                          'Base Asset Volume':'sum',
                                                          'Close Time':'last',
                                                          'Quote Asset Volume':'sum',
                                                          'Number Of Trades':'sum',
                                                          'Taker Buy Base Asset Volume':'sum',
                                                          'Taker Buy Quote Asset Volume':'sum'
                                                        })

    return convertedKlines.reset_index(drop = True)

