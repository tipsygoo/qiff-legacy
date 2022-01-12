import numpy as np

from dataframes import assignKlineToRow


class TrainingDataFrames:

  def UpdateRtDfKlines(sniff, rt_df):

    Kl = sniff.jsonQ.get()

    k = rt_df.shape[0]

    rt_df.loc[k] = np.nan

    rt_df = assignKlineToRow(Kl, rt_df, k)

    return rt_df

