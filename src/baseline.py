import numpy as np

class HeuristicScheduler:
    def score(self, row):
        return row["priority"]*0.5 + (row["cpu"]+row["mem"]+row["io"])

    def schedule(self, df):
        scores = df.apply(self.score, axis=1)
        return np.argsort(scores.values)
