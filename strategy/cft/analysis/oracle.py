from filesystem.io import readPickle

from controllers.sniff_controllers.trade import sniffdata_trade_update
from controllers.sniff_controllers.order import sniffdata_base_order_update, sniffdata_settlement_order_update

from config.strategy.cft.scheme import TARGET_EXIT_MODE
from config.strategy.cft.models import MODELS_DIR, TRADE_MODEL, TRAIL_MODEL

tradeModel = readPickle(MODELS_DIR, TRADE_MODEL)
trailModel = readPickle(MODELS_DIR, TRAIL_MODEL)


def predictTrade(data):
    """
    Predicts if a market is good to trade bearish or bullish.

    Parameters
    ----------
        data (2d list): normalized feature values to predict trade.

    Returns
    ----------
        str
    """
    prediction = tradeModel.predict(data)[0]

    return prediction

def predictTrail(data):
    """
    Predicts the trail level of a bullish trade.

    Parameters
    ----------
        data (2d list): normalized feature values to predict trail.

    Returns
    ----------
        str
    """
    prediction = trailModel.predict(data)[0]

    return prediction

def prognosticator(sniff):
    """
    Predict trade type with sniff's forecast data.

    Update basic trade information and increment trade stage when a
    buy or sell is predicted.

    Parameters
    ----------
        sniff (dict): sniff information.
    """
    trade = predictTrade(sniff.forecastTrade)

    if trade == 'buy':
        exitMode = TARGET_EXIT_MODE
        if TARGET_EXIT_MODE == 'PREDICT_TRAIL':
            trade = predictTrail(sniff.forecastTrail)
            exitMode = 'TRAIL' if trade == 'trail' else 'IMMEDIATE'
        sniffdata_base_order_update.side(sniff.data, 'BUY')
        sniffdata_settlement_order_update.side(sniff.data, 'SELL')

        sniffdata_trade_update.tradeType(sniff.data, 'SP')
        sniffdata_trade_update.targetExitMode(sniff.data, exitMode)
        sniffdata_trade_update.stage(sniff.data)
    elif trade == 'sell':
        sniffdata_base_order_update.side(sniff.data, 'SELL')
        sniffdata_settlement_order_update.side(sniff.data, 'BUY')

        sniffdata_trade_update.tradeType(sniff.data, 'SP')
        sniffdata_trade_update.targetExitMode(sniff.data, 'IMMEDIATE')
        sniffdata_trade_update.stage(sniff.data)
