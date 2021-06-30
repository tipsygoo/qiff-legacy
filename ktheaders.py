from labels import LBL

## __KLINES__
klinesOriginalHeaders = (
                         LBL.Otime, LBL.opP, LBL.hgP,
                         LBL.lwP, LBL.clP, LBL.baV,
                         LBL.Ctime, LBL.qaV, LBL.NoT,
                         LBL.tbV, LBL.tqV, 'NaN'
                        )

klinesRtDFHeaders = (
                      LBL.symbol, LBL.etime, LBL.kOtime,
                      LBL.opP, LBL.hgP, LBL.lwP, LBL.clP,
                      LBL.baV, LBL.kCtime, LBL.qaV,
                      LBL.NoT, LBL.tbV, LBL.tqV, LBL.kclose
                    )

klinesWSCustomHeaders = (
                         LBL.symbol, LBL.etime, LBL.kOtime,
                         LBL.opP, LBL.hgP, LBL.lwP, LBL.clP,
                         LBL.baV, LBL.kCtime, LBL.qaV,
                         LBL.NoT, LBL.tbV, LBL.tqV,
                         LBL.rsi, LBL.emaA, LBL.emaB,
                         LBL.emaC, LBL.emaD, LBL.emaE,
                         LBL.macd, LBL.emaMACD, LBL.hist,
                         LBL.kclose
                        )

## Only for training and baseindicator, not used for realtime calculations during trading
klinesCustomHeaders = (
                       LBL.symbol, LBL.interval, LBL.Otime,
                       LBL.opP, LBL.hgP, LBL.lwP, LBL.clP,
                       LBL.baV, LBL.Ctime, LBL.qaV,
                       LBL.NoT, LBL.tbV, LBL.tqV,
                       LBL.rsi, LBL.emaA, LBL.emaB,
                       LBL.emaC, LBL.emaD, LBL.emaE,
                       LBL.macd, LBL.emaMACD, LBL.hist
                      )

## __INDICATORS__

indicatorsHeaders = (
                      LBL.rsi, LBL.emaA, LBL.emaB,
                      LBL.emaC, LBL.emaD, LBL.emaE,
                      LBL.macd, LBL.emaMACD, LBL.hist,
                    ) 

## __TICKERS__

tickersOriginalHeaders = [
                          'symbol', 'priceChange', 'priceChangePercent',
                          'weightedAvgPrice', 'prevClosePrice', 'lastPrice',
                          'lastQty', 'bidPrice', 'askPrice',
                          'openPrice', 'highPrice', 'lowPrice',
                          'volume', 'quoteVolume', 'openTime',
                          'closeTime', 'firstId', 'lastId',
                          'count'
                         ]

tickersCustomHeaders = [
                        LBL.symbol, LBL.pCh, LBL.pChP,
                        LBL.wAvgP, LBL.pClosedP, LBL.lastP,
                        LBL.lastQty, LBL.bidP, LBL.askP,
                        LBL.opP, LBL.hgP, LBL.lwP,
                        LBL.baV, LBL.qaV, LBL.Otime,
                        LBL.Ctime, LBL.fID, LBL.lID,
                        LBL.cnt
                       ]

tickerNumericHeaders = [
                        LBL.pCh, LBL.pChP, LBL.wAvgP,
                        LBL.pClosedP, LBL.lastP, LBL.lastQty,
                        LBL.bidP, LBL.askP, LBL.opP,
                        LBL.hgP, LBL.lwP, LBL.baV,
                        LBL.qaV
                       ]

## __PREDICTION__
predictionHeaders = (
                      'lPrice', 'lTradeSentiment', 'lTradeLevel', 'lRSIValue', 'lRSIFlagLevel', 'lMACDCicle', 'lMACDCrossLevel', 'lMACDFlagLevel',
                      'hPrice', 'hTradeSentiment', 'hTradeLevel', 'hRSIValue', 'hRSIFlagLevel', 'hMACDCicle', 'hMACDCrossLevel', 'hMACDFlagLevel',
                      'bPrice', 'bTradeSentiment', 'bTradeLevel', 'bRSIValue', 'bRSIFlagLevel', 'bMACDCicle', 'bMACDCrossLevel', 'bMACDFlagLevel',
                      'mkt%∆', 'testPoint'
                    )

## __TRAINING__

tradePointsHeaders = ('Purchase Point', 'Purchase Price', 'Sell Point','Sell Price', 'Trailing', 'Type', 'Percent')

trainingDataHeaders = (
                        'lPrice', 'lTradeSentiment', 'lTradeLevel', 'lRSIValue', 'lRSIFlagLevel', 'lMACDCicle', 'lMACDCrossLevel', 'lMACDFlagLevel',
                        'mPrice', 'mTradeSentiment', 'mTradeLevel', 'mRSIValue', 'mRSIFlagLevel', 'mMACDCicle', 'mMACDCrossLevel', 'mMACDFlagLevel',
                        'hPrice', 'hTradeSentiment', 'hTradeLevel', 'hRSIValue', 'hRSIFlagLevel', 'hMACDCicle', 'hMACDCrossLevel', 'hMACDFlagLevel',
                        'bPrice', 'bTradeSentiment', 'bTradeLevel', 'bRSIValue', 'bRSIFlagLevel', 'bMACDCicle', 'bMACDCrossLevel', 'bMACDFlagLevel',
                        'mkt%∆', 'category'
                      )

