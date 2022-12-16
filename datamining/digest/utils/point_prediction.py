def updateKeys(normVals, namePairs):
    """
    Updates dictionary of normalized values with the correspoding normalized name as a key

    Parameters
    ----------
        normVals (dict): Normalized values for a type of features
        namePairs (dict): Features' name pairs

    Returns
    ----------
        dict
    """
    updated = {}
    for indi in normVals.keys():
        if indi in namePairs.keys():
            updated[namePairs[indi]] = normVals[indi]
        else:
            updated[indi] = normVals[indi]
    return updated

def factorizedFeatures(features):
    """
    Remove repetitive trail-features names, include it just one time as a simplified version (FEAT-)

    Parameters
    ----------
        features (list): Features needed to feed the model to predict a class

    Returns
    ----------
        list
    """
    factFeatures = []
    for f in features:
        if f.find('-') > 0:
            simplifiedTrail = f.split('-')[0] + '-'
            if simplifiedTrail not in factFeatures:
                factFeatures.append(f.split('-')[0] + '-')
        else:
            factFeatures.append(f)
    return factFeatures

def predictionStream(features, pnt, price, index, cyclic, patterns, priceTrails, indexTrails, cyclicTrails):
    """
    Construct an array with normalized values to feed a model and get predictions

    Parameters
    ----------
        features (list): Features needed to feed the model
        pnt (int): Backtest point
        price (dict): Normalized value for each price indicator
        index (dict): Normalized value for each index indicator
        cyclic (dict): Normalized value for each cyclic indicator
        patterns (dict): Normalized value for each pattern
        priceTrails (dict): Normalized values for each price-trails
        indexTrails (dict):  Normalized values for each index-trails
        cyclicTrails (dict):  Normalized values for each cyclic-trails

    Returns
    ----------
        array
    """
    stream = []
    for feature in factorizedFeatures(features):
        if feature.find('-') < 0:
            if feature in price.keys():
                stream += price[feature]
            if feature in index.keys():
                stream += index[feature]
            if feature in cyclic.keys():
                stream += cyclic[feature]
            if feature in patterns.keys():
                stream += patterns[feature]
        elif feature.find('-') > 0:
            baseTrail = feature.split('-')[0]
            if baseTrail in priceTrails.keys():
                stream += priceTrails[baseTrail][pnt]
            if baseTrail in indexTrails.keys():
                stream += indexTrails[baseTrail][pnt]
            if baseTrail in cyclicTrails.keys():
                stream += cyclicTrails[baseTrail][pnt]

    return [stream]
