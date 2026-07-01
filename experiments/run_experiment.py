from src.data_generator import generate_workload
from src.baseline import HeuristicScheduler
from src.model import ContextualBandit
from src.predictor import WorkloadPredictor
from src.evaluation import evaluate

def main():
    df = generate_workload(200)

    base = HeuristicScheduler()
    order_b = base.schedule(df)

    bandit = ContextualBandit()
    predictor = WorkloadPredictor()

    order_r = bandit.schedule(df, predictor)

    print("Baseline:", evaluate(df, order_b))
    print("Bandit:", evaluate(df, order_r))

if __name__ == "__main__":
    main()
