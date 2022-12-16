#!/usr/bin/env python3

from time import sleep
from datetime import datetime as dt

from common.notify import Notify

from utilities.assets import denyallow_refresh
from utilities.exchange.binance import update_exinfo as binance_info
from utilities.exchange.kucoin import update_exinfo as kucoin_info

wait = 60 * 30


def main():
    """
    Update exchange information and age supervision lists everyday at 0hrs.
    """
    while True:
        if dt.now().hour == 0:
            msg1, msg2, msg3 = denyallow_refresh.refresh(), binance_info.update(), kucoin_info.update()
            Notify.notify(text=[msg1, msg2, msg3])
            sleep(wait * 24)
        else:
            sleep(wait)

if __name__ == "__main__":

    main()
