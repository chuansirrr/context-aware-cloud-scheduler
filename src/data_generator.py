import numpy as np
import pandas as pd

def generate_workload(n=300, seed=0):
    np.random.seed(seed)
    trend = np.sin(np.linspace(0, 8, n)) * 0.5 + 0.5

    data = []
    for t in range(n):
        cpu = np.clip(trend[t] + np.random.normal(0,0.05), 0.05, 1)
        mem = np.clip(trend[t]*np.random.uniform(0.8,1.2), 0.05, 1)
        io = np.clip(trend[t]*np.random.uniform(0.7,1.3), 0.05, 1)
        priority = np.random.choice([1,2,3])
        data.append([t,cpu,mem,io,priority])

    return pd.DataFrame(data, columns=["t","cpu","mem","io","priority"])
