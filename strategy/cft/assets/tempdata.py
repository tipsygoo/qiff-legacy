from common.logging import LogAgent
from filesystem.interface import listDir, removeFolderRecursively

from config.strategy.cft.directories import MARKET_TEMPDATA_DIR


def remove(inspecting):
    """
    Remove temporary data for sniffers that are no longer listed as top
    assets or trade stage is not inspecting [0].

    Parameters
    ----------
        inspecting (list): top markets which their trade stage is still in inspecting step.
    """
    for market in listDir(MARKET_TEMPDATA_DIR):
        if market not in inspecting:
            if removeFolderRecursively(market, MARKET_TEMPDATA_DIR):
                LogAgent.append('INFO', __file__, 'remove', f'Temporary data eliminated {market}', verbose=True)
