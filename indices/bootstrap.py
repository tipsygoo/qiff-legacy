from multiprocessing import Process

from common.logging import LogAgent
from indices.index_component import IndexComponent

from indices import ws_streams


def bootComponents(App, Ind, Cmt, markets, interval):
    """
    Instantiate and start index components subprocesses.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables.
        Ind (NamespaceProxy):
        Cmt (DictProxy):
        markets (list): markets used as components to construct index.
        interval (str): interval for streaming klines

    Returns
    ----------
        dict
    """
    components = IndexComponent.instantiate(App, Ind, Cmt, markets, interval)

    for market in components.keys():
        components[market].component_p.start()

    return components

def bootStreams(Ind, components, interval):
    """
    Start websocket server for index-component connection subprocess for continiuos
    component string-data stream reception.

    Parameters
    ----------
        Ind (NamespaceProxy): application's control variables.
        components (dict): index-component objects correspoding to each market.
        interval (str): interval for streaming klines.

    Returns
    ----------
        multiprocessing Process
    """
    # Do not run as daemon.
    ws_p = Process(name='p[ws_streams.streams]', target=ws_streams.streams, args=[Ind, components, interval])
    ws_p.start()

    if ws_p.is_alive():
        LogAgent.append('EVENT', __file__, 'bootStreams', f'{Ind.Name} WebSocket subprocess started {ws_p.name} PID {ws_p.pid}', verbose=True)

    return ws_p
