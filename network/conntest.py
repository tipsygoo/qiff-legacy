import numpy as np
import subprocess

from time import sleep

from network import adapter
from common.logging import LogAgent

from config.system.network import CONN_SCRIPT_PATH, ADAPTERS_IN_USE, ADAPTER_CONN_WAIT_TIME


def sequence():
    """
    Run a sequence of tests on a network disconnection event.

    Returns:
        str: Faulty layer. None if there is no faulty layer
    """
    layer = 'Physical Layer'
    if physicalLayer():
        layer = 'Network'
        if endpoint('1.1'):
            layer = 'Binance API'
            if endpoint('api.binance.com'):
                return None

    return layer

def physicalLayer():
    """
    Verify connectivity in at least one of the physical layers in use.

    Returns:
        bool
    """
    LogAgent.append('INFO', __file__, 'physicalLayer', 'Checking adapters state')

    states = []
    for device in ADAPTERS_IN_USE:
        state = adapter.state(device)

        if state and state != 100:
            LogAgent.append('INFO', __file__, 'physicalLayer', f'Trying to connect {device} adapter')

            if adapter.connect(device):
                sleep(ADAPTER_CONN_WAIT_TIME)
                state = adapter.state(device)

        states += [state]

    return any(np.array(states) == 100)

def endpoint(endpoint):
    """
    Check if we can reach the specific endpoint by making a ping test.

    Returns:
        bool
    """
    LogAgent.append('INFO', __file__, 'endpoint', f'Testing {endpoint} connectivity')

    cmd = ['./' + CONN_SCRIPT_PATH + 'connectivity.sh', endpoint]
    response = subprocess.run(cmd, capture_output=True, text=True)

    if response.returncode != 0:
        message = response.stderr if response.stderr else response.stdout
        LogAgent.append('NETWORK', __file__, 'endpoint', message)

        return False

    return True
