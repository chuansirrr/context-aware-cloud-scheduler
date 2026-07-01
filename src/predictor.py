import numpy as np

class WorkloadPredictor:
    def __init__(self, window=5):
        self.window = window

    def predict(self, series):
        if len(series) < self.window:
            return 0.5
        return sum(series[-self.window:]) / self.window
