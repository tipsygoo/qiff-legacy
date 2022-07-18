#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from datetime import datetime as dt
from filesystem.interface import listDir, removeFile

from config.logging import LOGS_PATH, RETAIN_LOGS_FOR


def cleanup():
    """Remove old log files from system."""
    logs = listDir(LOGS_PATH)

    for logfile in logs:
        date = logfile.split('.')[0]

        timedelta = dt.now() - dt.strptime(date, '%Y%m%d')
        if timedelta.days > RETAIN_LOGS_FOR:
            removeFile(logfile, LOGS_PATH)


if __name__ == "__main__":

    cleanup()
