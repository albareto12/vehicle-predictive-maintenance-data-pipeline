# Pipelines

This directory contains the data pipeline scripts responsible for
executing the full data engineering workflow.

Main components:

ingest_data.py  
Loads raw datasets into the pipeline.

preprocess_data.py  
Cleans and standardizes dataset columns.

feature_engineering.py  
Creates derived features such as adherence percentage.

train_model.py  
Trains the machine learning model.

run_pipeline.py  
Executes the entire pipeline end-to-end.