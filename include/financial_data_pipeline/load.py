# Chargement

import pandas as pd
from sqlalchemy import create_engine
from include.financial_data_pipeline.config import MYSQL_CONN

def load_data_callable (clean_data):
    print("Connexion à MySQL")

    # Création du moteur SQLAlchemy pour MySQL
    engine = create_engine(MYSQL_CONN)

    # Création du DataFrame à partir de clean_data
    df = pd.DataFrame(clean_data)

    try:
        # Envoi des données dans MySQL
        df.to_sql(
            name='sec_financials_data', 
            con=engine, 
            if_exists='append', 
            index=False,
            chunksize=1000  # Envoi par paquets pour ne pas surcharger MySQL
        )
        print("Chargement réussi ! Les données sont dans la table MySQL 'sec_financials_data'.")
        
    except Exception as e:
        print(f"Erreur lors de l'insertion dans MySQL : {e}")
        raise e
    finally:
        engine.dispose()