import numpy as np
from datetime import datetime as dt

from os.path import basename

from filemanager import listDir, SystemCommand

from config.logging import LOGS_PATH, LOG_CATS, RETAIN_LOGS_FOR, BASE_DIR


class LogAgent(object):
    """ Create log files and append event messages to files."""

    def __init__(self, category, realPath, func, message):
        """
        Initialize class attributes.

        Args:
            category (str): error category
            realPath (str): Instance real path
            func (str): function producing the error
            message (str): event message to log
        """
        self.category = category
        self.instance = self.instanceString(realPath, func)
        self.message = message
        self.date, self.time = self.datestring()

    def __str__(self):
        """Custom string for an object"""
        customStr = """
        Date: {}
        Time: {}
        Category: {}
        Instance: {}
        Message: {}
        """.format(self.date, self.time, self.category, self.instance, self.message)

        return customStr

    def __repr__(self):
        """Printable representation of an object."""
        return 'LogAgent("{}", "{}", "{}", "{}", "{}")'.format(self.date, self.time, self.category, self.instance, self.message)

    @staticmethod
    def datestring():
        """
        Returns current date and time strings in readable format.

        Returns:
            (str, str): (date, time)
        """
        now = dt.now()

        return (now.strftime('%Y%m%d'), now.strftime('%H:%M:%S'))

    @staticmethod
    def instanceString(realPath, func):
        """
        Construct instance string from real path

        Args:
            realPath (str): Instance real path
            func (str): function producing the error

        Returns:
            str
        """
        directories = realPath.split('/')
        directories.reverse()

        for i, dir in enumerate(directories):
            if dir == BASE_DIR:
                break

        return '.' * i + basename(realPath).split('.')[0] + '.' + func

    @classmethod
    def append(cls, category, realPath, func, message):
        """
        Create a class and appends message to log file

        Args:
            category (str): error category
            realPath (str): Instance real path
            func (str): function producing the error
            message (str): event message to log
        """
        agent = cls(category, realPath, func, message)
        agent.dump()

    def text(self):
        """
        Construct message to log.

        Returns:
            str
        """
        vlen = np.vectorize(len)
        columns = ' ' * (vlen(LOG_CATS).max() - len(self.category)) + ':'
        message = self.time + ' ' + self.category + columns + self.instance + ': ' + self.message

        return message if message.find('\n') != -1 else message + '\n'

    def dump(self):
        """Append message to log file."""
        with open(LOGS_PATH + '/' + self.date + '.log', 'a') as file:
            file.write(self.text())


def cleanup():
    """Remove old log files from system."""
    logs = listDir(LOGS_PATH)

    for log in logs:
        date = log.split('.')[0]

        timedelta = dt.now() - dt.strptime(date, '%Y%m%d')
        if timedelta.days > RETAIN_LOGS_FOR:
            SystemCommand.RemoveFile(log, LOGS_PATH)
