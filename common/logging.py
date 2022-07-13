import numpy as np
from datetime import datetime as dt

from filemanager import listDir, SystemCommand

from config.logging import LOGS_PATH, LOG_ERROR_CAT, RETAIN_LOGS_FOR


class LogAgent(object):
    """ Create log files and append error messages to files."""

    def __init__(self, category, inst, error):
        """
        Initialize class attributes.

        Args:
            category (str): error category
            inst (str): function instance producting the error
            error (str): raised error message
        """
        self.category = category
        self.instance = inst
        self.error = error
        self.date, self.time = self.datestring()

    def __str__(self):
        """Custom string for an object"""
        customStr = """
        Type: {}
        Instance: {}
        Message: {}
        Date: {}
        Time: {}
        """.format(self.category, self.instance, self.error, self.date, self.time)

        return customStr

    def __repr__(self):
        """Printable representation of an object."""
        return 'BotLog("{}", "{}", "{}", "{}", "{}")'.format(self.category, self.instance, self.error, self.date, self.time)

    @staticmethod
    def datestring():
        """
        Returns current date and time strings in readable format.

        Returns:
            (str, str): (date, time)
        """
        now = dt.now()

        return (now.strftime('%Y%m%d'), now.strftime('%H:%M:%S'))

    @classmethod
    def append(cls, category, inst, msg):
        """
        Create a class and appends message to log file

        Args:
            category (str): error category
            inst (str): function instance producting the error
            msg (str): raised error message
        """
        agent = cls(category, inst, msg)
        agent.dump()

    def message(self):
        """
        Construct message to write to log file.

        Returns:
            str
        """
        vlen = np.vectorize(len)
        spacedColumns = ' ' * (vlen(LOG_ERROR_CAT).max() - len(self.category)) + ':'
        message = self.time + ' ' + self.category + spacedColumns + self.instance + ': ' + self.error + '\n'

        return message

    def dump(self):
        """Write message to file."""
        with open(LOGS_PATH + '/' + self.date + '.log', 'a') as file:
            file.write(self.message())

def cleanup():
    """Remove old log files from disk."""
    logs = listDir(LOGS_PATH)

    for log in logs:
        date = log.split('.')[0]

        timedelta = dt.now() - dt.strptime(date, '%Y%m%d')
        if timedelta.days > RETAIN_LOGS_FOR:
            SystemCommand.RemoveFile(log, LOGS_PATH)
