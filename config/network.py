# #
# Network adapters available on server
# @var=tuple
# #
NETWORK_ADAPTERS = ('enp2s0', 'enp3s0', 'wlp1s0')

# #
# Network adapters currently in used
# @var=list
# #
ADAPTERS_IN_USE = ['enp3s0']

# #
# Complete path to shell scripts to test connectivity
# @var=str
# #
CONN_SCRIPT_PATH = 'sytem/shell/scripts/network'

# #
# Reconnection attempts after connectivity failure
# @var=int
# #
CONN_ATTEMPTS = 3

# #
# Wait time in seconds before querying device state when trying to re-connect adapter
# @var=int
# #
ADAPTER_CONN_WAIT_TIME = 10
