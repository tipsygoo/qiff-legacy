class Indi(object):
  price = 'Close Price'
  matype = 'exponential'
  rsin = 14
  emaAn = 20
  emaBn = 50
  emaCn = 100
  emaDn = 200
  emaEn = 300
  emaMACDn = 9
  nslow = 26
  nfast = 12

class LBL(object):

  interval = 'Interval'

  ## __24hr Ticker__
  pCh = 'Price Change'
  pChP = 'Price Change Percent'
  wAvgP = 'Weighted Average Price'
  pClosedP = 'Previous Close Price'
  lastP = 'Last Price'
  lastQty = 'Last Quantity'
  bidP = 'Bid Price'
  askP = 'Ask Price'
  fID = 'First ID'
  lID = 'Last ID'
  cnt = 'Count'

  ## __Klines__
  Otime = 'Open Time'
  Ctime = 'Close Time'

  ## __WebSocket__
  etime = 'Event Time'
  symbol = 'Symbol'
  # kOtime = 'K Start Time'
  # kCtime = 'K Close Time'
  kOtime = Otime
  kCtime = Ctime
  kclose = 'K Close?'

  ## __Klines & WS__
  NoT = 'Number Of Trades'
  baV = 'Base Asset Volume'
  qaV = 'Quote Asset Volume'
  tbV = 'Taker Buy Base Asset Volume'
  tqV = 'Taker Buy Quote Asset Volume'
  opP = 'Open Price'
  clP = 'Close Price'
  hgP = 'High Price'
  lwP = 'Low Price'
  nmP = 'Normalized Price'

  ## __Indicators__
  rsi  = 'RSI(' + str(Indi.rsin) + ', ' + Indi.price + ')'
  emaA = 'EMA(' + str(Indi.emaAn)+ ', ' + Indi.price + ')'
  emaB = 'EMA(' + str(Indi.emaBn)+ ', ' + Indi.price + ')'
  emaC = 'EMA(' + str(Indi.emaCn)+ ', ' + Indi.price + ')'
  emaD = 'EMA(' + str(Indi.emaDn)+ ', ' + Indi.price + ')'
  emaE = 'EMA(' + str(Indi.emaEn)+ ', ' + Indi.price + ')'
  macd = 'MACD(' + Indi.price + ')'
  emaMACD = 'EMA(' + str(Indi.emaMACDn) + ', ' + Indi.price + ')'
  hist = 'Histogram(MACD-EMA' + str(Indi.emaMACDn) + ', ' + Indi.price + ')'


nToLabel = { 20 : LBL.emaA, 50 : LBL.emaB, 100 : LBL.emaC, 200 : LBL.emaD, 300 : LBL.emaE }
