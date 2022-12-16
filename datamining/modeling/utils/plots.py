import numpy as np

import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix


def plotConfusionMatrix(y_validation, predictions, model):
    """
    Computes Confusion Matrix then displays the information with a nice visualization.

    Parameters
    ----------
        y_validation (pandas DataFrame): The list with the real classes
        predictions (ndarray): The list with the predicted classes
        model (sklearn model): Model to extract classes names from
    """
    cm = confusion_matrix(y_validation, predictions)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=model.classes_)

    disp.plot()
    disp.figure_.set(size_inches=(10,10))
    disp.ax_.set(xlabel='Predicted', ylabel='True')
    plt.show()

def plotImportances(df, model):
    """
    Extracts importances from model, revert sort indices to extracts columns names from df, then plot features importances.

    Parameters
    ----------
        df (pandas DataFrame): Clean dataset in use
        model (sklearn model): Model to extract features' importances from
    """
    importances = model.feature_importances_
    sortedIdxs = np.argsort(importances)[::-1]
    labels = np.array(df.columns.values[:-1])[sortedIdxs]

    plt.figure(figsize=(10,10))
    plt.bar(range(len(importances)), importances[sortedIdxs], tick_label=labels)
    plt.xticks(rotation=90)
    plt.show()

def plotRocCurve(tpr, fpr, scatter = True, ax = None):
    """
    Plots the ROC Curve by using the list of coordinates (tpr and fpr).

    Parameters
    ----------
        tpr (list): The list of TPRs representing each coordinate
        fpr (list): The list of FPRs representing each coordinate
        scatter (bool): When True, the points used on the calculation will be plotted with the line (default = True)
        ax (AxesSubplot): Subplot axe to use to plot the curve (default = None)
    """
    if ax == None:
        plt.figure(figsize = (5, 5))
        ax = plt.axes()

    if scatter:
        sns.scatterplot(x = fpr, y = tpr, ax = ax)
    sns.lineplot(x = fpr, y = tpr, ax = ax)
    sns.lineplot(x = [0, 1], y = [0, 1], color = 'green', ax = ax)
    plt.xlim(-0.05, 1.05)
    plt.ylim(-0.05, 1.05)
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
