from src.data_generator import generate_workload

def test():
    df = generate_workload(10)
    assert len(df)==10
