class Text(object):
    """Define stdout color formats."""

    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'
    NEWLINE = '&#10;'

def profitcolor(percent):
    """
    Set color string to current profit value.
    Profit percent greater than cero set to green, red otherwise.

    Parameters
    ----------
        percent (float): current profit percent value.

    Returns
    ----------
        str
    """
    color = Text.GREEN if percent >= 0 else Text.RED
    string = color + f'{percent:.2f}%' + Text.END

    return string

def durationstring(start, end):
    """
    Create custom string to display time transcurred during a period of time.

    Parameters
    ----------
        start (datetime.datetime): intial time of the time frame.
        end (datetime.datetime): end time of the time frame.
    """
    delta = end - start

    days = delta.days
    secs = delta.seconds % 60

    minutes = delta.seconds // 60
    hours = minutes // 60
    mins = minutes % 60

    if days > 0:
        return f'{days}d {hours}H {mins}M {secs}S'
    elif hours > 0:
        return f'{hours}H {mins}M {secs}S'

    return f'{mins}M {secs}S'
