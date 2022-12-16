from config.datamining.features import ALT_STD_METRICS, ALT_MEAN_METRICS


def alternativeMetrics(features):
    """
    Returns the alternative metrics for the features being analyzed

    Parameters
    ----------
        features (dict): Current features to analyze

    Returns
    ----------
        (list, list)
    """
    stdMetrics = []
    meanMetrics = []
    for indi, metric in ALT_STD_METRICS.items():
        if indi in list(features):
            stdMetrics += [metric]

    for indi, metric in ALT_MEAN_METRICS.items():
        if indi in list(features):
            meanMetrics += [metric]

    return (stdMetrics, meanMetrics)

def addAltMetricsToNormValues(normValues, features):
    """
    Adds an empty list with the metric as a key to normalized values dict.

    Parameters
    ----------
        features (dict): Current features to analyze
        normValues (dict): The normalized values for each feature
    """
    for indi, metric in ALT_STD_METRICS.items():
        if indi in list(features):
            normValues[metric] = []

    for indi, metric in ALT_MEAN_METRICS.items():
        if indi in list(features):
            normValues[metric] = []
