import numpy as np

class ContextualBandit:
    def __init__(self):
        self.w = np.zeros(4)

    def feat(self, row, pred):
        return np.array([row["cpu"], row["mem"], row["io"], pred])

    def score(self, f):
        return np.dot(self.w, f)

    def update(self, f, r, lr=0.05):
        self.w += lr * (r - self.score(f)) * f

    def schedule(self, df, predictor):
        order = []
        history = []

        for i, row in df.iterrows():
            pred = predictor.predict(history)
            f = self.feat(row, pred)
            reward = -(row["cpu"] + row["mem"] + row["io"])
            self.update(f, reward)
            history.append(row["cpu"])
            order.append(i)

        return order
