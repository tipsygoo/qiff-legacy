import sys

from config.datamining.digest import MERGE_FILES

from config.datamining.features import PRICE_INDI, INDEX_INDI, CYCLIC_INDI, PATTERNS
from config.datamining.features import TRAIL_PRICE, TRAIL_INDEX, TRAIL_CYCLIC, TRAIL_TIMES
from config.datamining.features import ALT_STD_METRICS, ALT_MEAN_METRICS

from config.datamining.modeling import ADD_TO_TRAILS, ADD_TO_FEATURES
from config.datamining.modeling import FEATURES_TO_REMOVE, TRAILS_TO_REMOVE

from config.datamining.modeling import REDUCE_TRAILS
from config.datamining.modeling import TRAILS_CLASSES_REDUCE_TO_REJECT, TRAILS_CLASSES_TO_REMOVE
from config.datamining.modeling import FEATURES_CLASSES_REDUCE_TO_REJECT, FEATURES_CLASSES_TO_REMOVE


def verifyFeaturesConfig(features):
    """
    Verification that the features are included in the configuration

    Parameters
    ----------
        features (list): Contains the features required to be merged into the other dataset

    Returns
    ----------
        list
    """
    verified = []
    for f in features:
        if f in list(PRICE_INDI.values()):
            verified += [f]
        elif f in list(INDEX_INDI.values()):
            verified += [f]
        elif f in list(CYCLIC_INDI.values()):
            verified += [f]
        elif f in list(PATTERNS.values()):
            verified += [f]
        elif f in list(ALT_STD_METRICS.values()):
            verified += [f]
        elif f in list(ALT_MEAN_METRICS.values()):
            verified += [f]
        else:
            print('{} not found in configuration'.format(f))
    return verified

def verifyTrailsConfig(trails):
    """
    Verification that the trails features are included in the configuration

    Parameters
    ----------
        trails (list): Contains the base feature trail required to be merged into the other dataset

    Returns
    ----------
        list
    """
    verified = []
    for t in trails:
        if t in list(TRAIL_PRICE.values()):
            verified += [t]
        if t in list(TRAIL_INDEX.values()):
            verified += [t]
        if t in list(TRAIL_CYCLIC.values()):
            verified += [t]
        else:
            print('{} not found in configuration'.format(t))
    return verified

def verifyFeaturesInDataset(df, features):
    """
    Verification that features exist in the dataset

    Parameters
    ----------
        df (pandas DataFrame): Dataset with features
        features (list): Contains the features required to be merged the other dataset

    Returns
    ----------
        list
    """
    verified = []
    for f in features:
        if f in df.columns.tolist():
            verified += [f]
        else:
            print('{} does not exist in dataset')
    return verified

def verifyTrailsInDataset(df, trails):
    """
    Verification that features trails exist in the dataset

    Parameters
    ----------
        df (pandas DataFrame): Dataset with feature trails
        trails (list): Contains the features required to be merged into the other dataset

    Returns
    ----------
        list
    """
    completeTrails = []
    for t in trails:
        for i in range(TRAIL_TIMES + 1):
            completeTrails += [t + '-' + str(i)]
    verified = []
    for t in completeTrails:
        if t in df.columns.tolist():
            verified += [t]
        else:
            print('{} does not exist in dataset')
    return verified

def removeFeatures(df, features):
    """
    Drop columns of features stored in datset not needed to fit model

    Parameters
    ----------
        df (pandas DataFrame): Dataset to remove features from
        features (list): Features to be removed

    Returns
    ----------
        pandas DataFrame
    """
    verifiedFeatures = verifyFeaturesInDataset(df, features)
    df = df.drop(verifiedFeatures, axis=1)

    return df

def removeTrails(df, trails):
    """
    Drop columns of features trails stored in datset not needed to fit model

    Parameters
    ----------
        df (pandas DataFrame): Dataset to remove features from
        trails (list): Single feature trail to be removed

    Returns
    ----------
        pandas DataFrame
    """
    completeTrails = verifyTrailsInDataset(df, trails)
    df = df.drop(completeTrails, axis=1)

    return df

def mergeFeaturesToTrails(df, features):
    """
    Merge extra features into trails dataset

    Parameters
    ----------
        df (pandas DataFrame): Dataset with trails to merge features into it
        features (pandas DataFrame): Dataset with all features

    Returns
    ----------
        pandas DataFrame
    """
    verifiedFeatures = verifyFeaturesConfig(ADD_TO_TRAILS)
    verifiedFeatures = verifyFeaturesInDataset(features, verifiedFeatures)
    if verifiedFeatures:
        df = df.merge(features.loc[:,verifiedFeatures], left_index=True, right_index=True)

    return df

def mergeTrailsToFeatures(df, trails):
    """
    Merge features trails into features dataset

    Parameters
    ----------
        df (pandas DataFrame): Dataset with features
        trails (pandas DataFrame): Dataset with features trails

    Returns
    ----------
        pandas DataFrame
    """
    verifiedTrails = verifyTrailsConfig(ADD_TO_FEATURES)
    completeTrails = verifyTrailsInDataset(trails, verifiedTrails)
    df = df.merge(trails.loc[:, completeTrails], left_index=True, right_index=True)

    return df

def buyTypeToClass(df, reduce=True):
    """
    Adds trails types into dataset class. If reduce is True, trail types are reduced only to 'trail' class

    Parameters
    ----------
        df (pandas DataFrame): Dataset to re-organize
        reduce (bool): If true trail types are classified as 'trail' class only

    Returns
    ----------
        pandas DataFrame
    """
    trailIdxs = df[(df['type'] != 'buy')]['type'].dropna().index.values
    if reduce:
        df.loc[trailIdxs, 'class'] = 'trail'
    else:
        df.loc[trailIdxs, 'class'] = df.iloc[trailIdxs]['type']
    return df

def removeClasses(df, classesToRemove):
    """
    Remove entry points in the dataset with the corresponding class name

    Parameters
    ----------
        df (pandas DataFrame): Dataset to remove classes from
        classesToRemove (list): Name of the classes

    Returns
    ----------
        pandas DataFrame
    """
    df = df[~df['class'].isin(classesToRemove)]

    return df

def reduceToReject(df, classesToReduce):
    """
    Reduce selected classes to a single class 'reject'

    Parameters
    ----------
        df (pandas DataFrame): Dataset to re-organize
        classesToReduce (list): Name of classes to replace 

    Returns
    ----------
        pandas DataFrame
    """
    rejectIdxs = df[df['class'].isin(classesToReduce)].index.values
    df.loc[rejectIdxs, 'class'] = 'reject'

    return df

def reorganizeClassColum(df):
    """
    Move class column to the end of the dataset

    Parameters
    ----------
        df (pandas DataFrame): Dataset to get organized

    Returns
    ----------
        pandas DataFrame
    """
    classSeries = df['class']
    df = df.drop(['class'], axis=1)
    df['class'] = classSeries

    return df

def preprocessing(dataset, features, trails):
    """
    Create the DataFrame needed to fit the model according to options and configuration

    Parameters
    ----------
        dataset (str): Name of the dataset using to fit model
        features (pandas DataFrame): features dataset
        trails (pandas DataFrame): trails dataset

    Returns
    ----------
        pandas DataFrame
    """
    if dataset == MERGE_FILES['trail']:
        df = trails.copy()
        if TRAILS_TO_REMOVE:
            df = removeTrails(df, TRAILS_TO_REMOVE)
        if ADD_TO_TRAILS:
            df = mergeFeaturesToTrails(df, features)
        if TRAILS_CLASSES_REDUCE_TO_REJECT:
            df = reduceToReject(df, TRAILS_CLASSES_REDUCE_TO_REJECT)
        if TRAILS_CLASSES_TO_REMOVE:
            df = removeClasses(df, TRAILS_CLASSES_TO_REMOVE)
        df = buyTypeToClass(df, reduce=REDUCE_TRAILS)
        df = df.drop(['type'], axis=1)
        df = reorganizeClassColum(df)
        df = df.dropna()
    elif dataset == MERGE_FILES['trade']:
        df = features.copy()
        if FEATURES_TO_REMOVE:
            df = removeFeatures(df, FEATURES_TO_REMOVE)
        if ADD_TO_FEATURES:
            df = mergeTrailsToFeatures(df, trails)
            df = removeFeatures(df, ADD_TO_FEATURES)
        if FEATURES_CLASSES_REDUCE_TO_REJECT:
            df = reduceToReject(df, FEATURES_CLASSES_REDUCE_TO_REJECT)
        if FEATURES_CLASSES_TO_REMOVE:
            df = removeClasses(df, FEATURES_CLASSES_TO_REMOVE)
        df = reorganizeClassColum(df)
        df = df.dropna()
    else:
        sys.exit('Incorrect dataset')

    return df
