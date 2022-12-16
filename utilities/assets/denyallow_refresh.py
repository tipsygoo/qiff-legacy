#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import numpy as np

from common.logging import LogAgent
from controllers.assets import api_age_allowed, api_age_denied

from config.strategy.cft.assets import ASSET_AGE_TH


def refresh():
    """
    Update denied assets current age and move markets to allowed list when "asset age threashold" is reached.
    """
    denyObject = api_age_denied.loadObject()
    allowObject = api_age_allowed.loadObject()

    message = 'No assets to update in age control lists.'

    if denyObject['deny']['assets']:
        api_age_denied.updateCurrentAge(denyObject)

        deniedMarkets = api_age_denied.markets()
        currentAges = api_age_denied.currentAges()

        stillDenied = np.where(np.array(currentAges) <= ASSET_AGE_TH)[0]
        startAllowing = np.where(np.array(currentAges) > ASSET_AGE_TH)[0]

        remainDenied = list(np.array(denyObject['deny']['assets'])[stillDenied])
        api_age_denied.replaceMarkets(denyObject, remainDenied)
        api_age_denied.write(denyObject)

        message = 'Age control "deny" list revised and updated'

        if list(startAllowing):
            for market in list(np.array(deniedMarkets)[startAllowing]):
                if market not in api_age_allowed.markets():
                    api_age_allowed.addMarket(allowObject, market)

            api_age_allowed.write(allowObject)

            message = 'Age control "deny" and "allow" lists revised and updated.'

        LogAgent.append('EVENT', __file__, 'update', message)

    return message

if __name__ == "__main__":

    refresh()
