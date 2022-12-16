import matplotlib.pyplot as plt

from sklearn.metrics import confusion_matrix, roc_auc_score

from datamining.modeling.utils.plots import plotRocCurve


def calculateTprFpr(binaryClasses, predicts):
    """
    Calculates the True Positive Rate (tpr) and the True Negative Rate (fpr) based on real and predicted observations

    Parameters
    ----------
        binaryClasses (pandas Series): The list with real binary classes (1, 0)
        predicts (pandas Series): The list with predicted classes

    Returns
    ----------
        float: The True Positive Rate of the classifier
        float: The False Positive Rate of the classifier
    """
    cm = confusion_matrix(binaryClasses, predicts)
    TN = cm[0, 0]
    FP = cm[0, 1]
    FN = cm[1, 0]
    TP = cm[1, 1]

    tpr =  TP/(TP + FN)  # sensitivity - true positive rate
    fpr = 1 - TN/(TN+FP) # 1-specificity - false positive rate

    return tpr, fpr

def getAllRocCoordinates(binaryClasses, classProbability):
    """
    Calculates all the ROC Curve coordinates (tpr and fpr) by considering each point as a treshold for the predicion of the class.

    Parameters
    ----------
        binaryClasses (pandas Series): The list with real binary classes. Prepared for One Vs Rest analysis (1,0)
        classProbability (pandas Series): The list with class probabilities

    Returns
    ----------
        list: The list of TPRs representing each threshold.
        list: The list of FPRs representing each threshold.
    """
    tprList = [0]
    fprList = [0]
    for i in range(len(classProbability)):
        threshold = classProbability[i]
        predicts = classProbability >= threshold
        tpr, fpr = calculateTprFpr(binaryClasses, predicts)
        tprList.append(tpr)
        fprList.append(fpr)

    return tprList, fprList

def rocOneVsRest(model, X_validation, y_validation, probabilities, height=8, rows=2):
    """
    Prepare data to plot ROC curves for each class vs the rest of classes.

    Parameters
    ----------
        model (sklearn model): Current fitted model
        X_validation (pandas DataFrame): Dataset with features values for validation
        y_validation (pandas Series): The list with the real classes 
        probabilities (ndarray): Probabilities obtained by using the `.predict_proba()` method
        height (int): Figure height (default=8)
        rows (int): Number of rows to display (default=2)

    Returns
    ----------
        dict: The ROC AOC values for each class
    """
    plt.figure(figsize=(12, height))
    rocAucOvR = {}

    for i, c in enumerate(model.classes_):
        auxDf = X_validation.copy()
        auxDf['class'] = [1 if y == c else 0 for y in y_validation]
        auxDf['prob'] = probabilities[:, i]
        auxDf = auxDf.reset_index(drop = True)

        ax_bottom = plt.subplot(rows, 3, i+1)
        tpr, fpr = getAllRocCoordinates(auxDf['class'], auxDf['prob'])
        plotRocCurve(tpr, fpr, scatter = False, ax = ax_bottom)
        ax_bottom.set_title(c)

        # Calculates the ROC AUC OvR
        rocAucOvR[c] = roc_auc_score(auxDf['class'], auxDf['prob'])

    plt.tight_layout()
    plt.show()

    return rocAucOvR

def printScores(model, rocAucOvR):
    """
    Print ROC AUV OvR Scores for each class

    Parameters
    ----------
        model (sklearn model): Current fitted model
        rocAucOvR (dict): Scores for each class
    """
    print('SCORES', '\n')
    for c in model.classes_:
        print(c, ': ', rocAucOvR[c])
