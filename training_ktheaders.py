## __TRADE POINTS__

tradePointsHeaders = ('Purchase Point', 'Purchase Price', 'Sell Point','Sell Price', 'Trail StopMargin Idx', 'Trigger', 'Percent')


## __TRAINING__

trainingDataHeaders = (
                        'lPrice', 'lTradeSentiment', 'lTradeLevel', 'lRSIValue', 'lRSIFlagLevel', 'lMACDCicle', 'lMACDCrossLevel', 'lMACDFlagLevel',
                        'mPrice', 'mTradeSentiment', 'mTradeLevel', 'mRSIValue', 'mRSIFlagLevel', 'mMACDCicle', 'mMACDCrossLevel', 'mMACDFlagLevel',
                        'hPrice', 'hTradeSentiment', 'hTradeLevel', 'hRSIValue', 'hRSIFlagLevel', 'hMACDCicle', 'hMACDCrossLevel', 'hMACDFlagLevel',
                        'bPrice', 'bTradeSentiment', 'bTradeLevel', 'bRSIValue', 'bRSIFlagLevel', 'bMACDCicle', 'bMACDCrossLevel', 'bMACDFlagLevel',
                        'mkt%∆', 'category'
                      )

reducedTrainingDataHeaders = (
                              'lPrice', 'lTradeSentiment', 'lTradeLevel', 'lRSIValue', 'lRSIFlagLevel', 'lMACDCicle', 'lMACDCrossLevel', 'lMACDFlagLevel',
                              'hPrice', 'hTradeSentiment', 'hTradeLevel', 'hRSIValue', 'hRSIFlagLevel', 'hMACDCicle', 'hMACDCrossLevel', 'hMACDFlagLevel',
                              'category' 
                              )

## __BACKTEST__

predictionHeaders = (
                      'lPrice', 'lTradeSentiment', 'lTradeLevel', 'lRSIValue', 'lRSIFlagLevel', 'lMACDCicle', 'lMACDCrossLevel', 'lMACDFlagLevel',
                      'hPrice', 'hTradeSentiment', 'hTradeLevel', 'hRSIValue', 'hRSIFlagLevel', 'hMACDCicle', 'hMACDCrossLevel', 'hMACDFlagLevel',
                      'bPrice', 'bTradeSentiment', 'bTradeLevel', 'bRSIValue', 'bRSIFlagLevel', 'bMACDCicle', 'bMACDCrossLevel', 'bMACDFlagLevel',
                      'mkt%∆', 'testPoint'
                    )

