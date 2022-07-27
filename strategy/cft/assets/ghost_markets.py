import numpy as np

from common.formatting import Text

from common.logging import LogAgent

from controllers.sniffers.sniff import api_sniff
from controllers.sniffers.sniff_trade import api_sniff_trade_read

from filesystem.interface import listDir, removeFile, removeFolderRecursively

from config.cft.directories import ACTIVE_SNIFF_PATH, MARKET_TEMPDATA_DIR


def remove(active, top):
    """
    Remove active sniffers that are not listed in top markets and trade stage is "inspecting" [0]

    Args:
        active (list): markets that are being analyzed for potential trades
        top (list): recently found top markets

    Returns:
        list: remaining active markets after removing ghost markets
    """
    removed = []

    for market in active:
        sniffData = api_sniff.load(market)

        if market not in top and api_sniff_trade_read.stage(sniffData) == 0:
            message = None

            if removeFile(market + '.json', ACTIVE_SNIFF_PATH):
                removed += [market]
                message = f'Ghost market eliminated {market}'

            if market in listDir(MARKET_TEMPDATA_DIR):
                if removeFolderRecursively(market, MARKET_TEMPDATA_DIR):
                    message = f'Ghost market and temporary data eliminated {market}'

            if message:
                stdout = Text.CYAN + message + Text.END
                LogAgent.append('INFO', __file__, 'remove', message)
                print(stdout)

    remaining = active[np.logical_not(np.isin(np.array(active), removed))] if active and removed else active

    return list(remaining)
