from pipelines.run_pipeline import run_pipeline

def test_pipeline():

    data_path = "data/raw/dataset_entrenamiento.csv"

    model = run_pipeline(data_path)

    assert model is not None