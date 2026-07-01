import numpy as np

def evaluate(df, order):
    return {
        "latency": float(np.mean(np.arange(len(order)))),
        "utilization": float(np.mean(df["cpu"]+df["mem"]+df["io"])),
        "overload": float(np.mean((df["cpu"]+df["mem"]+df["io"])>2.2))
    }
