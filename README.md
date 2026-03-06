# Vehicle Predictive Maintenance Data Pipeline


![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![Data Engineering](https://img.shields.io/badge/Data-Engineering-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

This project implements a data engineering pipeline for predictive maintenance analysis of vehicle suspension systems using adherence measurements.

The system processes raw maintenance data, performs feature engineering, trains a machine learning model, and provides predictions through an interactive dashboard.

---

## Project Architecture

The pipeline follows a typical data engineering workflow:

Raw Data  
↓  
Data Ingestion  
↓  
Data Cleaning and Validation  
↓  
Feature Engineering  
↓  
Model Training  
↓  
Prediction  
↓  
Monitoring and Drift Detection  
↓  
Dashboard Visualization

----------------------------------------------------------------------------------------------------

## Project Structure


vehicle-predictive-maintenance-data-pipeline
│
├── app → Streamlit dashboard for visualization
├── pipelines → ETL and machine learning pipelines
├── src → Core reusable modules
├── data → Raw and processed datasets
├── models → Stored trained models
├── notebooks → Exploratory data analysis
├── reports → Generated analysis reports
├── tests → Automated tests for the pipeline
│
├── requirements.txt
├── .gitignore
└── README.md


---

## Technologies Used

Python  
Pandas  
NumPy  
Scikit-learn  
Streamlit  
Jupyter Notebook  
Pytest  

---

## Installation

Clone the repository

git clone https://github.com/albareto12/vehicle-predictive-maintenance-data-pipeline.git

cd vehicle-predictive-maintenance-data-pipeline


### Install dependencies


pip install -r requirements.txt


------------------------------------------------------------------------------------------

### Running the Data Pipeline

Execute the pipeline:


python pipelines/run_pipeline.py


This will:

• Load the dataset  
• Clean and normalize the data  
• Generate engineered features  
• Train the predictive model  
• Save the trained model  

-------------------------------------------------------------------------------------------

### Running the Dashboard

Launch the Streamlit dashboard:


streamlit run app/dashboard_streamlit.py


The dashboard allows users to:

• Upload datasets  
• Generate predictions  
• Visualize maintenance probability  

-------------------------------------------------------------------------------------------------

### Dataset

The dataset should be placed in:


data/raw/dataset_entrenamiento.csv


----------------------------------------------------------------------------------------------------

## Testing

Run automated tests:


pytest


----------------------------------------------------------------------------------------------------

## Author

Cristian David Alvarez Cardona

Data Engineering & Machine Learning Project