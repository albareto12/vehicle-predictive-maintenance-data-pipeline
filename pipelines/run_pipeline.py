from pipelines.ingest_data import ingest_dataset
from pipelines.preprocess_data import normalize_columns, detect_adherence_columns
from pipelines.feature_engineering import compute_adherence
from pipelines.train_model import train_model


def run_pipeline(data_path):

    df = ingest_dataset(data_path)

    df = normalize_columns(df)

    adherence_cols = detect_adherence_columns(df)

    df = compute_adherence(df, adherence_cols)

    model = train_model(df, "target")

    return model



if __name__ == "__main__":

    data_path = "data/raw/dataset_entrenamiento.csv"

    run_pipeline(data_path)

    print("Pipeline ejecutado correctamente")