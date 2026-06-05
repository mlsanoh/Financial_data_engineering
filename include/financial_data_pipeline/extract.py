import kagglehub
from pathlib import Path
from include.financial_data_pipeline.config import KAGGLE_DATASET

# Extraction 

def extract_data_callable ():
    path = kagglehub.dataset_download(KAGGLE_DATASET)
    json_files = list(Path(path).glob("**/*.json"))
    print(f"Extraction réussie: {len(json_files)} JSON files.")

    return json_files