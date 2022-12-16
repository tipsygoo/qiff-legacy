import numpy as np
from datetime import datetime as dt

from os.path import basename

from config.system.datetime import DATE_STRING, TIME_STRING
from config.system.logging import LOGS_PATH, LOG_CATS, BASE_DIR


class LogAgent(object):
    """
    Create log files and append event messages to files.
    """

    def __init__(self, category, realPath, func, message, verbose=False):
        """
        Initialize class attributes.

        Parameters
        ----------
            category (str): error category
            realPath (str): Instance real path
            func (str): function producing the error
            message (str): event message to log
            verbose (bool): print message to standard output when writting to log, defaults False
        """
        self.category = category
        self.instance = self.instanceString(realPath, func)
        self.message = message
        self.date, self.time = self.datestring()
        self.verbose = verbose

    def __str__(self):
        """Custom string for an object."""

        customStr = f"""
        Date: {self.date}
        Time: {self.time}
        Category: {self.category}
        Instance: {self.instance}
        Message: {self.message}
        """

        return customStr

    def __repr__(self):
        """Printable representation of an object."""

        return f'LogAgent("{self.date}", "{self.time}", "{self.category}", "{self.instance}", "{self.message}")'

    @staticmethod
    def datestring():
        """
        Return current date and time strings in readable format.

        Returns
        ----------
            (str, str): (date, time)
        """
        now = dt.now()

        return (now.strftime(DATE_STRING), now.strftime(TIME_STRING))

    @staticmethod
    def instanceString(realPath, func):
        """
        Construct instance string from real path.

        Parameters
        ----------
            realPath (str): Instance real path
            func (str): function producing the error

        Returns
        ----------
            str
        """
        directories = realPath.split('/')
        directories.reverse()

        for i, dir in enumerate(directories):
            if dir == BASE_DIR:
                break

        return '.' * i + basename(realPath).split('.')[0] + '.' + func

    @classmethod
    def append(cls, category, realPath, func, message, verbose=False):
        """
        Create a class and appends message to log file.

        Parameters
        ----------
            category (str): error category
            realPath (str): Instance real path
            func (str): function producing the error
            message (str): event message to log
            verbose (bool): print message to standard output when writting to log, defaults False
        """
        agent = cls(category, realPath, func, message, verbose)
        agent.dump()

    def text(self):
        """
        Construct message to log.

        Returns
        ----------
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

        self.verbose and print(f'{self.date} {self.time} {self.message}')
