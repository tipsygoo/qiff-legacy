from multiprocessing import Process

from common.logging import LogAgent
from strategy.cft.sniff import Sniff

from strategy.cft import ws_streams
from strategy.cft.analysis import sweep
from strategy.cft.assets import top_markets, tempdata

from config.strategy.cft.scheme import SWEEP_ANALYSIS


def bootSniffers(App):
    """
    Instantiate and start sniff subprocesses.
    Remove temporary sniff data if market is not listed anymore.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables.

    Returns
    ----------
        dict
    """
    markets, active, inspecting = top_markets.classification(App.Top_Markets)
    sniffers = Sniff.instantiate(App, markets, active)

    SWEEP_ANALYSIS and sweep.assignframes(App, inspecting, sniffers)
    tempdata.remove(inspecting)

    for market in sniffers.keys():
        sniffers[market].sniffer_p.start()

    LogAgent.append('INFO', __file__, 'bootSniffers', f'Sniffers started => {len(sniffers)} subprocesses', verbose=True)

    return sniffers

def bootWssSniffStreams(App, sniffers):
    """
    Start websocket server sniff connection subprocess for continiuos
    sniff string-data stream reception.

    Parameters
    ----------
        App (NamespaceProxy): Application's control variables.
        sniffers (dict): sniff objects correspoding to each market.

    Returns
    ----------
        multiprocessing Process
    """
    # Do not run as daemon.
    ws_p = Process(name='p[ws_streams.sniffStreams]', target=ws_streams.sniffStreams, args=[App, sniffers])
    ws_p.start()

    if ws_p.is_alive():
        LogAgent.append('EVENT', __file__, 'bootWssSniffStream', f'WebSocket subprocess started {ws_p.name} PID {ws_p.pid}', verbose=True)

    return ws_p
