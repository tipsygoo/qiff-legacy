import subprocess
from time import sleep

from common.logging import LogAgent

from config.system.network import CONN_SCRIPT_PATH


def state(adapter):
    """
    Query and parse state of a network adapter.

    Args:
        adapter (str):

    Returns:
        int
    """
    cmd = ['./' + CONN_SCRIPT_PATH + '/adapter_state.sh', adapter]
    response = subprocess.run(cmd, capture_output=True, text=True)

    if response.returncode != 0:
        message = response.stderr if response.stderr else response.stdout
        LogAgent.append('NETWORK', __file__, 'state', message)

        return None

    return int(response.stdout.split(':')[1].strip().split(' ')[0])

def disconnect(adapter):
    """
    Manual disconnect network adapter.

    Args:
        adapter (str): device name
    """
    cmd = ['nmcli', 'device', 'disconnect', adapter]
    response = subprocess.run(cmd, capture_output=True, text=True)

    if response.returncode != 0:
        message = response.stderr if response.stderr else response.stdout
        LogAgent.append('NETWORK', __file__, 'disconnect', message)

        return False

    return True

def connect(adapter):
    """
    Connect network adapter.

    Args:
        adapter (str): device name
    """
    cmd = ['nmcli', 'device', 'connect', adapter]
    response = subprocess.run(cmd, capture_output=True, text=True)

    if response.returncode != 0:
        message = response.stderr if response.stderr else response.stdout
        LogAgent.append('NETWORK', __file__, 'connect', message)

        return False

    return True
