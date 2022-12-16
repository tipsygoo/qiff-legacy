import math
from datetime import datetime as dt

from controllers.sniff_controllers.sniff import sniffdata_update

from config.system.datetime import ISO_STRING
from config.strategy.cft.scheme import SIMULTANEOUS_SNIFFERS, SWEEP_FRAME_DURATION


def assignframes(ns, markets, sniffers):
    """
    Assign frame number to sniff data when sniff is in inspecting stage.

    Parameters
    ----------
        ns (NamespaceProxy): application's control variables.
        markets (list): list of sniffers in inspecting stage (new found markets).
        sniffers (dict): object containing sniff data of each market.
    """
    total = len(markets)
    ns.Sweep_Frames = math.ceil(total / SIMULTANEOUS_SNIFFERS)

    for frame in range(ns.Sweep_Frames):
        start = frame * SIMULTANEOUS_SNIFFERS
        endIdx = start + SIMULTANEOUS_SNIFFERS
        end = endIdx if endIdx < total else total

        for idx in range(start, end):
            sniffdata_update.sweepframe(sniffers[markets[idx]].data, frame)

def currentframe(time, frames):
    """
    Compute current sweep frame.

    Parameters
    ----------
        time (str): reference time string in ISO format.
        frames (int): number of total frames to sweep.

    Returns
    ----------
        int
    """
    delta = dt.now() - dt.strptime(time, ISO_STRING)
    factorizedSeconds = math.floor(delta.seconds / SWEEP_FRAME_DURATION)

    return factorizedSeconds % frames
